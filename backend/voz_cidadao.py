# -*- coding: utf-8 -*-
"""
VOZ CIDADÃO — projeto único (backend Flask + front-end, tudo neste arquivo)
Prefeitura do Recife · Secretaria de Saúde · protótipo acadêmico (UNINASSAU)

COMO RODAR NO VS CODE (máquina local)
  1) Instale o Python 3.9+ e a extensão "Python" do VS Code.
  2) No terminal do VS Code:      pip install flask
  3) Rode:                        python voz_cidadao.py
     (ou clique em "Run Python File"). O navegador abre sozinho em
     http://127.0.0.1:5000 — use Chrome ou Edge para o microfone funcionar.

BANCO DE DADOS
  • Padrão: SQLite local (arquivo voz_cidadao_app.db, criado e preenchido com
    unidades de EXEMPLO na primeira execução). Não precisa instalar nada.
  • Para usar o seu MySQL: pip install mysql-connector-python e defina as
    variáveis DB_HOST, DB_USER, DB_PASSWORD (e, se quiser, DB_PORT, DB_NAME)
    antes de rodar. Quando DB_HOST existe, o MySQL é usado no lugar do SQLite.

OPCIONAL
  • Rota /api/voz (escuta o microfone do computador pelo Python):
    pip install SpeechRecognition pyaudio
  • Variáveis: PORT (padrão 5000) e FLASK_DEBUG=1 (só para desenvolver).

PRIVACIDADE: nada é gravado — nem voz, nem histórico de buscas, nem localização.
A localização só viaja na requisição da busca e é descartada em seguida.
"""

import math
import os
import re
import sqlite3
import threading
import unicodedata
import webbrowser
from datetime import datetime, timedelta

from flask import Flask, Response, jsonify, request
from werkzeug.exceptions import HTTPException

try:
    import speech_recognition as sr
except ImportError:
    sr = None

try:
    from zoneinfo import ZoneInfo
    FUSO = ZoneInfo("America/Recife")
except Exception:  # sem tzdata (Windows) usa a hora da máquina
    FUSO = None


# ======================================================================
# BANCO DE DADOS (SQLite local por padrão; MySQL se DB_HOST estiver definido)
# ======================================================================

USAR_MYSQL = bool(os.getenv("DB_HOST"))
ARQUIVO_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voz_cidadao_app.db")
_pool = None


def _get_pool():
    """Pool do MySQL, criado na primeira consulta. Sem usuário/senha padrão (nada de root sem senha)."""
    global _pool
    if _pool is None:
        from mysql.connector import pooling  # só é necessário se for usar MySQL
        usuario = os.getenv("DB_USER")
        if not usuario:
            raise RuntimeError("Defina DB_USER e DB_PASSWORD para usar o MySQL.")
        _pool = pooling.MySQLConnectionPool(
            pool_name="voz_cidadao",
            pool_size=5,
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=usuario,
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "vozcidadao"),
            charset="utf8mb4",
        )
    return _pool


def consultar(sql, params=None):
    """Executa um SELECT parametrizado e devolve lista de dicionários."""
    if USAR_MYSQL:
        conn = _get_pool().get_connection()
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute(sql, params or ())
            linhas = cur.fetchall()
            cur.close()
            return linhas
        finally:
            conn.close()  # devolve ao pool
    conn = sqlite3.connect(ARQUIVO_DB)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute(sql.replace("%s", "?"), tuple(params or ()))
        return [dict(r) for r in cur.fetchall()]
    finally:
        conn.close()


# Unidades de EXEMPLO (endereços e coordenadas aproximados) — troque pelos dados reais.
# (nome, tipo, endereço, bairro, telefone, lat, lon, 24h, horário "abre-fecha" seg-sex, serviços)
_SEED_UNIDADES = [
    ("UBS Boa Vista", "UBS", "Rua das Flores, 142", "Boa Vista", "(81) 3355-0101",
     -8.0589, -34.8855, 0, ("07:00", "17:00"),
     ["Clínica médica", "Pediatria", "Ginecologia", "Vacinação", "Curativos", "Pré-natal"]),
    ("UBS Santo Amaro", "UBS", "Rua do Hospício, 480", "Santo Amaro", "(81) 3355-0104",
     -8.0420, -34.8800, 0, ("07:00", "16:00"),
     ["Clínica médica", "Pediatria", "Vacinação", "Curativos"]),
    ("UBS Casa Amarela", "UBS", "Estrada do Arraial, 1200", "Casa Amarela", "(81) 3355-0105",
     -8.0227, -34.9188, 0, ("07:00", "17:00"),
     ["Clínica médica", "Vacinação", "Pré-natal", "Ginecologia"]),
    ("UPA Santo Amaro", "UPA", "Av. Caxangá, 890", "Santo Amaro", "(81) 3355-0202",
     -8.0467, -34.8826, 1, None,
     ["Atendimento de urgência", "Clínica médica", "Raio-X"]),
    ("Policlínica Centro de Saúde", "POLICLINICA", "Rua da Aurora, 300", "Boa Vista", "(81) 3355-0303",
     -8.0630, -34.8760, 0, ("08:00", "16:00"),
     ["Cardiologia", "Ortopedia", "Exames"]),
    ("CAPS Recife Centro", "CAPS", "Rua do Hospício, 100", "Boa Vista", "(81) 3355-0404",
     -8.0575, -34.8890, 0, ("08:00", "17:00"),
     ["Saúde mental"]),
]


def iniciar_banco():
    """Cria o SQLite e o preenche com as unidades de exemplo (só na primeira vez)."""
    if USAR_MYSQL:
        return
    conn = sqlite3.connect(ARQUIVO_DB)
    try:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS unidades_saude (
                id_unidade INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, tipo TEXT NOT NULL,
                endereco TEXT, bairro TEXT, cidade TEXT, uf TEXT, cep TEXT, telefone TEXT,
                latitude REAL, longitude REAL, atendimento_24h INTEGER DEFAULT 0,
                ativa INTEGER DEFAULT 1, unidade_publica INTEGER DEFAULT 1);
            CREATE TABLE IF NOT EXISTS servicos (
                id_servico INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL UNIQUE,
                descricao TEXT, ativo INTEGER DEFAULT 1);
            CREATE TABLE IF NOT EXISTS unidade_servico (
                id_unidade INTEGER NOT NULL, id_servico INTEGER NOT NULL,
                PRIMARY KEY (id_unidade, id_servico));
            CREATE TABLE IF NOT EXISTS horarios_atendimento (
                id_unidade INTEGER NOT NULL, dia_semana TEXT NOT NULL,
                hora_abertura TEXT, hora_fechamento TEXT, fechado INTEGER DEFAULT 0, observacoes TEXT);
        """)
        if conn.execute("SELECT COUNT(*) FROM unidades_saude").fetchone()[0] == 0:
            ids_serv = {}
            for u in _SEED_UNIDADES:
                cur = conn.execute(
                    "INSERT INTO unidades_saude (nome, tipo, endereco, bairro, cidade, uf, telefone, "
                    "latitude, longitude, atendimento_24h) VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (u[0], u[1], u[2], u[3], "Recife", "PE", u[4], u[5], u[6], u[7]))
                id_u = cur.lastrowid
                for nome in u[9]:
                    if nome not in ids_serv:
                        ids_serv[nome] = conn.execute(
                            "INSERT INTO servicos (nome) VALUES (?)", (nome,)).lastrowid
                    conn.execute("INSERT INTO unidade_servico VALUES (?,?)", (id_u, ids_serv[nome]))
                if not u[7]:  # sem 24h: segunda a sexta no horário informado, fim de semana fechado
                    for i, dia in enumerate(DIAS):
                        if i < 5:
                            conn.execute("INSERT INTO horarios_atendimento VALUES (?,?,?,?,0,NULL)",
                                         (id_u, dia, u[8][0], u[8][1]))
                        else:
                            conn.execute("INSERT INTO horarios_atendimento VALUES (?,?,NULL,NULL,1,NULL)",
                                         (id_u, dia))
            conn.commit()
    finally:
        conn.close()


# ======================================================================
# CONSTANTES E UTILITÁRIOS
# ======================================================================

TIPOS = {"HOSPITAL": "Hospital", "UPA": "UPA", "UBS": "UBS",
         "POLICLINICA": "Policlínica", "CAPS": "CAPS"}
DIAS = ["SEGUNDA", "TERCA", "QUARTA", "QUINTA", "SEXTA", "SABADO", "DOMINGO"]  # weekday() 0..6
AVISO_EMERGENCIA = "Em caso de emergência, ligue 192 (SAMU)."


def _agora():
    return datetime.now(FUSO) if FUSO else datetime.now()


def distancia_m(a, b):
    """Distância em metros entre (lat, lon) – Haversine."""
    r = 6371000
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def formatar_dist(m):
    return f"{round(m)} m" if m < 1000 else f"{m / 1000:.1f} km".replace(".", ",")


def _hhmm(valor):
    """TIME do MySQL chega como timedelta -> 'HH:MM'. NULL -> None (00:00 é válido!)."""
    if valor is None:
        return None
    if isinstance(valor, timedelta):
        minutos = int(valor.total_seconds() // 60)
        return f"{minutos // 60:02d}:{minutos % 60:02d}"
    return str(valor)[:5]


def _min(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def aberto_agora(u, agora=None):
    """True/False; None se não há horário cadastrado para hoje."""
    if u["atendimento_24h"]:
        return True
    agora = agora or _agora()
    hoje = DIAS[agora.weekday()]
    h = next((h for h in u["horarios"] if h["dia"] == hoje), None)
    if h is None:
        return None
    if h["fechado"] or h["abre"] is None or h["fecha"] is None:
        return False
    return _min(h["abre"]) <= agora.hour * 60 + agora.minute < _min(h["fecha"])


# ======================================================================
# UNIDADES E SERVIÇOS
# ======================================================================

def _consultar_unidades(id_unidade=None, tipo=None, id_servico=None, bairro=None, cidade=None):
    """Unidades públicas ativas + serviços + horários (3 consultas, sem N+1)."""
    sql = ("SELECT id_unidade, nome, tipo, endereco, bairro, cidade, uf, cep, telefone, "
           "latitude, longitude, atendimento_24h "
           "FROM unidades_saude WHERE ativa = 1 AND unidade_publica = 1")
    params = []
    if id_unidade:
        sql += " AND id_unidade = %s"
        params.append(id_unidade)
    if tipo:
        sql += " AND tipo = %s"
        params.append(tipo)
    if id_servico:
        sql += (" AND id_unidade IN (SELECT id_unidade FROM unidade_servico"
                " WHERE id_servico = %s)")
        params.append(id_servico)
    if bairro:
        sql += " AND bairro LIKE %s"
        params.append(f"%{bairro}%")
    if cidade:
        sql += " AND cidade LIKE %s"
        params.append(f"%{cidade}%")

    linhas = consultar(sql, params)
    if not linhas:
        return []

    ids = [r["id_unidade"] for r in linhas]
    marcadores = ",".join(["%s"] * len(ids))  # só placeholders; valores vão parametrizados
    servs = consultar(
        "SELECT us.id_unidade, s.nome FROM unidade_servico us "
        "JOIN servicos s ON s.id_servico = us.id_servico "
        f"WHERE s.ativo = 1 AND us.id_unidade IN ({marcadores}) ORDER BY s.nome", ids)
    hors = consultar(
        "SELECT id_unidade, dia_semana, hora_abertura, hora_fechamento, fechado, observacoes "
        f"FROM horarios_atendimento WHERE id_unidade IN ({marcadores})", ids)

    servs_por, hors_por = {}, {}
    for s in servs:
        servs_por.setdefault(s["id_unidade"], []).append(s["nome"])
    for h in hors:
        hors_por.setdefault(h["id_unidade"], []).append({
            "dia": h["dia_semana"], "abre": _hhmm(h["hora_abertura"]),
            "fecha": _hhmm(h["hora_fechamento"]), "fechado": bool(h["fechado"]),
            "observacoes": h["observacoes"]})

    unidades = []
    for r in linhas:
        horarios = sorted(hors_por.get(r["id_unidade"], []), key=lambda h: DIAS.index(h["dia"]))
        unidades.append({
            "id": r["id_unidade"], "nome": r["nome"],
            "tipo": r["tipo"], "tipo_nome": TIPOS.get(r["tipo"], r["tipo"]),
            "endereco": r["endereco"], "bairro": r["bairro"], "cidade": r["cidade"],
            "uf": r["uf"], "cep": r["cep"], "telefone": r["telefone"],
            "lat": float(r["latitude"]) if r["latitude"] is not None else None,
            "lon": float(r["longitude"]) if r["longitude"] is not None else None,
            "atendimento_24h": bool(r["atendimento_24h"]),
            "servicos": servs_por.get(r["id_unidade"], []),
            "horarios": horarios,
        })
    return unidades


def buscar_unidades(tipo=None, id_servico=None, bairro=None, cidade=None,
                    limite=3, localizacao=None):
    """Unidades filtradas; ordenadas por distância se houver localização, senão por nome."""
    lista = _consultar_unidades(tipo=tipo, id_servico=id_servico, bairro=bairro, cidade=cidade)
    for u in lista:
        u["aberto"] = aberto_agora(u)
        if localizacao and u["lat"] is not None and u["lon"] is not None:
            u["dist_m"] = distancia_m(localizacao, (u["lat"], u["lon"]))
            u["distancia"] = formatar_dist(u["dist_m"])
            u["minutos"] = max(1, round(u["dist_m"] / 80))  # ~80 m/min a pé
        else:
            u["dist_m"] = u["distancia"] = u["minutos"] = None
    lista.sort(key=lambda u: (u["dist_m"] is None, u["dist_m"] or 0, u["nome"]))
    return lista[:limite]


def obter_unidade(id_unidade):
    lista = _consultar_unidades(id_unidade=id_unidade)
    if not lista:
        return None
    lista[0]["aberto"] = aberto_agora(lista[0])
    return lista[0]


def listar_servicos():
    """Catálogo de serviços de saúde (serve de sugestões clicáveis no front)."""
    return [{"id": r["id_servico"], "nome": r["nome"], "descricao": r["descricao"]}
            for r in consultar("SELECT id_servico, nome, descricao FROM servicos "
                               "WHERE ativo = 1 ORDER BY nome")]


# ======================================================================
# GUIAS PASSO A PASSO (gov.br, INSS, etc.) — ficam no código, não no banco
# ======================================================================

_GUIAS = [
    ("vacina", "Carteira de vacinação digital",
     "carteira de vacinacao,cartao de vacina,comprovante de vacina,conecte sus",
     "https://conectesus-paciente.saude.gov.br/",
     "Abra o site do Conecte SUS (botão abaixo).|Toque em \"Entrar com gov.br\".|"
     "Faça login com seu CPF e senha do gov.br.|No menu, procure por \"Vacinação\" ou \"Carteira de vacinação\".|"
     "Toque em \"Baixar\" ou \"Compartilhar\" para salvar o comprovante."),
    ("cartao_sus", "Cartão Nacional de Saúde (Cartão SUS)",
     "cartao sus,cartao do sus,cns,numero do sus",
     "https://conectesus-paciente.saude.gov.br/",
     "Abra o Conecte SUS (botão abaixo).|Entre com sua conta gov.br.|"
     "No início, procure \"Meus dados\" ou \"Cartão Nacional de Saúde\".|Anote o número ou salve a imagem do cartão."),
    ("inss", "Meu INSS (aposentadoria, benefícios, perícia)",
     "inss,aposentadoria,meu inss,pericia,beneficio,auxilio doenca,extrato",
     "https://meu.inss.gov.br/",
     "Abra o Meu INSS (botão abaixo).|Toque em \"Entrar com gov.br\".|"
     "Use a caixa de busca e digite o que precisa (ex.: \"extrato\", \"agendar perícia\").|"
     "Escolha o serviço na lista e siga as telas até \"Confirmar\"."),
    ("cpf", "CPF – consulta e segunda via",
     "cpf,segunda via do cpf,regularizar cpf,situacao cadastral",
     "https://www.gov.br/receitafederal/pt-br/assuntos/orientacao-tributaria/cadastros/cpf",
     "Abra a página do CPF no site da Receita (botão abaixo).|Procure o serviço \"Consultar situação cadastral\" ou \"Segunda via\".|"
     "Informe o CPF e a data de nascimento.|Siga as instruções para consultar ou imprimir."),
    ("titulo", "Título de eleitor e local de votação",
     "titulo de eleitor,titulo eleitoral,local de votacao,onde votar,zona eleitoral",
     "https://www.tse.jus.br/servicos-eleitorais/titulo-e-local-de-votacao",
     "Abra o site do TSE (botão abaixo).|Escolha \"Consulta ao local de votação\" ou \"Título de eleitor\".|"
     "Informe nome, data de nascimento e nome da mãe (ou número do título).|Confira zona, seção e endereço."),
    ("cadunico", "CadÚnico / Bolsa Família",
     "bolsa familia,cadunico,cad unico,cadastro unico,auxilio brasil",
     "https://www.gov.br/mds/pt-br",
     "O cadastro é feito no CRAS do seu bairro: leve documento com foto, CPF e comprovante de endereço.|"
     "Para consultar benefícios, abra o site do Ministério (botão abaixo).|Procure \"Bolsa Família\" ou \"CadÚnico\" no menu.|"
     "Em caso de dúvida, ligue 156."),
    ("seguro", "Seguro-desemprego",
     "seguro desemprego,seguro-desemprego,fui demitido,demissao",
     "https://www.gov.br/trabalho-e-emprego/pt-br",
     "Abra o site do Ministério do Trabalho (botão abaixo).|Procure \"Seguro-Desemprego\" na busca da página.|"
     "Entre com gov.br e siga \"Solicitar\".|Tenha em mãos a carteira de trabalho e o termo de rescisão."),
    ("iptu", "IPTU e serviços da Prefeitura",
     "iptu,imposto predial,imposto da casa,taxa da prefeitura,segunda via iptu",
     "https://www.recife.pe.gov.br/",
     "Abra o portal da Prefeitura (botão abaixo).|Procure \"Serviços\" > \"IPTU\" (ou use a lupa de busca).|"
     "Informe a inscrição do imóvel ou o CPF.|Escolha \"Segunda via\" ou \"Consultar débitos\"."),
    ("govbr", "Conta gov.br (criar, recuperar senha, níveis)",
     "gov br,conta gov,senha gov,nivel prata,nivel ouro,login gov,esqueci a senha",
     "https://www.gov.br/pt-br",
     "Abra o gov.br (botão abaixo).|Toque em \"Entrar\" (canto superior direito).|"
     "Para recuperar a senha, toque em \"Esqueci minha senha\" e informe o CPF.|"
     "Para subir de nível, entre em \"Selos de confiabilidade\" no seu perfil."),
    ("ouvidoria", "Reclamações e solicitações à Prefeitura (156)",
     "reclamacao,buraco,iluminacao,lixo,ouvidoria,156,denuncia,poste apagado",
     "https://www.recife.pe.gov.br/",
     "Ligue 156 (Central de Atendimento da Prefeitura) ou abra o portal (botão abaixo).|"
     "Escolha o assunto (ex.: iluminação, limpeza urbana).|Informe o endereço e descreva o problema.|"
     "Guarde o número do protocolo para acompanhar."),
]

GUIAS = [
    {"chave": ch, "titulo": ti, "palavras": pa, "url": url, "passos": pas.split("|")}
    for ch, ti, pa, url, pas in _GUIAS
]


def listar_guias():
    return [dict(g) for g in GUIAS]


def obter_guia(chave):
    g = next((g for g in GUIAS if g["chave"] == chave), None)
    return dict(g) if g else None


# ======================================================================
# INTERPRETAÇÃO DA FALA / TEXTO
# ======================================================================

def normalizar(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return " " + re.sub(r"[^a-z0-9 ]", " ", t) + " "


def _tem(texto_norm, palavra):
    p = normalizar(palavra).strip()
    return (f" {p} " in texto_norm) if len(p) <= 4 else (p in texto_norm)


PALAVRAS_TIPO = {
    "posto": "UBS", "ubs": "UBS", "upa": "UPA", "pronto atendimento": "UPA",
    "hospital": "HOSPITAL", "policlinica": "POLICLINICA", "clinica": "POLICLINICA",
    "caps": "CAPS", "saude mental": "CAPS",
}
# palavras que indicam "quero uma unidade" sem filtro
PALAVRAS_GENERICAS = ["unidade", "saude", "perto de mim", "mais proxima", "mais proximo",
                      "atendimento medico"]
# sinônimos por serviço (chave = nome do serviço normalizado, como está em `servicos.nome`)
SINONIMOS_SERVICO = {
    "vacinacao": ["vacina", "vacinar", "imunizacao"],
    "pediatria": ["pediatra", "pediatrico", "crianca", "infantil", "bebe"],
    "atendimento de urgencia": ["urgencia", "emergencia", "passando mal", "pronto socorro"],
    "clinica medica": ["clinico geral", "medico", "consulta", "doente"],
}


def interpretar(texto, servicos=None, guias=None):
    """Frase -> intenção: 'guia' (passo a passo), 'unidade' (busca no banco) ou 'desconhecido'."""
    servicos = servicos if servicos is not None else listar_servicos()
    guias = guias if guias is not None else GUIAS
    t = normalizar(texto)

    melhor_guia, pontos_guia = None, 0
    for g in guias:
        p = sum(1 for k in g["palavras"].split(",") if _tem(t, k))
        if p > pontos_guia:
            melhor_guia, pontos_guia = g["chave"], p

    pontos_un, filtro_tipo = 0, None
    for k, tp in PALAVRAS_TIPO.items():
        if _tem(t, k):
            pontos_un += 1
            filtro_tipo = filtro_tipo or tp
    if any(_tem(t, k) for k in PALAVRAS_GENERICAS):
        pontos_un += 1

    melhor_serv, hits_serv = None, 0
    for s in servicos:
        termos = [s["nome"]] + SINONIMOS_SERVICO.get(normalizar(s["nome"]).strip(), [])
        h = sum(1 for k in termos if _tem(t, k))
        if h > hits_serv:
            melhor_serv, hits_serv = s, h
    if melhor_serv:
        pontos_un += 1

    if pontos_guia and pontos_guia >= pontos_un:
        return {"tipo": "guia", "chave": melhor_guia}
    if pontos_un:
        return {"tipo": "unidade", "filtro_tipo": filtro_tipo,
                "id_servico": melhor_serv["id"] if melhor_serv else None,
                "servico": melhor_serv["nome"] if melhor_serv else None}
    return {"tipo": "desconhecido"}


def processar_comando(texto, localizacao=None, bairro=None, cidade=None):
    """
    Recebe a frase e devolve:
      texto, intencao, mensagem
      unidades (tipo 'unidade') | guia (tipo 'guia')
      aviso    (orientação de emergência, quando fizer sentido)
    Nada daqui é gravado.
    """
    intencao = interpretar(texto)
    resposta = {"texto": texto, "intencao": intencao}

    if intencao["tipo"] == "unidade":
        unidades = buscar_unidades(intencao["filtro_tipo"], intencao["id_servico"],
                                   bairro, cidade, localizacao=localizacao)
        resposta["unidades"] = unidades
        if unidades:
            ordem = "mais próximas" if localizacao else "encontradas"
            resposta["mensagem"] = f"Unidades públicas {ordem}."
        else:
            resposta["mensagem"] = "Não encontrei unidade pública com esse critério."
        urgente = (intencao["servico"] and "urgencia" in normalizar(intencao["servico"])) \
            or intencao["filtro_tipo"] in ("UPA", "HOSPITAL")
        if urgente:
            resposta["aviso"] = AVISO_EMERGENCIA
    elif intencao["tipo"] == "guia":
        guia = obter_guia(intencao["chave"])
        resposta["guia"] = guia
        resposta["mensagem"] = f"Vamos mostrar o passo a passo: {guia['titulo']}."
    else:
        resposta["mensagem"] = "Não identifiquei o que você precisa. Tente falar de outro jeito."
    return resposta


# ======================================================================
# RECONHECIMENTO DE VOZ NO SERVIDOR (opcional – microfone do computador)
# O front-end usa o reconhecimento do próprio navegador; esta rota é um extra.
# ======================================================================

class ErroReconhecimento(Exception):
    """Falha ao captar/entender a voz; a mensagem pode ser mostrada ao usuário."""


def reconhecer_voz(timeout=8, limite_frase=12):
    """Escuta o microfone e devolve o texto. O áudio NÃO é salvo em arquivo."""
    if sr is None:
        raise ErroReconhecimento(
            "O reconhecimento de voz não está instalado (pip install SpeechRecognition pyaudio).")
    r = sr.Recognizer()
    try:
        with sr.Microphone() as fonte:
            r.adjust_for_ambient_noise(fonte, duration=0.5)
            audio = r.listen(fonte, timeout=timeout, phrase_time_limit=limite_frase)
        return r.recognize_google(audio, language="pt-BR")
    except sr.WaitTimeoutError:
        raise ErroReconhecimento("Não ouvi nenhuma voz. Tente de novo.")
    except sr.UnknownValueError:
        raise ErroReconhecimento("Não consegui entender. Fale mais devagar e perto do microfone.")
    except sr.RequestError:
        raise ErroReconhecimento("Sem conexão com o serviço de voz. Verifique a internet.")
    except Exception as ex:
        raise ErroReconhecimento(f"Microfone indisponível ({ex.__class__.__name__}).")


# ======================================================================
# API + PÁGINA (Flask) — o front é servido pelo próprio Flask (mesma origem,
# por isso não precisa de CORS)
# ======================================================================

app = Flask(__name__)
app.json.ensure_ascii = False


def _localizacao(dados):
    """(lat, lon) válidos ou None. Sem localização, o front pode mandar 'bairro'/'cidade'."""
    try:
        lat, lon = float(dados["lat"]), float(dados["lon"])
    except (KeyError, TypeError, ValueError):
        return None
    return (lat, lon) if -90 <= lat <= 90 and -180 <= lon <= 180 else None


@app.get("/")
def pagina_inicial():
    r = Response(PAGINA_HTML, mimetype="text/html")
    r.headers["Cache-Control"] = "no-store"
    return r


@app.get("/api/servicos")
def api_servicos():
    return jsonify(listar_servicos())


@app.get("/api/guias")
def api_guias():
    return jsonify(listar_guias())


@app.get("/api/guias/<chave>")
def api_guia(chave):
    g = obter_guia(chave)
    return (jsonify(g), 200) if g else (jsonify({"erro": "Guia não encontrado."}), 404)


@app.get("/api/unidades/<int:id_unidade>")
def api_unidade(id_unidade):
    u = obter_unidade(id_unidade)
    return (jsonify(u), 200) if u else (jsonify({"erro": "Unidade não encontrada."}), 404)


@app.post("/api/unidades/buscar")
def api_buscar_unidades():
    d = request.get_json(silent=True) or {}
    tipo = (d.get("tipo") or "").upper() or None
    if tipo and tipo not in TIPOS:
        return jsonify({"erro": f"Tipo inválido. Use: {', '.join(TIPOS)}."}), 400
    try:
        id_servico = int(d["id_servico"]) if d.get("id_servico") else None
        limite = min(max(int(d.get("limite", 3)), 1), 20)
    except (TypeError, ValueError):
        return jsonify({"erro": "id_servico e limite devem ser números."}), 400
    unidades = buscar_unidades(tipo, id_servico, d.get("bairro"), d.get("cidade"),
                               limite, _localizacao(d))
    return jsonify(unidades)


@app.post("/api/comando")
def api_comando():
    d = request.get_json(silent=True) or {}
    texto = (d.get("texto") or "").strip()
    if not texto:
        return jsonify({"erro": "Envie o campo 'texto'."}), 400
    return jsonify(processar_comando(texto[:300], _localizacao(d), d.get("bairro"), d.get("cidade")))


@app.post("/api/voz")
def api_voz():
    """Escuta o microfone do computador (via Python) e já processa o comando."""
    d = request.get_json(silent=True) or {}
    try:
        texto = reconhecer_voz()
    except ErroReconhecimento as e:
        return jsonify({"erro": str(e)}), 422
    return jsonify(processar_comando(texto, _localizacao(d), d.get("bairro"), d.get("cidade")))


@app.errorhandler(Exception)
def erro_generico(e):
    if isinstance(e, HTTPException):
        return jsonify({"erro": e.description}), e.code
    app.logger.exception(e)
    return jsonify({"erro": "Erro interno. Tente novamente."}), 500


# ======================================================================
# FRONT-END (HTML + CSS + JavaScript puro) embutido no arquivo
# ======================================================================

CSS_PAGINA = r"""/* VozCidadão — estilos (HTML5 + CSS3 puro). Tokens de cor extraídos das telas do Figma. */
:root{--blue:#1350b8;--onblue:#fff;--navy:#0a1f44;--yellow:#f5c400;--green:#1a7a35;--red:#e8230a;--bg:#f7f7f7;--card:#fff;--txt:#1a1a1a;--mut:#555;--line:#dcdcdc;--tint:#e6eefb}
body.hc{--blue:#ffe600;--onblue:#000;--bg:#000;--card:#111;--txt:#fff;--mut:#e6e6e6;--line:#fff;--tint:#1c1c1c;--navy:#000;--green:#7dff9b;--red:#ff6a55}
*{box-sizing:border-box}
html{font-size:16px}
body{margin:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--txt);background:#dfe4ee repeating-linear-gradient(135deg,transparent 0 22px,#d3d9e6 22px 44px)}
svg{width:1.2em;height:1.2em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
button{font-family:inherit}
:focus-visible{outline:3px solid var(--yellow);outline-offset:2px}
.app{max-width:430px;height:min(calc(100dvh - 32px),880px);margin:16px auto;display:flex;flex-direction:column;background:var(--bg);border-radius:28px;overflow:hidden;box-shadow:0 10px 40px rgba(10,31,68,.25)}
.stripe{height:5px;background:linear-gradient(90deg,#1a8a3a 33.3%,var(--yellow) 33.3% 66.6%,#1350b8 66.6%);flex:none}
.top{display:flex;align-items:center;gap:8px;padding:12px 14px;background:var(--card);border-bottom:1px solid var(--line);flex:none}
.brasao{width:48px;height:48px;border-radius:50%;border:3px solid var(--blue);box-shadow:inset 0 0 0 3px var(--card),inset 0 0 0 5px var(--yellow);display:grid;place-items:center;font-size:.6rem;font-weight:700;color:var(--blue);flex:none}
.org{flex:1;line-height:1.25}.org b{display:block;font-size:.82rem}.org small{font-size:.72rem;color:var(--mut)}
.tool{width:40px;height:40px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--blue);font-weight:800;font-size:.78rem;cursor:pointer;display:grid;place-items:center}
.tool[aria-pressed=true]{background:var(--blue);color:var(--onblue)}
.sub{display:flex;align-items:center;gap:12px;padding:12px 16px;background:var(--card);border-bottom:1px solid var(--line);flex:none}
.sub[hidden]{display:none}
.back{width:48px;height:48px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--blue);cursor:pointer;display:grid;place-items:center}
.kick{font-size:.74rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--blue)}
.sub h2{margin:0;font-size:1.15rem}
main{flex:1;min-height:0;display:flex;flex-direction:column}
.screen{display:none;flex:1;min-height:0;flex-direction:column}.screen.on{display:flex}
.body{flex:1;min-height:0;overflow-y:auto;padding:20px 18px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center}
.body.start{justify-content:flex-start}
.actions{padding:14px 18px;background:var(--card);border-top:1px solid var(--line);display:flex;flex-direction:column;gap:10px;text-align:center;flex:none}
.mut{color:var(--mut);font-size:.88rem;margin:0}.left{align-self:flex-start}
.hero{font-size:1.5rem;line-height:1.25;margin:0;font-weight:800}.hero.mt{margin-top:16px}
.lead{font-size:1.1rem;line-height:1.4;color:var(--mut);margin:0}
.btn{display:flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 16px;border-radius:8px;border:2px solid var(--blue);font-size:1.05rem;font-weight:700;cursor:pointer;width:100%}
.btn.primary{background:var(--blue);color:var(--onblue)}.btn.ghost{background:var(--card);color:var(--blue)}.btn.danger{background:var(--red);border-color:var(--red);color:#fff}
.badge{display:inline-flex;align-items:center;gap:6px;padding:5px 10px;border-radius:4px;font-size:.82rem;font-weight:700;border:1px solid}
.b-blue{background:var(--tint);color:var(--blue);border-color:#a9c0ea}.b-red{background:#fdecea;color:#a31300;border-color:#f3b3aa}.b-green{background:#e9f6ec;color:var(--green);border-color:#a8d5b3}
body.hc .b-red{background:#000}body.hc .b-green{background:#000}
.official{padding:7px 12px}.official svg{width:1em;height:1em}
.brandrow{display:flex;align-self:flex-start;align-items:center;gap:12px;text-align:left}
.logo{width:42px;height:42px;border-radius:8px;background:var(--blue);color:var(--onblue);display:grid;place-items:center}
.brand{margin:0;font-size:1.3rem}.brandrow small{color:var(--mut);font-size:.78rem}
.mic{border:0;background:none;padding:0;cursor:pointer}
.ring{display:grid;place-items:center;width:132px;height:132px;border-radius:50%;border:2px solid #86a6df;background:var(--tint)}
.core{width:84px;height:84px;border-radius:50%;background:var(--blue);color:var(--onblue);border:4px solid var(--card);outline:2px solid var(--blue);display:grid;place-items:center}
.core svg{width:36px;height:36px}
.listening .ring{animation:pulse 1.4s ease-in-out infinite}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.1)}}
.wave{display:flex;gap:6px;align-items:center;height:40px}
.wave i{width:4px;background:var(--blue);border-radius:2px;height:12px;animation:wv 1s ease-in-out infinite}
.wave i:nth-child(2){animation-delay:.1s}.wave i:nth-child(3){animation-delay:.2s}.wave i:nth-child(4){animation-delay:.3s}.wave i:nth-child(5){animation-delay:.15s}.wave i:nth-child(6){animation-delay:.25s}.wave i:nth-child(7){animation-delay:.05s}
@keyframes wv{0%,100%{height:10px}50%{height:36px}}
.tip{align-self:stretch;text-align:left;background:var(--card);border-left:4px solid var(--yellow);padding:12px 14px;line-height:1.45;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.card{align-self:stretch;text-align:left;background:var(--card);border:1px solid var(--line);border-top:4px solid var(--blue);border-radius:8px;padding:16px}
.label{font-size:.78rem;font-weight:700;letter-spacing:.05em;color:var(--mut)}
.quote{font-size:1.2rem;font-weight:700;margin:8px 0 0;line-height:1.35}
.bars{display:flex;gap:4px;align-items:center;margin-top:14px}.bars i{flex:1;height:8px;background:#92aedf;border-radius:2px}.bars i:nth-child(3n){height:16px}.bars i:nth-child(5n){height:12px}
.note{align-self:stretch;text-align:left;border:1px solid;border-radius:6px;padding:12px 14px;display:flex;gap:10px;line-height:1.4}
.note.ok{background:#eaf6ec;border-color:#a8d5b3;color:var(--green)}.note.ok div{color:#1d3d27}
.note.info{background:var(--tint);border-color:#a9c0ea}.note.info svg{color:var(--blue)}
.note.warn{background:#fffbe0;border-color:#efe29a;border-left:4px solid var(--yellow);color:#333;font-size:.9rem}
body.hc .note.ok,body.hc .note.warn{background:#000;color:#fff}body.hc .note.ok div{color:#fff}
.pinbox{width:76px;height:76px;border-radius:50%;background:var(--tint);border:1px solid #a9c0ea;display:grid;place-items:center;color:var(--blue)}.pinbox svg{width:34px;height:34px}
.checks{list-style:none;margin:0;padding:0;align-self:stretch;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:8px}
.checks li{display:flex;gap:12px;align-items:center;padding:12px 14px;border-top:1px solid var(--line)}.checks li:first-child{border:0}.checks svg{color:var(--blue)}
.scroll{padding-top:14px}
.map{position:relative;align-self:stretch;height:105px;border:1px solid var(--line);border-radius:6px;background:var(--card) repeating-linear-gradient(0deg,transparent 0 22px,#e3e6ec 22px 23px),repeating-linear-gradient(90deg,transparent 0 22px,#e3e6ec 22px 23px);overflow:hidden;flex:none}
.road{position:absolute;background:#fff;border:1px solid #d5d9e0}.road.h{left:0;right:0;top:50%;height:10px}.road.v{top:0;bottom:0;left:48%;width:10px}
.me{position:absolute;left:42%;top:50%;width:12px;height:12px;border-radius:50%;background:var(--green);border:2px solid #fff;box-shadow:0 0 0 2px var(--green);transform:translate(-50%,-50%)}
.pin{position:absolute;width:24px;height:24px;border-radius:50% 50% 50% 0;background:var(--blue);transform:rotate(-45deg);display:grid;place-items:center}.pin b{transform:rotate(45deg);color:var(--onblue);font-size:.7rem}
.map em{position:absolute;right:6px;bottom:6px;font-size:.62rem;font-style:normal;font-weight:700;background:var(--card);border:1px solid var(--line);padding:2px 5px;border-radius:3px}
.results{align-self:stretch;display:flex;flex-direction:column;gap:12px}
.ucard{text-align:left;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:14px;display:grid;grid-template-columns:30px 1fr;gap:4px 10px}
.num{width:26px;height:26px;border-radius:50%;background:var(--blue);color:var(--onblue);font-weight:700;font-size:.82rem;display:grid;place-items:center}
.tags{display:flex;gap:6px;flex-wrap:wrap}.ucard h3{margin:10px 0 2px;font-size:1.15rem;grid-column:2}.ucard .addr{grid-column:2;color:var(--mut);font-size:.9rem}
.meta{grid-column:2;display:flex;gap:16px;font-size:.9rem;margin:6px 0}.meta span{display:flex;gap:5px;align-items:center}.meta svg{width:1em;height:1em;color:var(--blue)}.meta b{font-weight:700}
.ucard .btn{grid-column:2;width:auto;justify-self:start;min-height:42px;font-size:.95rem}
.hdrblue{align-self:stretch;text-align:left;background:var(--blue);color:var(--onblue);border-radius:8px;padding:16px;display:flex;gap:14px;align-items:center;border-bottom:5px solid var(--yellow)}
.hdrblue .ic{width:44px;height:44px;border:1px solid rgba(255,255,255,.5);border-radius:8px;display:grid;place-items:center;flex:none}.hdrblue small{font-size:.66rem;font-weight:700;letter-spacing:.04em;display:block}.hdrblue h3{margin:2px 0;font-size:1.3rem}.hdrblue .st{font-size:.72rem;display:flex;gap:6px;align-items:center}.hdrblue .st i{width:8px;height:8px;border-radius:50%;background:#3ddc6a}
.info{align-self:stretch;text-align:left;background:var(--card);border:1px solid var(--line);border-radius:8px}
.row{display:grid;grid-template-columns:24px 1fr;gap:4px 12px;padding:14px;border-top:1px solid var(--line)}.row:first-child{border:0}.row>svg{color:var(--blue)}
.row h4{margin:0;font-size:.85rem;letter-spacing:.04em}.row p{margin:2px 0 0;font-size:1.05rem;grid-column:2}.row .mut{grid-column:2}
.chips{grid-column:2;display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.chips span{background:var(--tint);color:var(--blue);border:1px solid #a9c0ea;border-radius:4px;padding:4px 8px;font-size:.88rem;font-weight:600}
.chat{justify-content:flex-start;align-items:stretch;text-align:left;padding-top:34px}
.me-msg{align-self:flex-end;max-width:80%;background:var(--blue);color:var(--onblue);padding:10px 14px;border-radius:6px;font-size:1.05rem;line-height:1.4}.me-msg b,.bot-msg b{display:block;font-size:.74rem;letter-spacing:.04em}
.bot-msg{align-self:flex-start;max-width:80%;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--yellow);padding:10px 14px;font-size:1.1rem;line-height:1.45}.bot-msg b{color:var(--blue)}
.divider{display:flex;align-items:center;gap:10px;font-size:.62rem;color:var(--mut);margin-top:8px}.divider::before,.divider::after{content:"";flex:1;height:1px;background:var(--line)}
.chat .mic,.chat .mut{align-self:center;text-align:center}
.steps{list-style:none;margin:0;padding:0;align-self:stretch;text-align:left}
.steps li{display:flex;gap:14px;align-items:center;padding:14px 0;border-bottom:1px solid var(--line);font-size:1.1rem}.steps .num{width:34px;height:34px;font-size:1rem;flex:none}
.foot{background:var(--navy);color:#fff;text-align:center;padding:12px 10px 18px;font-size:.7rem;line-height:1.7;flex:none}
.foot a{color:#fff}.foot nav a{margin:0 5px;text-decoration:underline}.foot small{display:block;font-size:.6rem;color:var(--yellow)}
.toast{position:fixed;left:50%;bottom:90px;transform:translate(-50%,20px);background:#222;color:#fff;padding:10px 16px;border-radius:8px;font-size:.9rem;opacity:0;pointer-events:none;transition:.25s;max-width:90%;text-align:center;z-index:9}.toast.show{opacity:1;transform:translate(-50%,0)}
dialog{border:0;border-radius:12px;padding:20px;max-width:360px;background:var(--card);color:var(--txt)}dialog::backdrop{background:rgba(0,0,0,.5)}dialog h3{margin:0 0 8px}dialog p{line-height:1.5}
@media(max-width:480px){.app{margin:0;height:100dvh;border-radius:0;max-width:none}.toast{bottom:110px}}
@media(min-width:768px){.app{max-width:460px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

.typed{align-self:stretch;text-align:left;display:flex;flex-direction:column;gap:6px}
.typedrow{display:flex;gap:8px}
.typedrow input{flex:1;min-width:0;min-height:48px;border:2px solid var(--line);border-radius:8px;padding:0 12px;font:inherit;font-size:1rem;background:var(--card);color:var(--txt)}
.typedrow .btn{width:auto}
.note[hidden]{display:none}
.empty{align-self:stretch;text-align:center;color:var(--mut);padding:20px}
.badge.b-red{background:#fdecea}
"""

JS_PAGINA = r"""/* VozCidadão — lógica do front-end (JavaScript puro) ligada ao backend Flask. */
'use strict';
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const ICON = n => `<svg><use href="#i-${n}"/></svg>`;
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const DIAS_ABREV = { SEGUNDA: 'Seg', TERCA: 'Ter', QUARTA: 'Qua', QUINTA: 'Qui', SEXTA: 'Sex', SABADO: 'Sáb', DOMINGO: 'Dom' };

/* ---------- Chamadas ao backend ---------- */
async function api(caminho, corpo) {
  let r;
  try {
    r = await fetch(caminho, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corpo) });
  } catch { throw new Error('Não consegui falar com o servidor. Ele está rodando?'); }
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.erro || 'Erro ao processar o pedido.');
  return j;
}

/* ---------- Estado e navegação ---------- */
const state = { n: 1, stack: [], text: '', unit: null, units: [], aviso: '', msg: '', guia: null, coords: null };
const TITLES = {
  2: ['VOZCIDADÃO', 'Atendimento por voz'], 3: ['VOZCIDADÃO', 'Atendimento por voz'],
  4: ['ATENDIMENTO POR VOZ', 'Comando recebido'], 5: ['ETAPA 1 DE 2', 'Confirmar busca'], 6: ['ETAPA 2 DE 2', 'Permitir localização'],
  7: [() => `${state.units.length} RESULTADO${state.units.length === 1 ? '' : 'S'} ENCONTRADO${state.units.length === 1 ? '' : 'S'}`, 'Unidades próximas'],
  8: ['REDE MUNICIPAL DE SAÚDE', 'Detalhes da unidade'],
  9: [() => state.unit.nome.toUpperCase(), 'Como chegar?'],
  10: [() => `TRAJETO A PÉ${state.unit.minutos ? ' · ' + state.unit.minutos + ' MIN' : ''}`, 'Orientação'],
  11: ['GUIA', 'Passo a passo']
};

function go(n, { replace = false, back = false } = {}) {
  if (state.n === 3 || state.n === 9) cancelListening();
  if (!back && !replace && state.n !== n) state.stack.push(state.n);
  state.n = n;
  $$('.screen').forEach(s => s.classList.toggle('on', +s.dataset.screen === n));
  const t = TITLES[n];
  $('#sub').hidden = !t;
  if (t) { const f = v => (typeof v === 'function' ? v() : v); $('#subKick').textContent = f(t[0]); $('#subTitle').textContent = f(t[1]); }
  $$('.said').forEach(e => (e.textContent = `“${state.text}”`));
  if (n === 3) startListening(text => {
    if (!text) { toast('Não ouvi nada. Tente de novo ou digite o que precisa.'); return goBack(); }
    state.text = text; go(4, { replace: true });
  });
  if (n === 7) renderResults();
  if (n === 8) renderDetails();
  if (n === 9) renderChat();
  if (n === 10) renderRoute();
  if (n === 11) renderGuia();
  $('.screen.on .body')?.scrollTo(0, 0);
}
const goBack = () => go(state.stack.length ? state.stack.pop() : 1, { back: true });
const recomecar = () => { state.stack = [1]; go(2, { replace: true }); };

/* ---------- Reconhecimento de voz (Web Speech API do navegador) ---------- */
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
let rec = null, onDone = null, finalText = '';
function startListening(cb) {
  onDone = cb; finalText = '';
  if (!SR) { toast('Seu navegador não suporta reconhecimento de voz. Use Chrome/Edge ou digite o texto.'); setTimeout(() => finish(''), 500); return; }
  try {
    rec = new SR(); rec.lang = 'pt-BR'; rec.interimResults = false;
    rec.onresult = e => (finalText = [...e.results].map(r => r[0].transcript).join(' '));
    rec.onerror = e => {
      if (e.error === 'not-allowed' || e.error === 'service-not-allowed') toast('Microfone bloqueado. Libere o acesso no navegador ou digite o texto.');
      else if (e.error === 'network') toast('Sem internet para o reconhecimento de voz do navegador.');
    };
    rec.onend = () => finish(finalText);
    rec.start();
  } catch { rec = null; setTimeout(() => finish(''), 300); }
}
function stopListening() { if (rec) rec.stop(); else finish(''); }
function finish(text) {
  const cb = onDone; onDone = null; rec = null;
  const t = (text || '').trim();
  if (cb) cb(t ? t.replace(/^./, c => c.toUpperCase()) + (/[.?!]$/.test(t) ? '' : '.') : '');
}
function cancelListening() { onDone = null; if (rec) { rec.onend = null; try { rec.abort(); } catch {} rec = null; } }

/* ---------- Voz sintetizada ---------- */
function speak(text) {
  if (!('speechSynthesis' in window)) return toast('Seu navegador não suporta leitura em voz alta.');
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text); u.lang = 'pt-BR'; speechSynthesis.speak(u);
}
const falaDist = d => d.replace(/ m$/, ' metros').replace(/ km$/, ' quilômetros');

/* ---------- Renderização das telas dinâmicas ---------- */
function horariosTexto(u) {
  if (u.atendimento_24h) return '24 horas, todos os dias';
  if (!u.horarios.length) return 'Horário não informado';
  const txt = h => (h.fechado || !h.abre || !h.fecha) ? 'Fechado' : `${h.abre} às ${h.fecha}`;
  const grupos = [];
  u.horarios.forEach(h => {
    const t = txt(h), g = grupos[grupos.length - 1];
    if (g && g.t === t) g.fim = h.dia; else grupos.push({ t, ini: h.dia, fim: h.dia });
  });
  return grupos.map(g => `${g.ini === g.fim ? DIAS_ABREV[g.ini] : DIAS_ABREV[g.ini] + ' a ' + DIAS_ABREV[g.fim]}: ${g.t}`).join(' · ');
}
function renderResults() {
  $('#aviso').hidden = !state.aviso; $('#aviso div').textContent = state.aviso;
  $('#ordem').textContent = state.coords ? 'Ordenadas pela distância da sua localização.' : 'Mostrando unidades de Recife (sem sua localização).';
  $$('.map .pin').forEach((p, i) => (p.style.display = i < state.units.length ? '' : 'none'));
  if (!state.units.length) { $('#results').innerHTML = `<p class="empty">${esc(state.msg || 'Não encontrei unidade pública com esse critério.')}</p>`; return; }
  $('#results').innerHTML = state.units.map((u, i) => `
    <article class="ucard">
      <span class="num">${i + 1}</span>
      <div class="tags"><span class="badge b-blue">${esc(u.tipo_nome)}</span>${u.aberto === true ? '<span class="badge b-green">Aberto agora</span>' : u.aberto === false ? '<span class="badge b-red">Fechado agora</span>' : ''}</div>
      <h3>${esc(u.nome)}</h3><div class="addr">${esc(u.endereco)} — ${esc(u.bairro)}</div>
      <div class="meta">${u.distancia ? `<span>${ICON('pin')}<b>${esc(u.distancia)}</b></span><span>${ICON('clock')}<b>${u.minutos} min a pé</b></span>` : `<span>${ICON('pin')}<b>Distância indisponível</b></span>`}</div>
      <button class="btn ghost" data-unit="${u.id}">Ver detalhes ${ICON('next')}</button>
    </article>`).join('');
}
function renderDetails() {
  const u = state.unit;
  const status = u.aberto === true ? '<span class="st"><i></i>Aberta agora</span>' : u.aberto === false ? '<span class="st">Fechada no momento</span>' : '';
  const tel = u.telefone ? `<a href="tel:${esc(u.telefone.replace(/\D/g, ''))}" style="color:inherit">${esc(u.telefone)}</a>` : 'Não informado';
  $('#details').innerHTML = `
    <div class="hdrblue"><span class="ic">${ICON('heart')}</span><div><small>${esc(u.tipo_nome.toUpperCase())}</small><h3>${esc(u.nome)}</h3>${status}</div></div>
    <div class="info">
      <div class="row">${ICON('pin')}<h4>ENDEREÇO</h4><p>${esc(u.endereco)} — ${esc(u.bairro)}</p><span class="mut">${esc(u.cidade)}, ${esc(u.uf)}${u.distancia ? ' · ' + esc(u.distancia) + ' de distância' : ''}</span></div>
      <div class="row">${ICON('clock')}<h4>HORÁRIO DE ATENDIMENTO</h4><p>${esc(horariosTexto(u))}</p></div>
      <div class="row">${ICON('phone')}<h4>TELEFONE</h4><p>${tel}</p></div>
      <div class="row">${ICON('heart')}<h4>SERVIÇOS DISPONÍVEIS</h4><div class="chips">${u.servicos.length ? u.servicos.map(s => `<span>${esc(s)}</span>`).join('') : '<span>Não informado</span>'}</div></div>
    </div>`;
}
function answerFor(u) {
  return u.distancia
    ? `A ${u.nome} fica a ${falaDist(u.distancia)}. O trajeto a pé leva cerca de ${u.minutos} minutos.`
    : `A ${u.nome} fica em ${u.endereco}, ${u.bairro}.`;
}
function renderChat() {
  $('#userMsg').textContent = '“Como faço para chegar?”';
  $('#botMsg').textContent = answerFor(state.unit);
  $('#micAsk').classList.remove('listening');
  $('#askHint').textContent = 'Toque no microfone e diga como quer chegar.';
}
function passosRota(u) {
  const p = [`Seu destino é a ${u.nome}, em ${u.endereco}, ${u.bairro}.`];
  if (u.distancia) p.push(`São cerca de ${falaDist(u.distancia)}, uns ${u.minutos} minutos a pé.`);
  p.push('Toque em “Abrir no mapa” para ver o trajeto a pé, curva por curva.');
  p.push('Ao chegar, procure a recepção e informe o que você precisa.');
  if (u.tipo === 'UPA' || u.tipo === 'HOSPITAL') p.push('Em caso de emergência, ligue 192 (SAMU).');
  return p;
}
function renderRoute() {
  const u = state.unit;
  $('#route').innerHTML = `
    <div class="hdrblue"><span class="ic">${ICON('pin')}</span><div><small>DESTINO</small><h3>${esc(u.nome)}</h3><span class="st">${u.distancia ? esc(falaDist(u.distancia)) + ' de distância' : esc(u.bairro)}</span></div></div>
    <ol class="steps">${passosRota(u).map((s, i) => `<li><span class="num">${i + 1}</span>${esc(s)}</li>`).join('')}</ol>`;
}
function renderGuia() {
  const g = state.guia;
  $('#guia').innerHTML = `
    <div class="hdrblue"><span class="ic">${ICON('check')}</span><div><small>PASSO A PASSO</small><h3>${esc(g.titulo)}</h3></div></div>
    <ol class="steps">${g.passos.map((s, i) => `<li><span class="num">${i + 1}</span>${esc(s)}</li>`).join('')}</ol>`;
}

/* ---------- Eventos ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('[data-go],[data-act],[data-unit],[data-modal]');
  if (!t) return;
  if (t.dataset.go) go(+t.dataset.go, { replace: 'replace' in t.dataset });
  else if (t.dataset.act === 'back') goBack();
  else if (t.dataset.unit) { state.unit = state.units.find(u => u.id === +t.dataset.unit); go(8); }
  else if (t.dataset.modal) { e.preventDefault(); openModal(t.dataset.modal); }
});
$('#btnBack').onclick = goBack;
$('#micStop').onclick = stopListening;

$('#typedForm').onsubmit = e => {
  e.preventDefault();
  const v = $('#typedText').value.trim();
  if (!v) return toast('Digite o que você precisa.');
  state.text = v; $('#typedText').value = ''; go(4);
};

// Tela 5: o servidor entende o pedido; guias não precisam de localização.
$('#btnConfirm').onclick = async () => {
  try {
    const r = await api('/api/comando', { texto: state.text });
    if (r.intencao.tipo === 'guia') { state.guia = r.guia; go(11); }
    else if (r.intencao.tipo === 'unidade') go(6);
    else { toast(r.mensagem); recomecar(); }
  } catch (e) { toast(e.message); }
};

async function buscar(coords) {
  state.coords = coords;
  const corpo = { texto: state.text };
  if (coords) { corpo.lat = coords.lat; corpo.lon = coords.lon; } else corpo.cidade = 'Recife';
  try {
    const r = await api('/api/comando', corpo);
    state.units = r.unidades || []; state.aviso = r.aviso || ''; state.msg = r.mensagem || '';
    go(7);
  } catch (e) { toast(e.message); }
}
$('#btnAllow').onclick = () => {
  if (!navigator.geolocation) { toast('Localização indisponível: mostrando unidades de Recife.'); return buscar(null); }
  navigator.geolocation.getCurrentPosition(
    p => buscar({ lat: p.coords.latitude, lon: p.coords.longitude }),
    () => { toast('Não foi possível obter a localização: mostrando unidades de Recife.'); buscar(null); },
    { timeout: 8000 });
};
$('#btnDeny').onclick = () => { toast('Tudo bem. Mostrando unidades de Recife.'); buscar(null); };

$('#micAsk').onclick = () => {
  $('#micAsk').classList.add('listening'); $('#askHint').textContent = 'Estou ouvindo. Pode falar…';
  startListening(text => {
    $('#micAsk').classList.remove('listening'); $('#askHint').textContent = 'Toque no microfone para perguntar de novo.';
    if (!text) return toast('Não ouvi nada. Tente de novo.');
    $('#userMsg').textContent = `“${text}”`;
    $('#botMsg').textContent = answerFor(state.unit); speak(answerFor(state.unit));
  });
};
$('#btnMap').onclick = () => {
  const u = state.unit;
  const destino = (u.lat != null && u.lon != null) ? `${u.lat},${u.lon}` : `${u.nome}, ${u.endereco}, ${u.bairro}, ${u.cidade}, ${u.uf}`;
  window.open('https://www.google.com/maps/dir/?api=1&travelmode=walking&destination=' + encodeURIComponent(destino), '_blank', 'noopener');
};
$('#btnListen').onclick = () => speak(`Trajeto até a ${state.unit.nome}. ` + passosRota(state.unit).map((s, i) => `Passo ${i + 1}. ${s}`).join(' '));
$('#btnGuiaOpen').onclick = () => { if (/^https:\/\//.test(state.guia.url)) window.open(state.guia.url, '_blank', 'noopener'); };
$('#btnGuiaListen').onclick = () => speak(`${state.guia.titulo}. ` + state.guia.passos.map((s, i) => `Passo ${i + 1}. ${s}`).join(' '));

/* ---------- Acessibilidade: contraste e tamanho da fonte (salvo no LocalStorage) ---------- */
const prefs = (() => { try { return JSON.parse(localStorage.getItem('vc-prefs')) || {}; } catch { return {}; } })();
function applyPrefs() {
  document.body.classList.toggle('hc', !!prefs.hc);
  $('#btnContrast').setAttribute('aria-pressed', !!prefs.hc);
  document.documentElement.style.fontSize = (prefs.fs || 16) + 'px';
  try { localStorage.setItem('vc-prefs', JSON.stringify(prefs)); } catch {}
}
$('#btnContrast').onclick = () => { prefs.hc = !prefs.hc; applyPrefs(); };
$('#btnFontUp').onclick = () => { prefs.fs = Math.min(22, (prefs.fs || 16) + 2); applyPrefs(); };
$('#btnFontDown').onclick = () => { prefs.fs = Math.max(13, (prefs.fs || 16) - 2); applyPrefs(); };

/* ---------- Toast e modais ---------- */
let tt;
function toast(msg) { const t = $('#toast'); t.textContent = msg; t.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => t.classList.remove('show'), 3500); }
const MODAIS = {
  ouvidoria: ['Ouvidoria', 'Para elogios, sugestões, reclamações ou denúncias, ligue 156 (Central de Atendimento da Prefeitura do Recife). Neste protótipo, o canal é apenas ilustrativo.'],
  lgpd: ['Política de privacidade (LGPD)', 'Sua voz não é armazenada e sua localização é usada somente durante a busca, em conformidade com a Lei Geral de Proteção de Dados (Lei 13.709/2018). Texto ilustrativo do protótipo.'],
  acess: ['Acessibilidade', 'Use os botões no topo para alternar o alto contraste e aumentar (A+) ou diminuir (A−) o tamanho da fonte. Suas escolhas ficam salvas neste navegador.']
};
function openModal(k) { $('#dlgTitle').textContent = MODAIS[k][0]; $('#dlgText').textContent = MODAIS[k][1]; $('#dlg').showModal(); }
$('#dlgClose').onclick = () => $('#dlg').close();

applyPrefs();
go(1, { replace: true });
"""

PAGINA_HTML = (r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VozCidadão — Prefeitura do Recife</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>/*__CSS__*/</style>
</head>
<body>
<!-- Ícones (sprite SVG) -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="i-mic" viewBox="0 0 24 24"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v4M8 22h8"/></symbol>
 <symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/><path d="M9 12l2 2 4-4"/></symbol>
 <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 22s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></symbol>
 <symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
 <symbol id="i-phone" viewBox="0 0 24 24"><path d="M5 3h4l2 5-2.5 1.500a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></symbol>
 <symbol id="i-heart" viewBox="0 0 24 24"><path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.800A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11z"/></symbol>
 <symbol id="i-back" viewBox="0 0 24 24"><path d="M19 12H5M11 6l-6 6 6 6"/></symbol>
 <symbol id="i-next" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
 <symbol id="i-check" viewBox="0 0 24 24"><path d="M4 12l5 5L20 6"/></symbol>
 <symbol id="i-nav" viewBox="0 0 24 24"><path d="M3 11l18-8-8 18-2-8z"/></symbol>
 <symbol id="i-contrast" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 3v18a9 9 0 0 0 0-18z" fill="currentColor"/></symbol>
</svg>

<div class="app" id="app">
 <div class="stripe"></div>
 <header class="top">
  <div class="brasao" aria-hidden="true">Brasão</div>
  <div class="org"><b>Prefeitura do Recife</b><small>Secretaria de Saúde</small></div>
  <button class="tool" id="btnContrast" aria-label="Alternar alto contraste" aria-pressed="false"><svg><use href="#i-contrast"/></svg></button>
  <button class="tool" id="btnFontDown" aria-label="Diminuir fonte">A−</button>
  <button class="tool" id="btnFontUp" aria-label="Aumentar fonte">A+</button>
 </header>

 <div class="sub" id="sub" hidden>
  <button class="back" id="btnBack" aria-label="Voltar"><svg><use href="#i-back"/></svg></button>
  <div><div class="kick" id="subKick"></div><h2 id="subTitle"></h2></div>
 </div>

 <main id="view">
  <!-- TELA 1 — Início -->
  <section class="screen" data-screen="1" aria-label="Início">
   <div class="body">
    <div class="brandrow"><span class="logo"><svg><use href="#i-mic"/></svg></span><div><h1 class="brand">VozCidadão</h1><small>Saúde perto de você</small></div></div>
    <span class="badge b-blue official"><svg><use href="#i-shield"/></svg> Canal oficial de saúde do município</span>
    <button class="mic" data-go="2" aria-label="Começar a falar"><span class="ring"><span class="core"><svg><use href="#i-mic"/></svg></span></span></button>
    <h2 class="hero">Fale o que você precisa. O VozCidadão ajuda você a encontrar.</h2>
    <p class="lead">Use sua voz para buscar uma unidade pública de saúde perto de você.</p>
    <div class="tip"><b>Experimente dizer:</b><br>“Quero encontrar um posto de saúde perto de mim.”</div>
   </div>
   <div class="actions"><button class="btn primary" data-go="2"><svg><use href="#i-mic"/></svg> Começar a falar</button><small class="mut">Atendimento digital acessível e seguro.</small></div>
  </section>

  <!-- TELA 2 — Pronto para ouvir -->
  <section class="screen" data-screen="2" aria-label="Pronto para ouvir">
   <div class="body">
    <span class="badge b-blue">Pronto para ouvir</span>
    <h2 class="hero">Toque no microfone e fale</h2>
    <p class="lead">Diga, de forma natural, qual serviço de saúde você procura.</p>
    <button class="mic" data-go="3" aria-label="Tocar no microfone"><span class="ring"><span class="core"><svg><use href="#i-mic"/></svg></span></span></button>
    <div class="tip"><b>Você pode dizer:</b><br>“Quero encontrar um posto de saúde.”</div>
    <form class="typed" id="typedForm"><label class="mut" for="typedText">Ou digite o que precisa:</label>
     <div class="typedrow"><input id="typedText" type="text" maxlength="300" autocomplete="off" placeholder="Ex.: vacina para criança"><button class="btn primary" type="submit">Buscar</button></div></form>
   </div>
   <div class="actions"><button class="btn ghost" data-act="back">Cancelar</button></div>
  </section>

  <!-- TELA 3 — Ouvindo -->
  <section class="screen" data-screen="3" aria-label="Ouvindo">
   <div class="body">
    <button class="mic listening" id="micStop" aria-label="Toque quando terminar de falar"><span class="ring"><span class="core"><svg><use href="#i-mic"/></svg></span></span></button>
    <div class="wave" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
    <span class="badge b-red">Microfone ativo</span>
    <h2 class="hero" aria-live="polite">Estou ouvindo. Pode falar.</h2>
    <p class="lead">Toque no microfone quando terminar.</p>
   </div>
   <div class="actions"><button class="btn danger" data-act="back">Cancelar</button></div>
  </section>

  <!-- TELA 4 — Comando recebido -->
  <section class="screen" data-screen="4" aria-label="Comando recebido">
   <div class="body start">
    <span class="badge b-green"><svg><use href="#i-check"/></svg> Voz reconhecida com sucesso</span>
    <div class="card"><div class="label">VOCÊ DISSE</div><p class="quote said"></p><div class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="note ok"><svg><use href="#i-check"/></svg><div><b>Entendemos sua solicitação</b><br>Vamos buscar unidades públicas próximas.</div></div>
   </div>
   <div class="actions"><button class="btn primary" data-go="5">Continuar <svg><use href="#i-next"/></svg></button></div>
  </section>

  <!-- TELA 5 — Confirmar busca -->
  <section class="screen" data-screen="5" aria-label="Confirmar busca">
   <div class="body">
    <h2 class="hero mt">Entendi corretamente?</h2>
    <p class="lead">Confira antes de continuar.</p>
    <div class="card"><div class="label">VOCÊ DISSE</div><p class="quote said"></p></div>
    <div class="note info"><svg><use href="#i-shield"/></svg><div><b>Canal oficial e seguro</b><br>Nenhum dado de voz será armazenado.</div></div>
   </div>
   <div class="actions"><button class="btn primary" id="btnConfirm"><svg><use href="#i-check"/></svg> Sim, está correto</button><button class="btn ghost" data-go="2" data-replace><svg><use href="#i-mic"/></svg> Falar novamente</button></div>
  </section>

  <!-- TELA 6 — Localização -->
  <section class="screen" data-screen="6" aria-label="Permitir localização">
   <div class="body">
    <span class="pinbox"><svg><use href="#i-pin"/></svg></span>
    <h2 class="hero">Usar sua localização</h2>
    <p class="lead">Precisamos saber onde você está para mostrar as unidades de saúde mais próximas.</p>
    <ul class="checks">
     <li><svg><use href="#i-shield"/></svg><span><b>Seus dados são protegidos</b> conforme a LGPD</span></li>
     <li><svg><use href="#i-pin"/></svg><span>Uso exclusivo durante esta busca</span></li>
     <li><svg><use href="#i-check"/></svg><span>Não compartilhamos com terceiros</span></li>
    </ul>
    <div class="note warn"><div><b>Proteção de dados (LGPD):</b> sua localização será usada apenas nesta busca e não será armazenada.</div></div>
   </div>
   <div class="actions"><button class="btn primary" id="btnAllow"><svg><use href="#i-pin"/></svg> Permitir</button><button class="btn ghost" id="btnDeny">Agora não</button></div>
  </section>

  <!-- TELA 7 — Resultados -->
  <section class="screen" data-screen="7" aria-label="Unidades próximas">
   <div class="body start scroll">
    <div class="map" role="img" aria-label="Mapa com as unidades próximas"><span class="road h"></span><span class="road v"></span><span class="me"></span><span class="pin" style="left:34%;top:18%"><b>1</b></span><span class="pin" style="left:61%;top:48%"><b>2</b></span><span class="pin" style="left:82%;top:16%"><b>3</b></span><em>Você está aqui</em></div>
    <div class="note warn" id="aviso" hidden><div></div></div>
    <p class="mut left" id="ordem">Ordenadas pela distância da sua localização.</p>
    <div id="results" class="results"></div>
   </div>
  </section>

  <!-- TELA 8 — Detalhes -->
  <section class="screen" data-screen="8" aria-label="Detalhes da unidade">
   <div class="body start" id="details"></div>
   <div class="actions"><b>Pergunte: “Como faço para chegar?”</b><button class="btn primary" data-go="9"><svg><use href="#i-mic"/></svg> Perguntar por voz</button></div>
  </section>

  <!-- TELA 9 — Como chegar -->
  <section class="screen" data-screen="9" aria-label="Como chegar">
   <div class="body chat">
    <div class="me-msg"><b>VOCÊ</b><span id="userMsg">“Como faço para chegar?”</span></div>
    <div class="bot-msg"><b>VOZCIDADÃO</b><span id="botMsg" aria-live="polite"></span></div>
    <div class="divider"><span>FALE AGORA</span></div>
    <button class="mic" id="micAsk" aria-label="Tocar no microfone e dizer como quer chegar"><span class="ring"><span class="core"><svg><use href="#i-mic"/></svg></span></span></button>
    <p class="mut" id="askHint">Toque no microfone e diga como quer chegar.</p>
   </div>
   <div class="actions"><button class="btn primary" data-go="10"><svg><use href="#i-nav"/></svg> Ver orientação</button></div>
  </section>

  <!-- TELA 10 — Orientação -->
  <section class="screen" data-screen="10" aria-label="Orientação">
   <div class="body start" id="route"></div>
   <div class="actions"><button class="btn primary" id="btnMap"><svg><use href="#i-nav"/></svg> Abrir no mapa</button><button class="btn ghost" id="btnListen"><svg><use href="#i-mic"/></svg> Ouvir orientação</button></div>
  </section>
  <!-- TELA 11 — Guia passo a passo (gov.br, INSS, etc.) -->
  <section class="screen" data-screen="11" aria-label="Passo a passo">
   <div class="body start" id="guia"></div>
   <div class="actions"><button class="btn primary" id="btnGuiaOpen"><svg><use href="#i-nav"/></svg> Abrir site oficial</button><button class="btn ghost" id="btnGuiaListen"><svg><use href="#i-mic"/></svg> Ouvir passo a passo</button></div>
  </section>
 </main>

 <footer class="foot">
  <b>Prefeitura do Recife</b> · Telefone <a class="tel" href="tel:156"><b>156</b></a>
  <nav><a href="#" data-modal="ouvidoria">Ouvidoria</a> <a href="#" data-modal="lgpd">Política de privacidade (LGPD)</a> <a href="#" data-modal="acess">Acessibilidade</a></nav>
  <small>Protótipo acadêmico – UNINASSAU. Não é um serviço oficial. Dados de exemplo.</small>
 </footer>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>
<dialog id="dlg"><h3 id="dlgTitle"></h3><p id="dlgText"></p><button class="btn primary" id="dlgClose">Fechar</button></dialog>
<script>/*__JS__*/</script>
</body>
</html>
""").replace("/*__CSS__*/", CSS_PAGINA).replace("/*__JS__*/", JS_PAGINA)


# ======================================================================
# EXECUÇÃO
# ======================================================================

if __name__ == "__main__":
    iniciar_banco()
    porta = int(os.getenv("PORT", "5000"))
    depurar = os.getenv("FLASK_DEBUG") == "1"
    if not depurar:
        threading.Timer(1.2, lambda: webbrowser.open(f"http://127.0.0.1:{porta}")).start()
    print(f"VozCidadão rodando em http://127.0.0.1:{porta}  (Ctrl+C para parar)")
    app.run(host="127.0.0.1", port=porta, debug=depurar)