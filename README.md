<div align="center">

# VozCidadão

**Fale o que você precisa. O VozCidadão ajuda você a encontrar.**

Acessibilidade digital por interação por voz nos serviços públicos de saúde.

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-orange)

Centro Universitário Maurício de Nassau (UNINASSAU) · Campus Recife (Graças) · Semestre 2026.2
Professor responsável: Breno Holanda

🇧🇷 [Português](#portugues) | 🇺🇸 [English](#english)

</div>

---

<a id="portugues"></a>

# Português

## Sumário

1. [Sobre o Projeto](#1-sobre-o-projeto)
2. [Problema Identificado](#2-problema-identificado)
3. [Objetivos](#3-objetivos)
4. [Público-alvo e Benefícios](#4-público-alvo-e-benefícios)
5. [Funcionalidades](#5-funcionalidades)
6. [Fluxo de Funcionamento](#6-fluxo-de-funcionamento)
7. [Tecnologias e Ferramentas](#7-tecnologias-e-ferramentas)
8. [Arquitetura do Sistema](#8-arquitetura-do-sistema)
9. [Reconhecimento Automático de Fala](#9-reconhecimento-automático-de-fala)
10. [Estrutura do Repositório](#10-estrutura-do-repositório)
11. [Banco de Dados](#11-banco-de-dados)
12. [Instalação e Execução (passo a passo)](#12-instalação-e-execução-passo-a-passo)
13. [API e Integração](#13-api-e-integração)
14. [Acessibilidade](#14-acessibilidade)
15. [Segurança e Privacidade](#15-segurança-e-privacidade)
16. [Testes e Qualidade](#16-testes-e-qualidade)
17. [Equipe](#17-equipe)
18. [Cronograma](#18-cronograma)
19. [Roadmap do Projeto](#19-roadmap-do-projeto)
20. [Documentação Complementar](#20-documentação-complementar)
21. [Contribuição](#21-contribuição)
22. [Licença e Créditos](#22-licença-e-créditos)

---

## 1. Sobre o Projeto

O VozCidadão é uma solução digital que busca facilitar o acesso dos cidadãos aos serviços públicos de saúde por meio da interação por voz. A principal jornada é encontrar uma unidade pública de saúde próxima (UPA, UBS, hospital etc.), ver os serviços e horários de atendimento e saber como chegar.

A plataforma permite que o cidadão informe sua necessidade falando ou digitando, reduzindo as dificuldades de interfaces com muitos menus, botões e formulários. O objetivo é tornar a experiência mais simples, intuitiva, acessível e inclusiva.

Trata-se de um projeto acadêmico de desenvolvimento de software com propósito social, na interseção entre tecnologia, acessibilidade digital e serviços públicos de saúde.

| Item | Informação |
|---|---|
| Nome oficial | VozCidadão |
| Instituição | Centro Universitário Maurício de Nassau (UNINASSAU) |
| Campus | Recife (Graças) |
| Semestre | 2026.2 |
| Professor responsável | Breno Holanda |
| Natureza | Projeto acadêmico de desenvolvimento de software |
| Área | Tecnologia, acessibilidade digital e serviços públicos de saúde |

> **Relevância social.** Quando o acesso digital depende de navegar por muitas etapas, parte da população fica dependente de terceiros ou do atendimento presencial. Ao oferecer a voz como forma de interação, o projeto busca ampliar a autonomia do cidadão e contribuir para a inclusão digital.

[↑ Voltar ao início](#portugues)

---

## 2. Problema Identificado

A digitalização dos serviços públicos ampliou as possibilidades de acesso à informação, mas nem todos os cidadãos conseguem utilizar essas plataformas com facilidade. Interfaces baseadas em menus, botões, formulários e várias etapas podem se tornar uma barreira. Em muitos casos, o cidadão sabe exatamente o que precisa, mas não sabe onde clicar ou qual caminho seguir.

As dificuldades afetam, em especial:

- **Pessoas idosas**, que podem ter menor familiaridade com interfaces digitais e maior insegurança ao utilizá-las.
- **Pessoas com deficiência**, para quem interfaces convencionais podem não oferecer formas de interação adequadas.
- **Pessoas com limitações motoras**, para quem manipular menus, botões e formulários pode ser difícil.
- **Pessoas com pouca familiaridade com tecnologia**, que tendem a depender de familiares ou de outras pessoas.
- **Pessoas com dificuldades de navegação em interfaces complexas**, que enfrentam excesso de etapas para tarefas simples.

No contexto da saúde pública, essa barreira pode dificultar o acesso a informações sobre serviços de saúde. O problema está diretamente ligado à inclusão digital e à acessibilidade: um serviço digital que nem todos conseguem usar não cumpre plenamente seu papel público.

[↑ Voltar ao início](#portugues)

---

## 3. Objetivos

### 3.1 Objetivo Geral

Desenvolver uma aplicação web que facilite o acesso dos cidadãos a informações sobre serviços públicos de saúde por meio da interação por voz, promovendo acessibilidade, autonomia e inclusão digital.

### 3.2 Objetivos Específicos

- Permitir que o cidadão expresse sua necessidade por meio da fala.
- Utilizar reconhecimento automático de fala para converter a fala em texto.
- Interpretar a solicitação e confirmar o entendimento com o cidadão antes de apresentar resultados.
- Apresentar informações sobre serviços públicos de saúde de forma clara e objetiva.
- Oferecer uma alternativa de entrada textual para quando a voz não estiver disponível ou não funcionar.
- Organizar e persistir os dados da aplicação em um banco de dados MySQL.
- Adotar boas práticas de acessibilidade, tendo a WCAG 2.2 como referência.
- Documentar a arquitetura, o banco de dados, a API e os testes do projeto.

[↑ Voltar ao início](#portugues)

---

## 4. Público-alvo e Benefícios

**Público-alvo:** pessoas idosas, pessoas com deficiência, pessoas com limitações motoras, pessoas com pouca familiaridade com tecnologia e pessoas com dificuldades de navegação em interfaces complexas. Embora o foco seja a acessibilidade, a solução também pode beneficiar qualquer cidadão que prefira usar comandos de voz.

| Benefício | Descrição |
|---|---|
| Acessibilidade | Oferece uma forma alternativa de interação, reduzindo barreiras das interfaces tradicionais. |
| Autonomia | Permite que o cidadão realize tarefas sem depender de outras pessoas. |
| Simplicidade | Reduz a necessidade de procurar funções em menus e de percorrer várias etapas. |
| Inclusão digital | Torna os serviços públicos digitais acessíveis a perfis variados de usuários. |
| Clareza na comunicação | A confirmação da solicitação mostra ao usuário o que o sistema compreendeu. |
| Redução de barreiras de navegação | O cidadão diz o que precisa em vez de descobrir o caminho até a informação. |

[↑ Voltar ao início](#portugues)

---

## 5. Funcionalidades

O protótipo tem uma interface de 11 telas, servida pelo próprio Flask. A coluna **Situação** indica o que está presente no código. O grupo ainda precisa testar a interface em Chrome e Edge (roteiro em [`docs/roteiro_de_testes.md`](docs/roteiro_de_testes.md)), e por isso nenhum item está marcado como aprovado.

| Funcionalidade | Descrição | Situação |
|---|---|---|
| Interação por voz | O cidadão toca no microfone e fala. A captura é feita no navegador, pela Web Speech API (Chrome ou Edge). | Implementada no código |
| Entrada textual alternativa | Campo de texto com botão **Buscar**, para quando a voz não está disponível ou falha. | Implementada no código |
| Confirmação da solicitação | Tela "Confirmar busca": o sistema mostra o que entendeu antes de listar resultados. | Implementada no código |
| Localização com alternativa | Pede permissão de localização. Se for negada ou indisponível, mostra unidades de Recife sem travar. | Implementada no código |
| Busca de unidades próximas | Lista unidades públicas por tipo e serviço, ordenadas pela distância. | Implementada no código |
| Detalhes da unidade | Endereço, telefone, serviços, horários por dia da semana e se está aberta agora. | Implementada no código |
| "Como chegar?" | Abre o Google Maps com a rota a pé até a unidade escolhida. | Implementada no código |
| Aviso de emergência | Em buscas por UPA, hospital ou urgência, orienta ligar para o SAMU (192). | Implementada no código |
| Alto contraste e tamanho da fonte | Botões para alternar o alto contraste e aumentar ou diminuir a fonte. | Implementada no código |
| Orientação e passo a passo (gov.br, INSS etc.) | Guias que ficam no código e não no banco. Estão fora do escopo de saúde da AV1. **A equipe precisa decidir se mantém e justifica, ou remove.** | Decisão pendente |

**Resumo por situação**

- **Implementadas no código:** todo o fluxo principal da AV1, da voz até o "Como chegar?".
- **Pendente de teste:** a interface em Chrome e Edge, o microfone, a localização e o uso em celular.
- **Decisão pendente:** guias fora do escopo de saúde.

[↑ Voltar ao início](#portugues)
---

## 6. Fluxo de Funcionamento

```mermaid
flowchart TD
    A([Cidadão acessa o VozCidadão]) --> B{Como prefere informar?}
    B -->|Voz| C[Autoriza o microfone e fala]
    B -->|Texto| D[Digita a solicitação]
    C --> E{Fala reconhecida?}
    E -->|Não| F[Mensagem de erro e nova tentativa ou texto]
    F --> B
    E -->|Sim| G[Texto da solicitação]
    D --> G
    G --> H[Back-end interpreta a necessidade]
    H --> I{Entendeu?}
    I -->|Não| J[Pede para o cidadão falar de outro jeito]
    J --> B
    I -->|Sim| K[Confirma o entendimento com o cidadão]
    K --> L[Consulta unidades, serviços e horários no MySQL]
    L --> M[Mostra a lista de unidades]
    M --> N[Detalhes da unidade]
    N --> O[Como chegar?]
```

Caminhos alternativos previstos: permissão do microfone negada, falha no reconhecimento de fala, solicitação não compreendida e uso de entrada textual. Cada etapa do fluxo corresponde a uma das 11 telas da interface.

[↑ Voltar ao início](#portugues)

---

## 7. Tecnologias e Ferramentas

### 7.1 Tecnologias confirmadas

| Camada | Tecnologia | Responsabilidade | Situação |
|---|---|---|---|
| Front-end | HTML5, CSS3 e JavaScript puro | Interface, estilos acessíveis, voz no navegador e chamadas à API. Fica embutido no arquivo `backend/voz_cidadao.py`. | Implementado |
| Voz | Web Speech API do navegador | Converte a fala em texto no navegador do cidadão (Chrome ou Edge). | Implementado |
| Back-end | Python 3.9+ e **Flask** | Regras de negócio, API REST em JSON e entrega da página. | Implementado |
| Banco de dados (oficial) | MySQL 8.0+ | Persistência dos dados, com os scripts `ddl.sql` e `dml.sql`. | Scripts prontos |
| Banco de dados (modo rápido) | SQLite | Demonstração local sem instalar nada. Cria o arquivo `voz_cidadao_app.db`. | Implementado |
| Bibliotecas | `Flask`, `mysql-connector-python` (modo MySQL), `SpeechRecognition` e `pyaudio` (opcionais, só para `/api/voz`) | Servidor, conexão com o MySQL e voz pelo microfone do servidor. | Implementado |
| Versionamento | Git e GitHub | Controle de versão e colaboração. | Em uso |

O front-end não utiliza frameworks. Como a página é servida pelo próprio Flask (mesma origem), o projeto não precisa de CORS.

### 7.2 Decisões técnicas pendentes

| Decisão | Situação |
|---|---|
| Manter ou remover os guias fora do escopo de saúde (gov.br, INSS etc.) | Pendente |
| Separar o front-end em arquivos próprios dentro de `frontend/` | Opcional, melhoria futura |
| Substituir os dados de exemplo por dados oficiais da Prefeitura | Pendente |

> **Mudança em relação à AV1.** A documentação da AV1 previa React ou React Native, Node.js e PostgreSQL. Para a AV2 a equipe adotou HTML5, CSS3 e JavaScript puro, Python (Flask) e MySQL. O edital não fixa tecnologias, e a escolha foi feita pela equipe. [CONFIRMAR o motivo com o grupo e registrar aqui em uma frase]

[↑ Voltar ao início](#portugues)
---

## 8. Arquitetura do Sistema

O VozCidadão é organizado em três camadas: front-end, back-end e banco de dados. O Flask serve a página e a API no mesmo endereço.

```mermaid
flowchart LR
    U([Cidadão]) --> N[Navegador<br/>Chrome ou Edge]
    N -. "Web Speech API<br/>(voz)" .-> V[Serviço de voz<br/>do navegador]
    N -- "HTTP / JSON" --> B[Back-end<br/>Python e Flask]
    B -- "SQL parametrizado" --> D[(MySQL<br/>vozcidadao)]
    B -. "modo rápido" .-> S[(SQLite<br/>voz_cidadao_app.db)]
```

### 8.1 Front-end
- Telas, voz no navegador e campo de texto alternativo.
- Pedido de localização e chamada da API.
- Alto contraste e ajuste de fonte.

### 8.2 Back-end
- API REST em Flask, com respostas em JSON (ver [seção 13](#13-api-e-integração)).
- Interpretação das frases e regras de negócio (distância, aberto agora, aviso de emergência).
- Validação das entradas e consultas parametrizadas ao banco.
- Escolha do banco: MySQL quando `DB_HOST` está definido, SQLite caso contrário.

### 8.3 Banco de Dados
- Armazenamento dos dados de unidades, serviços e horários (ver [seção 11](#11-banco-de-dados)).

[↑ Voltar ao início](#portugues)
---

## 9. Reconhecimento Automático de Fala

O reconhecimento automático de fala (ASR, do inglês *Automatic Speech Recognition*) é um dos principais diferenciais do VozCidadão.

**Como funciona hoje**

- **No navegador (fluxo principal):** a página usa a Web Speech API (`SpeechRecognition` ou `webkitSpeechRecognition`). Ela funciona em Chrome e Edge. O texto reconhecido é enviado ao back-end em `POST /api/comando`.
- **No servidor (extra opcional):** `POST /api/voz` usa a biblioteca `SpeechRecognition` com o microfone da máquina onde o Python roda. Serve só para demonstração local e exige `pip install SpeechRecognition pyaudio`.

**Privacidade da voz**

- O código do projeto não grava áudio nem a frase reconhecida.
- Em geral, o reconhecimento de voz do Chrome e do Edge envia o áudio a um serviço do fabricante do navegador. Esse comportamento não é controlado pelo projeto e deve ser informado ao usuário. [CONFIRMAR com a equipe antes da apresentação]
- No extra `/api/voz`, o áudio é enviado ao serviço de reconhecimento do Google (`recognize_google`).

**Requisitos de projeto**

- **Permissão do microfone:** depende de autorização explícita do usuário. Se for negada, o sistema deve mostrar uma mensagem clara e oferecer o campo de texto.
- **Tratamento de falhas:** informar quando a fala não for reconhecida e oferecer nova tentativa ou entrada textual.
- **Confirmação:** o entendimento do sistema é apresentado ao cidadão antes dos resultados, pois o reconhecimento pode errar.
- **Alternativa textual:** toda tarefa possível por voz pode ser feita por texto.
- **Compatibilidade:** a voz exige Chrome ou Edge. Outros navegadores podem não oferecer o recurso, e o campo de texto continua disponível.

[↑ Voltar ao início](#portugues)
---

## 10. Estrutura do Repositório

```text
ProjetoVozCidadao/
├── backend/
│   ├── voz_cidadao.py         # API Flask, regras de negócio e front-end embutido
│   └── requirements.txt       # dependências Python
├── frontend/
│   └── LEIA-ME.md             # explica onde está o front-end
├── banco_de_dados/
│   ├── modelagem/             # arquivos-fonte da modelagem, se houver (ex.: .mwb)
│   ├── ddl.sql                # criação do banco, tabelas e view
│   └── dml.sql                # dados de demonstração
├── docs/
│   ├── images/
│   │   └── der.png            # diagrama entidade-relacionamento
│   └── roteiro_de_testes.md   # roteiro de testes manuais
├── .gitignore
└── README.md
```

| Caminho | Finalidade |
|---|---|
| `backend/voz_cidadao.py` | Aplicação completa: back-end Flask e front-end (HTML5, CSS3 e JavaScript) no mesmo arquivo. |
| `backend/requirements.txt` | Lista de dependências para `pip install -r`. |
| `frontend/LEIA-ME.md` | Aviso de que o front-end está embutido em `backend/voz_cidadao.py`. |
| `banco_de_dados/ddl.sql` | Script de criação do banco `vozcidadao`, das tabelas e da view. |
| `banco_de_dados/dml.sql` | Script de inserção de dados de demonstração. |
| `docs/images/` | Imagens da documentação, como o DER. |
| `docs/roteiro_de_testes.md` | Roteiro de testes manuais da interface. |

[↑ Voltar ao início](#portugues)
---

## 11. Banco de Dados

**SGBD utilizado:** MySQL 8.0 ou superior. **Nome do banco:** `vozcidadao` (codificação `utf8mb4`).

### 11.1 Modelagem Lógica e DER

O modelo tem quatro tabelas e uma view, com foco na rede pública de saúde. Uma unidade tem vários horários (1:N), e unidades e serviços se relacionam de muitos para muitos (N:N), resolvido pela tabela `unidade_servico`.

![Diagrama entidade-relacionamento do VozCidadão](docs/images/der.png)

### 11.2 Entidades Principais

| Entidade | Responsabilidade | Chave primária | Chaves estrangeiras |
|---|---|---|---|
| `unidades_saude` | Unidades públicas de saúde, com endereço e coordenadas. | `id_unidade` | — |
| `servicos` | Catálogo de serviços de saúde. | `id_servico` | — |
| `unidade_servico` | Liga unidades aos serviços que oferecem (N:N). | `id_unidade` + `id_servico` | `id_unidade` → `unidades_saude`; `id_servico` → `servicos` |
| `horarios_atendimento` | Horário de funcionamento por unidade e dia da semana. | `id_horario` | `id_unidade` → `unidades_saude` |
| `vw_unidades_servicos_horarios` (view) | Reúne unidade, serviço e horário para consultas. | — | — |

**Atributos por entidade**

| Entidade | Atributos |
|---|---|
| `unidades_saude` | `id_unidade`, `nome`, `tipo` (HOSPITAL, UPA, UBS, POLICLINICA, CAPS), `unidade_publica`, `endereco`, `bairro`, `cidade`, `uf`, `cep`, `telefone`, `latitude`, `longitude`, `atendimento_24h`, `ativa` |
| `servicos` | `id_servico`, `nome` (único), `descricao`, `ativo` |
| `unidade_servico` | `id_unidade`, `id_servico`, `observacoes` |
| `horarios_atendimento` | `id_horario`, `id_unidade`, `dia_semana`, `hora_abertura`, `hora_fechamento`, `fechado`, `observacoes` |

**Relacionamentos e regras**

- `unidades_saude` 1:N `horarios_atendimento`: uma unidade tem até um horário por dia da semana (`UNIQUE (id_unidade, dia_semana)`).
- `unidades_saude` N:N `servicos`, por meio de `unidade_servico`.
- As chaves estrangeiras usam `ON DELETE CASCADE` e `ON UPDATE CASCADE`.
- `unidade_publica` só aceita `TRUE`, por uma restrição `CHECK`, porque o escopo do MVP é a rede pública.
- Um horário é válido quando `fechado = TRUE` sem horas, ou `fechado = FALSE` com abertura e fechamento preenchidos.
- A coluna `cidade` permite ampliar a cobertura além de Recife sem alterar a modelagem.

### 11.3 Scripts SQL

| Script | Finalidade | Situação |
|---|---|---|
| `banco_de_dados/ddl.sql` | Cria o banco, as tabelas e a view. Começa com `DROP ... IF EXISTS`, então pode ser executado de novo. **Apaga as tabelas do projeto antes de recriá-las.** | Disponível |
| `banco_de_dados/dml.sql` | Insere 3 unidades, 4 serviços, 7 ligações e 21 horários. Usa `ON DUPLICATE KEY UPDATE`, então não duplica ao repetir. | Disponível |

> **Atenção:** o modo rápido (SQLite) tem dados de exemplo próprios, diferentes dos de `dml.sql`. Os dados do `dml.sql` são **fictícios**, só para demonstração (ex.: "UPA Exemplo Norte", endereços e coordenadas inventados). Antes da apresentação, substitua por dados de fonte oficial da Prefeitura do Recife ou da Secretaria Municipal de Saúde.

[↑ Voltar ao início](#portugues)

---

## 12. Instalação e Execução (passo a passo)

Os comandos valem para Windows (Git Bash ou PowerShell), Linux e macOS. Onde há diferença, ela está indicada. O projeto tem dois modos de banco:

| Modo | Quando usar | O que precisa |
|---|---|---|
| **Rápido (SQLite)** | Ver a aplicação funcionando em poucos minutos. Cria o arquivo `voz_cidadao_app.db` com 6 unidades de exemplo. | Só Python e Flask |
| **MySQL (banco oficial do projeto)** | Demonstração oficial e critério de persistência. Usa os scripts `ddl.sql` e `dml.sql`. | MySQL 8.0+ |

> O modo rápido **não usa** os scripts do banco. Ele cria tabelas próprias, com dados diferentes dos de `dml.sql`. Na apresentação, use o modo MySQL.

### Passo 1. Pré-requisitos

- Git
- Python 3.9 ou superior
- Chrome ou Edge (a voz depende deles)
- MySQL Server 8.0 ou superior, para o modo MySQL (e, se quiser, MySQL Workbench ou DBeaver)

### Passo 2. Clonar o repositório

```bash
git clone https://github.com/Dudad771/ProjetoVozCidadao.git
cd ProjetoVozCidadao/backend
```

### Passo 3. Ambiente virtual e dependências

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Git Bash (Windows)
source .venv/Scripts/activate

# PowerShell (Windows)
.venv\Scripts\Activate.ps1

# Linux ou macOS
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

### Passo 4. Modo rápido (SQLite)

```bash
python voz_cidadao.py
```

O navegador abre sozinho em **http://127.0.0.1:5000**. Na primeira execução, o projeto cria o arquivo `voz_cidadao_app.db`. Para parar, use `Ctrl+C` no terminal.

### Passo 5. Modo MySQL (banco oficial)

**5.1. Carregar o banco.** Na raiz do projeto (`ProjetoVozCidadao`), rode os scripts **nesta ordem**. O `ddl.sql` já cria o banco `vozcidadao`.

```bash
# Git Bash, CMD, Linux ou macOS
mysql -u root -p --default-character-set=utf8mb4 < banco_de_dados/ddl.sql
mysql -u root -p --default-character-set=utf8mb4 < banco_de_dados/dml.sql
```

No PowerShell o símbolo `<` não funciona. Entre no cliente e use `SOURCE`:

```bash
mysql -u root -p --default-character-set=utf8mb4
```

```sql
SOURCE banco_de_dados/ddl.sql;
SOURCE banco_de_dados/dml.sql;
```

No MySQL Workbench ou DBeaver, abra `ddl.sql`, execute, depois abra `dml.sql` e execute também.

> Use `--default-character-set=utf8mb4` ao carregar pelo terminal. Sem isso, os acentos podem ser gravados quebrados e a busca deixa de reconhecer palavras como "vacina".

**5.2. Conferir.**

```sql
USE vozcidadao;
SELECT COUNT(*) FROM unidades_saude;         -- esperado: 3
SELECT COUNT(*) FROM servicos;               -- esperado: 4
SELECT COUNT(*) FROM unidade_servico;        -- esperado: 7
SELECT COUNT(*) FROM horarios_atendimento;   -- esperado: 21
```

**5.3. Criar um usuário só de leitura para a aplicação (recomendado).** Troque `SUA_SENHA` por uma senha sua e **não a registre no repositório**.

```sql
CREATE USER 'vozcidadao_app'@'localhost' IDENTIFIED BY 'SUA_SENHA';
GRANT SELECT ON vozcidadao.* TO 'vozcidadao_app'@'localhost';
FLUSH PRIVILEGES;
```

**5.4. Definir as variáveis e iniciar.** Quando `DB_HOST` existe, o projeto usa o MySQL no lugar do SQLite. Não há usuário padrão: `DB_USER` é obrigatório.

```bash
# Git Bash, Linux ou macOS
export DB_HOST=localhost
export DB_USER=vozcidadao_app
export DB_PASSWORD='SUA_SENHA'
python voz_cidadao.py
```

```powershell
# PowerShell
$env:DB_HOST = "localhost"
$env:DB_USER = "vozcidadao_app"
$env:DB_PASSWORD = "SUA_SENHA"
python voz_cidadao.py
```

| Variável | Padrão | Descrição |
|---|---|---|
| `DB_HOST` | (vazio) | Se definida, ativa o modo MySQL. Ex.: `localhost` |
| `DB_USER` | (nenhum) | Usuário do MySQL. Obrigatório no modo MySQL |
| `DB_PASSWORD` | (vazio) | Senha do usuário |
| `DB_PORT` | `3306` | Porta do MySQL |
| `DB_NAME` | `vozcidadao` | Nome do banco |
| `PORT` | `5000` | Porta da aplicação |
| `FLASK_DEBUG` | (desligado) | `1` liga o modo de desenvolvimento. Não use na apresentação |

O código não lê arquivos `.env`, então defina as variáveis no terminal. Nunca registre senhas ou credenciais neste README ou no repositório.

### Passo 6. Testar a API (opcional)

Com a aplicação rodando, em outro terminal (Git Bash, Linux ou macOS):

```bash
curl http://127.0.0.1:5000/api/servicos

curl -X POST http://127.0.0.1:5000/api/comando \
  -H "Content-Type: application/json" \
  -d '{"texto": "UPA mais próxima", "lat": -8.05, "lon": -34.88}'

curl http://127.0.0.1:5000/api/unidades/1
```

No PowerShell, use o Git Bash para estes comandos, porque `curl` ali é um apelido para outro comando.

### Passo 7. Voz pelo microfone do servidor (opcional)

Só para o endpoint `/api/voz`. A voz da página não precisa disto.

```bash
pip install SpeechRecognition pyaudio
```

### Passo 8. Checklist de verificação

- [ ] A aplicação abre em http://127.0.0.1:5000 sem erros no terminal.
- [ ] No modo MySQL, as contagens do passo 5.2 batem e a busca devolve as unidades de `dml.sql`.
- [ ] A voz funciona em Chrome ou Edge, com o microfone permitido.
- [ ] O campo de texto funciona como alternativa à voz.
- [ ] A busca por "UPA mais próxima" mostra o aviso do SAMU (192).
- [ ] O botão "Como chegar?" abre o Google Maps.
- [ ] Os acentos aparecem corretos.

[↑ Voltar ao início](#portugues)
---

## 13. API e Integração

API REST em Flask, com entrada e saída em JSON, no endereço base `http://127.0.0.1:5000`. A página e a API são servidas pelo mesmo Flask. Os erros voltam sempre em JSON, no formato `{"erro": "mensagem"}`.

| Método | Endpoint | Finalidade | Parâmetros | Resposta |
|---|---|---|---|---|
| GET | `/` | Entrega a página (front-end). | — | HTML |
| GET | `/api/servicos` | Lista os serviços ativos. | — | Lista de `{id, nome, descricao}` |
| GET | `/api/unidades/<id>` | Detalhes de uma unidade. | `id` na URL | Unidade com serviços, horários e `aberto`. `404` se não existir |
| POST | `/api/unidades/buscar` | Busca unidades com filtros. | `tipo`, `id_servico`, `bairro`, `cidade`, `limite` (1 a 20, padrão 3), `lat`, `lon` | Lista de unidades, da mais próxima para a mais distante quando há `lat` e `lon`. `400` para tipo inválido |
| POST | `/api/comando` | Interpreta uma frase e responde. | `texto` (obrigatório, até 300 caracteres), `lat`, `lon`, `bairro`, `cidade` | `texto`, `intencao`, `mensagem`, `unidades` ou `guia`, e `aviso` quando for emergência. `400` se o texto vier vazio |
| POST | `/api/voz` | Escuta o microfone **do servidor** e processa a frase. Extra opcional. | `lat`, `lon`, `bairro`, `cidade` | Igual a `/api/comando`. `422` se a voz falhar |
| GET | `/api/guias` | Lista os guias passo a passo. | — | Lista de guias (fora do escopo de saúde, ver seção 5) |
| GET | `/api/guias/<chave>` | Um guia específico. | `chave` na URL | Guia com passos. `404` se não existir |

**Valores válidos de `tipo`:** `HOSPITAL`, `UPA`, `UBS`, `POLICLINICA`, `CAPS`.

**Campos de cada unidade:** `id`, `nome`, `tipo`, `tipo_nome`, `endereco`, `bairro`, `cidade`, `uf`, `cep`, `telefone`, `lat`, `lon`, `atendimento_24h`, `servicos`, `horarios`, `aberto` (`true`, `false` ou `null` se não há horário cadastrado). Quando a requisição traz localização, vêm também `dist_m`, `distancia` (ex.: "1,2 km") e `minutos` (a pé, estimado).

[↑ Voltar ao início](#portugues)
---

## 14. Acessibilidade

As práticas abaixo são metas de projeto, com a WCAG 2.2 como referência. Este projeto não declara conformidade ou certificação, que dependem de testes.

| Prática | Descrição | Situação |
|---|---|---|
| Interface responsiva | Adaptação a diferentes tamanhos de tela. | Meta, não verificada |
| Contraste adequado | Cores com contraste suficiente entre texto e fundo. | Meta, não verificada |
| Textos legíveis | Tamanho, espaçamento e linguagem simples. | Meta, não verificada |
| Botões com identificação clara | Rótulos textuais compreensíveis em todos os controles. | Meta, não verificada |
| Navegação por teclado | Todas as funções acessíveis sem mouse, com foco visível. | Meta, não verificada |
| Tecnologias assistivas | Estrutura semântica compatível com leitores de tela. | Meta, não verificada |
| Alternativa textual à voz | Toda ação por voz também possível por texto. | Meta, não verificada |
| Feedback visual e textual | Indicação clara de que o sistema está ouvindo, processando ou concluiu. | Meta, não verificada |
| Mensagens de erro compreensíveis | Erros descritos em linguagem simples, com orientação do que fazer. | Meta, não verificada |
| Confirmação de ações | O sistema confirma o entendimento antes de prosseguir. | Meta, não verificada |

[↑ Voltar ao início](#portugues)

---

## 15. Segurança e Privacidade

As recomendações abaixo orientam o desenvolvimento. A implementação ainda precisa ser validada e este projeto não declara conformidade com a LGPD.

**O que o projeto já faz**

- **Nada é gravado:** o back-end não grava voz, frase, histórico de buscas nem localização. A localização viaja só na requisição da busca e é descartada em seguida.
- **Sem dados do usuário no banco:** o modelo não tem tabelas de usuários, buscas, transcrições nem tipo de deficiência.
- **Consultas parametrizadas:** protegem contra injeção de SQL.
- **Validação de entradas:** o back-end valida tipo, números e coordenadas, e limita o texto a 300 caracteres.
- **Sem credenciais padrão:** no modo MySQL, `DB_USER` é obrigatório, sem `root` sem senha por padrão.
- **Acesso local:** o servidor escuta só em `127.0.0.1` e o modo debug fica desligado, a menos que `FLASK_DEBUG=1` seja definido.
- **Escopo público:** o banco só aceita unidades públicas.

**O que precisa de atenção**

- **Áudio da voz:** o reconhecimento do navegador (e o extra `/api/voz`) pode enviar o áudio a serviços externos. Informe isso ao usuário e confirme o comportamento antes da apresentação.
- **Localização:** pedir somente quando necessária, com permissão do usuário, e oferecer a busca sem localização.
- **Usuário do banco:** use o usuário só de leitura do passo 5.3 e não versione senhas.
- **Arquivo `voz_cidadao_app.db`:** é criado no modo rápido. Adicione `*.db` ao `.gitignore` para não enviá-lo ao GitHub.
- **HTTPS:** em uma publicação real, usar conexões cifradas. A voz do navegador em celular exige HTTPS.
- **Cuidados com informações de saúde:** dados de saúde são dados pessoais sensíveis pela LGPD. Qualquer histórico futuro exigiria consentimento e prazo de retenção.

[↑ Voltar ao início](#portugues)
---

## 16. Testes e Qualidade

Marque o andamento conforme os testes forem planejados, executados e aprovados.

| Tipo de teste | Escopo | Planejado | Executado | Aprovado |
|---|---|:---:|:---:|:---:|
| Funcionais | Fluxos principais do sistema | ☐ | ☐ | ☐ |
| Integração | Comunicação entre front-end, back-end e banco | ☐ | ☐ | ☐ |
| Banco de dados | Estrutura, integridade e consultas | ☐ | ☐ | ☐ |
| API | Endpoints, parâmetros e respostas | ☐ | ☐ | ☐ |
| Interface | Usabilidade e comportamento visual | ☐ | ☐ | ☐ |
| Reconhecimento de fala | Captura, reconhecimento, falhas e confirmação | ☐ | ☐ | ☐ |
| Acessibilidade | Teclado, contraste, leitores de tela e demais práticas | ☐ | ☐ | ☐ |

Use o roteiro em [`docs/roteiro_de_testes.md`](docs/roteiro_de_testes.md) e guarde as evidências em `docs/`. Os testes de API feitos até agora usaram MariaDB e SQLite, e não cobriram a interface no navegador nem a voz. Repita em MySQL 8 e em Chrome e Edge antes de marcar como aprovado.

[↑ Voltar ao início](#portugues)

---

## 17. Equipe

| Integrante | Responsabilidade |
|---|---|
| Eduarda | QA / Testes |
| Danilo | Desenvolvimento Back-end |
| Ludmila | Desenvolvimento Front-end |
| Wesley | Banco de Dados / DBA |
| Mateus | Documentação, Repositório e Apresentação |

[↑ Voltar ao início](#portugues)

---

## 18. Cronograma

| Data | Etapa | Entregáveis | Status |
|---|---|---|---|
| 30/10/2026 | Ponto de verificação 1 | Repositório, modelagem lógica e DDL inicial | [ATUALIZAR] |
| 13/11/2026 | Ponto de verificação 2 | Endpoints principais e conexão com o banco | [ATUALIZAR] |
| 27/11/2026 | Ponto de verificação 3 | MVP integrado | [ATUALIZAR] |
| 01/12 a 08/12/2026 | Apresentação oficial | Pitch técnico, repositório final e demonstração | [ATUALIZAR] |

A equipe precisa registrar o andamento real de cada etapa na coluna Status.

[↑ Voltar ao início](#portugues)

---

## 19. Roadmap do Projeto

```mermaid
flowchart LR
    E1[1. Modelagem e<br/>estrutura inicial] --> E2[2. Back-end]
    E2 --> E3[3. Front-end]
    E3 --> E4[4. Integração<br/>com MySQL]
    E4 --> E5[5. Voz no<br/>navegador]
    E5 --> E6[6. Integração<br/>das camadas]
    E6 --> E7[7. Testes e<br/>validações]
    E7 --> E8[8. Apresentação<br/>final]
```

| Etapa | Descrição | Situação |
|---|---|---|
| 1 | Modelagem e estrutura inicial | DER, DDL e DML prontos |
| 2 | Desenvolvimento do back-end | API pronta |
| 3 | Desenvolvimento do front-end | Interface de 11 telas pronta, embutida no back-end |
| 4 | Integração com MySQL | Disponível quando `DB_HOST` é definido |
| 5 | Implementação da interação por voz | Voz no navegador implementada no código |
| 6 | Integração das camadas | Front e back servidos pelo mesmo Flask |
| 7 | Testes e validações | Em andamento (roteiro em `docs/roteiro_de_testes.md`) |
| 8 | Apresentação final | Planejada |

[↑ Voltar ao início](#portugues)
---

## 20. Documentação Complementar

A pasta `docs/` reúne os materiais de apoio do projeto:

- Diagramas, como o DER em `docs/images/der.png`
- Documentação de arquitetura
- Template de Documentação atualizado (entregável do edital)
- Evidências de testes
- Materiais de apresentação

[↑ Voltar ao início](#portugues)

---

## 21. Contribuição

O que segue é uma proposta para validação da equipe.

- **Branches:** manter uma branch principal estável e desenvolver cada tarefa em uma branch própria, com nome que indique o assunto.
- **Commits:** mensagens curtas e descritivas, em um padrão único definido pela equipe. [PREENCHER: padrão]
- **Código Python:** seguir a PEP 8 (nomes em `snake_case`, linhas curtas, funções pequenas) e separar o código em módulos conforme o back-end crescer.
- **Revisão de código:** alterações revisadas por outro integrante antes de entrar na branch principal.
- **Documentação:** atualizar este README e a pasta `docs/` sempre que uma decisão técnica for tomada ou uma funcionalidade for concluída.

[↑ Voltar ao início](#portugues)

---

## 22. Licença e Créditos

**Licença:** a ser definida pela equipe. [PREENCHER]

**Créditos institucionais:** projeto acadêmico desenvolvido no Centro Universitário Maurício de Nassau (UNINASSAU), Campus Recife (Graças), no semestre 2026.2, sob orientação do professor Breno Holanda.

[↑ Voltar ao início](#portugues)

---


<a id="english"></a>

# English

> **Current status:** academic project under development. Items in square brackets, such as [FILL IN] or [UPDATE], mark information that depends on the team.

## Table of Contents

1. [About the Project](#1-about-the-project)
2. [Problem Statement](#2-problem-statement)
3. [Objectives](#3-objectives)
4. [Target Audience and Benefits](#4-target-audience-and-benefits)
5. [Features](#5-features)
6. [Operation Flow](#6-operation-flow)
7. [Technologies and Tools](#7-technologies-and-tools)
8. [Software Architecture](#8-software-architecture)
9. [Automatic Speech Recognition](#9-automatic-speech-recognition)
10. [Repository Structure](#10-repository-structure)
11. [Database](#11-database)
12. [Installation and Setup (step by step)](#12-installation-and-setup-step-by-step)
13. [API and Integration](#13-api-and-integration)
14. [Accessibility](#14-accessibility)
15. [Security and Privacy](#15-security-and-privacy)
16. [Testing and Quality Assurance](#16-testing-and-quality-assurance)
17. [Team](#17-team)
18. [Schedule](#18-schedule)
19. [Project Roadmap](#19-project-roadmap)
20. [Supplementary Documentation](#20-supplementary-documentation)
21. [Contributing](#21-contributing)
22. [License and Credits](#22-license-and-credits)

---

## 1. About the Project

VozCidadão is a digital solution that makes it easier for citizens to access public healthcare services through voice interaction. The main journey is finding a nearby public health unit (UPA, UBS, hospital, etc.), checking its services and opening hours, and knowing how to get there.

The platform lets citizens state their needs by speaking or typing, reducing the difficulties of interfaces with many menus, buttons and forms. The goal is a simpler, more intuitive, accessible and inclusive experience.

It is an academic software development project with a social purpose, at the intersection of technology, digital accessibility and public healthcare services.

| Item | Information |
|---|---|
| Official name | VozCidadão |
| Institution | Centro Universitário Maurício de Nassau (UNINASSAU) |
| Campus | Recife (Graças) |
| Term | 2026.2 |
| Supervising professor | Breno Holanda |
| Nature | Academic software development project |
| Area | Technology, digital accessibility and public healthcare services |

> **Social relevance.** When digital access depends on going through many steps, part of the population ends up relying on other people or on in-person service. By offering voice as a way to interact, the project seeks to increase citizens' autonomy and contribute to digital inclusion.

[↑ Back to top](#english)

---

## 2. Problem Statement

The digitalization of public services has widened access to information, but not every citizen can use these platforms easily. Interfaces based on menus, buttons, forms and multiple steps can become a barrier. In many cases, citizens know exactly what they need but do not know where to click or which path to follow.

The difficulties especially affect:

- **Older adults**, who may be less familiar with digital interfaces and feel less confident using them.
- **People with disabilities**, for whom conventional interfaces may not offer suitable ways of interacting.
- **People with motor limitations**, for whom handling menus, buttons and forms can be hard.
- **People with little technological familiarity**, who tend to depend on relatives or other people.
- **People who struggle to navigate complex interfaces**, who face too many steps for simple tasks.

In public health, this barrier can make it harder to find information about healthcare services. The problem is directly tied to digital inclusion and accessibility: a digital service that not everyone can use does not fully serve its public purpose.

[↑ Back to top](#english)

---

## 3. Objectives

### 3.1 General Objective

To develop a web application that makes it easier for citizens to access information about public healthcare services through voice interaction, promoting accessibility, autonomy and digital inclusion.

### 3.2 Specific Objectives

- Allow citizens to express their needs by speaking.
- Use automatic speech recognition to convert speech into text.
- Interpret the request and confirm the understanding with the citizen before presenting results.
- Present information about public healthcare services clearly and objectively.
- Offer a text input alternative for when voice is unavailable or fails.
- Organize and persist the application's data in a MySQL database.
- Adopt accessibility best practices, using WCAG 2.2 as a reference.
- Document the project's architecture, database, API and tests.

[↑ Back to top](#english)

---

## 4. Target Audience and Benefits

**Target audience:** older adults, people with disabilities, people with motor limitations, people with little technological familiarity and people who struggle to navigate complex interfaces. Although the focus is accessibility, the solution can also benefit any citizen who prefers voice commands.

| Benefit | Description |
|---|---|
| Accessibility | Offers an alternative way of interacting, reducing barriers found in traditional interfaces. |
| Autonomy | Lets citizens carry out tasks without depending on other people. |
| Simplicity | Reduces the need to look for functions in menus and go through multiple steps. |
| Digital inclusion | Makes digital public services accessible to a wider range of users. |
| Clear communication | Confirming the request shows users what the system understood. |
| Fewer navigation barriers | Citizens say what they need instead of figuring out the path to the information. |

[↑ Back to top](#english)

---

## 5. Features

The prototype has an 11-screen interface, served by Flask itself. The **Status** column shows what is present in the code. The team still needs to test the interface in Chrome and Edge (script in [`docs/roteiro_de_testes.md`](docs/roteiro_de_testes.md)), so no item is marked as approved.

| Feature | Description | Status |
|---|---|---|
| Voice interaction | Citizens tap the microphone and speak. Capture happens in the browser, through the Web Speech API (Chrome or Edge). | Implemented in code |
| Alternative text input | Text field with a **Search** button, for when voice is unavailable or fails. | Implemented in code |
| Request confirmation | "Confirm search" screen: the system shows what it understood before listing results. | Implemented in code |
| Location with a fallback | Asks for location permission. If denied or unavailable, shows units in Recife without freezing. | Implemented in code |
| Nearby unit search | Lists public units by type and service, sorted by distance. | Implemented in code |
| Unit details | Address, phone, services, hours per weekday and whether it is open now. | Implemented in code |
| "How do I get there?" | Opens Google Maps with walking directions to the chosen unit. | Implemented in code |
| Emergency notice | For UPA, hospital or urgent-care searches, advises calling SAMU (192). | Implemented in code |
| High contrast and font size | Buttons to toggle high contrast and increase or decrease the font size. | Implemented in code |
| Guidance and step-by-step (gov.br, INSS, etc.) | Guides that live in the code, not in the database. They are outside the AV1 health scope. **The team must decide whether to keep and justify them, or remove them.** | Decision pending |

**Summary by status**

- **Implemented in code:** the whole main AV1 flow, from voice to "How do I get there?".
- **Pending testing:** the interface in Chrome and Edge, the microphone, location and mobile use.
- **Decision pending:** guides outside the health scope.

[↑ Back to top](#english)
---

## 6. Operation Flow

```mermaid
flowchart TD
    A([Citizen opens VozCidadão]) --> B{How to provide the request?}
    B -->|Voice| C[Allows the microphone and speaks]
    B -->|Text| D[Types the request]
    C --> E{Speech recognized?}
    E -->|No| F[Error message and retry or text]
    F --> B
    E -->|Yes| G[Request text]
    D --> G
    G --> H[Back-end interprets the need]
    H --> I{Understood?}
    I -->|No| J[Asks the citizen to rephrase]
    J --> B
    I -->|Yes| K[Confirms the understanding with the citizen]
    K --> L[Queries units, services and hours in MySQL]
    L --> M[Shows the list of units]
    M --> N[Unit details]
    N --> O[How do I get there?]
```

Planned alternative paths: microphone permission denied, speech recognition failure, request not understood and use of text input. Each step of the flow matches one of the 11 screens of the interface.

[↑ Back to top](#english)

---

## 7. Technologies and Tools

### 7.1 Confirmed technologies

| Layer | Technology | Responsibility | Status |
|---|---|---|---|
| Front-end | HTML5, CSS3 and vanilla JavaScript | Interface, accessible styles, in-browser voice and API calls. Embedded in `backend/voz_cidadao.py`. | Implemented |
| Voice | Browser Web Speech API | Converts speech to text in the citizen's browser (Chrome or Edge). | Implemented |
| Back-end | Python 3.9+ and **Flask** | Business rules, JSON REST API and page delivery. | Implemented |
| Database (official) | MySQL 8.0+ | Data persistence, with the `ddl.sql` and `dml.sql` scripts. | Scripts ready |
| Database (quick mode) | SQLite | Local demo with nothing to install. Creates the `voz_cidadao_app.db` file. | Implemented |
| Libraries | `Flask`, `mysql-connector-python` (MySQL mode), `SpeechRecognition` and `pyaudio` (optional, only for `/api/voz`) | Server, MySQL connection and voice through the server's microphone. | Implemented |
| Version control | Git and GitHub | Version control and collaboration. | In use |

The front-end uses no frameworks. Because Flask serves the page itself (same origin), the project does not need CORS.

### 7.2 Pending technical decisions

| Decision | Status |
|---|---|
| Keep or remove the guides outside the health scope (gov.br, INSS, etc.) | Pending |
| Split the front-end into its own files inside `frontend/` | Optional, future improvement |
| Replace the sample data with official City Hall data | Pending |

> **Change from AV1.** The AV1 documentation planned React or React Native, Node.js and PostgreSQL. For AV2 the team adopted HTML5, CSS3 and vanilla JavaScript, Python (Flask) and MySQL. The call for projects does not fix technologies, and the choice was the team's. [CONFIRM the reason with the group and record it here in one sentence]

[↑ Back to top](#english)
---

## 8. Software Architecture

VozCidadão is organized into three layers: front-end, back-end and database. Flask serves the page and the API at the same address.

```mermaid
flowchart LR
    U([Citizen]) --> N[Browser<br/>Chrome or Edge]
    N -. "Web Speech API<br/>(voice)" .-> V[Browser speech<br/>service]
    N -- "HTTP / JSON" --> B[Back-end<br/>Python and Flask]
    B -- "Parameterized SQL" --> D[(MySQL<br/>vozcidadao)]
    B -. "quick mode" .-> S[(SQLite<br/>voz_cidadao_app.db)]
```

### 8.1 Front-End Layer
- Screens, in-browser voice and the alternative text field.
- Location request and API calls.
- High contrast and font size adjustment.

### 8.2 Back-End Layer
- Flask REST API with JSON responses (see [section 13](#13-api-and-integration)).
- Phrase interpretation and business rules (distance, open now, emergency notice).
- Input validation and parameterized database queries.
- Database choice: MySQL when `DB_HOST` is set, SQLite otherwise.

### 8.3 Database Layer
- Storage of unit, service and schedule data (see [section 11](#11-database)).

[↑ Back to top](#english)
---

## 9. Automatic Speech Recognition

Automatic Speech Recognition (ASR) is one of VozCidadão's main differentiators.

**How it works today**

- **In the browser (main flow):** the page uses the Web Speech API (`SpeechRecognition` or `webkitSpeechRecognition`). It works in Chrome and Edge. The recognized text is sent to the back-end through `POST /api/comando`.
- **On the server (optional extra):** `POST /api/voz` uses the `SpeechRecognition` library with the microphone of the machine running Python. It is for local demos only and requires `pip install SpeechRecognition pyaudio`.

**Voice privacy**

- The project's code does not store audio or the recognized phrase.
- In general, Chrome and Edge voice recognition sends audio to a service run by the browser vendor. This behavior is not controlled by the project and should be disclosed to users. [CONFIRM with the team before the presentation]
- In the `/api/voz` extra, audio is sent to Google's recognition service (`recognize_google`).

**Project requirements**

- **Microphone permission:** requires explicit user authorization. If denied, the system should show a clear message and offer the text field.
- **Failure handling:** report when speech is not recognized and offer a retry or text input.
- **Confirmation:** the system's understanding is shown to the citizen before results, since recognition can make mistakes.
- **Text alternative:** every task possible by voice can also be done by text.
- **Compatibility:** voice requires Chrome or Edge. Other browsers may not offer the feature, and the text field remains available.

[↑ Back to top](#english)
---

## 10. Repository Structure

```text
ProjetoVozCidadao/
├── backend/
│   ├── voz_cidadao.py         # Flask API, business rules and embedded front-end
│   └── requirements.txt       # Python dependencies
├── frontend/
│   └── LEIA-ME.md             # explains where the front-end lives
├── banco_de_dados/
│   ├── modelagem/             # modeling source files, if any (e.g. .mwb)
│   ├── ddl.sql                # database, tables and view creation
│   └── dml.sql                # demo data
├── docs/
│   ├── images/
│   │   └── der.png            # entity-relationship diagram
│   └── roteiro_de_testes.md   # manual test script
├── .gitignore
└── README.md
```

| Path | Purpose |
|---|---|
| `backend/voz_cidadao.py` | Full application: Flask back-end and front-end (HTML5, CSS3 and JavaScript) in one file. |
| `backend/requirements.txt` | Dependency list for `pip install -r`. |
| `frontend/LEIA-ME.md` | Notice that the front-end is embedded in `backend/voz_cidadao.py`. |
| `banco_de_dados/ddl.sql` | Script that creates the `vozcidadao` database, tables and view. |
| `banco_de_dados/dml.sql` | Demo data insertion script. |
| `docs/images/` | Documentation images, such as the ERD. |
| `docs/roteiro_de_testes.md` | Manual test script for the interface. |

[↑ Back to top](#english)
---

## 11. Database

**DBMS:** MySQL 8.0 or later. **Database name:** `vozcidadao` (`utf8mb4` encoding).

### 11.1 Logical Model and ERD

The model has four tables and one view, focused on the public health network. A unit has many schedules (1:N), and units and services are related many-to-many (N:N), resolved by the `unidade_servico` table.

![VozCidadão entity-relationship diagram](docs/images/der.png)

### 11.2 Main Entities

| Entity | Responsibility | Primary key | Foreign keys |
|---|---|---|---|
| `unidades_saude` | Public health units, with address and coordinates. | `id_unidade` | — |
| `servicos` | Catalog of health services. | `id_servico` | — |
| `unidade_servico` | Links units to the services they offer (N:N). | `id_unidade` + `id_servico` | `id_unidade` → `unidades_saude`; `id_servico` → `servicos` |
| `horarios_atendimento` | Opening hours per unit and weekday. | `id_horario` | `id_unidade` → `unidades_saude` |
| `vw_unidades_servicos_horarios` (view) | Combines unit, service and schedule for queries. | — | — |

**Attributes per entity**

| Entity | Attributes |
|---|---|
| `unidades_saude` | `id_unidade`, `nome`, `tipo` (HOSPITAL, UPA, UBS, POLICLINICA, CAPS), `unidade_publica`, `endereco`, `bairro`, `cidade`, `uf`, `cep`, `telefone`, `latitude`, `longitude`, `atendimento_24h`, `ativa` |
| `servicos` | `id_servico`, `nome` (unique), `descricao`, `ativo` |
| `unidade_servico` | `id_unidade`, `id_servico`, `observacoes` |
| `horarios_atendimento` | `id_horario`, `id_unidade`, `dia_semana`, `hora_abertura`, `hora_fechamento`, `fechado`, `observacoes` |

**Relationships and rules**

- `unidades_saude` 1:N `horarios_atendimento`: a unit has at most one schedule per weekday (`UNIQUE (id_unidade, dia_semana)`).
- `unidades_saude` N:N `servicos`, through `unidade_servico`.
- Foreign keys use `ON DELETE CASCADE` and `ON UPDATE CASCADE`.
- `unidade_publica` only accepts `TRUE`, through a `CHECK` constraint, because the MVP scope is the public network.
- A schedule is valid when `fechado = TRUE` with no hours, or `fechado = FALSE` with opening and closing times filled in.
- The `cidade` column allows coverage to grow beyond Recife without changing the model.

### 11.3 SQL Scripts

| Script | Purpose | Status |
|---|---|---|
| `banco_de_dados/ddl.sql` | Creates the database, tables and view. Starts with `DROP ... IF EXISTS`, so it can be run again. **It deletes the project's tables before recreating them.** | Available |
| `banco_de_dados/dml.sql` | Inserts 3 units, 4 services, 7 links and 21 schedules. Uses `ON DUPLICATE KEY UPDATE`, so it does not duplicate on repeat. | Available |

> **Warning:** the quick mode (SQLite) has its own sample data, different from `dml.sql`. The `dml.sql` data is **fictional**, for demonstration only (e.g. "UPA Exemplo Norte", invented addresses and coordinates). Before the presentation, replace it with data from an official source of the Recife City Hall or the Municipal Health Department.

[↑ Back to top](#english)

---

## 12. Installation and Setup (step by step)

The commands work on Windows (Git Bash or PowerShell), Linux and macOS. Differences are marked where they exist. The project has two database modes:

| Mode | When to use | What you need |
|---|---|---|
| **Quick (SQLite)** | See the application running in a few minutes. Creates the `voz_cidadao_app.db` file with 6 sample units. | Just Python and Flask |
| **MySQL (the project's official database)** | Official demo and the persistence criterion. Uses the `ddl.sql` and `dml.sql` scripts. | MySQL 8.0+ |

> The quick mode **does not use** the database scripts. It creates its own tables, with data different from `dml.sql`. For the presentation, use MySQL mode.

### Step 1. Prerequisites

- Git
- Python 3.9 or later
- Chrome or Edge (voice depends on them)
- MySQL Server 8.0 or later, for MySQL mode (and, optionally, MySQL Workbench or DBeaver)

### Step 2. Clone the repository

```bash
git clone https://github.com/Dudad771/ProjetoVozCidadao.git
cd ProjetoVozCidadao/backend
```

### Step 3. Virtual environment and dependencies

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
# Git Bash (Windows)
source .venv/Scripts/activate

# PowerShell (Windows)
.venv\Scripts\Activate.ps1

# Linux or macOS
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Step 4. Quick mode (SQLite)

```bash
python voz_cidadao.py
```

The browser opens by itself at **http://127.0.0.1:5000**. On first run, the project creates the `voz_cidadao_app.db` file. To stop, press `Ctrl+C` in the terminal.

### Step 5. MySQL mode (official database)

**5.1. Load the database.** From the project root (`ProjetoVozCidadao`), run the scripts **in this order**. `ddl.sql` already creates the `vozcidadao` database.

```bash
# Git Bash, CMD, Linux or macOS
mysql -u root -p --default-character-set=utf8mb4 < banco_de_dados/ddl.sql
mysql -u root -p --default-character-set=utf8mb4 < banco_de_dados/dml.sql
```

In PowerShell the `<` symbol does not work. Enter the client and use `SOURCE`:

```bash
mysql -u root -p --default-character-set=utf8mb4
```

```sql
SOURCE banco_de_dados/ddl.sql;
SOURCE banco_de_dados/dml.sql;
```

In MySQL Workbench or DBeaver, open `ddl.sql`, run it, then open `dml.sql` and run it too.

> Use `--default-character-set=utf8mb4` when loading from the terminal. Without it, accented characters may be stored corrupted and the search stops recognizing words such as "vacina".

**5.2. Check.**

```sql
USE vozcidadao;
SELECT COUNT(*) FROM unidades_saude;         -- expected: 3
SELECT COUNT(*) FROM servicos;               -- expected: 4
SELECT COUNT(*) FROM unidade_servico;        -- expected: 7
SELECT COUNT(*) FROM horarios_atendimento;   -- expected: 21
```

**5.3. Create a read-only user for the application (recommended).** Replace `YOUR_PASSWORD` with your own password and **do not commit it to the repository**.

```sql
CREATE USER 'vozcidadao_app'@'localhost' IDENTIFIED BY 'YOUR_PASSWORD';
GRANT SELECT ON vozcidadao.* TO 'vozcidadao_app'@'localhost';
FLUSH PRIVILEGES;
```

**5.4. Set the variables and start.** When `DB_HOST` exists, the project uses MySQL instead of SQLite. There is no default user: `DB_USER` is required.

```bash
# Git Bash, Linux or macOS
export DB_HOST=localhost
export DB_USER=vozcidadao_app
export DB_PASSWORD='YOUR_PASSWORD'
python voz_cidadao.py
```

```powershell
# PowerShell
$env:DB_HOST = "localhost"
$env:DB_USER = "vozcidadao_app"
$env:DB_PASSWORD = "YOUR_PASSWORD"
python voz_cidadao.py
```

| Variable | Default | Description |
|---|---|---|
| `DB_HOST` | (empty) | If set, enables MySQL mode. E.g. `localhost` |
| `DB_USER` | (none) | MySQL user. Required in MySQL mode |
| `DB_PASSWORD` | (empty) | User password |
| `DB_PORT` | `3306` | MySQL port |
| `DB_NAME` | `vozcidadao` | Database name |
| `PORT` | `5000` | Application port |
| `FLASK_DEBUG` | (off) | `1` turns on development mode. Do not use it in the presentation |

The code does not read `.env` files, so set the variables in the terminal. Never record passwords or credentials in this README or in the repository.

### Step 6. Test the API (optional)

With the application running, in another terminal (Git Bash, Linux or macOS):

```bash
curl http://127.0.0.1:5000/api/servicos

curl -X POST http://127.0.0.1:5000/api/comando \
  -H "Content-Type: application/json" \
  -d '{"texto": "UPA mais próxima", "lat": -8.05, "lon": -34.88}'

curl http://127.0.0.1:5000/api/unidades/1
```

On Windows, use Git Bash for these commands, because `curl` in PowerShell is an alias for a different command.

### Step 7. Voice through the server's microphone (optional)

Only for the `/api/voz` endpoint. The page's voice does not need this.

```bash
pip install SpeechRecognition pyaudio
```

### Step 8. Verification checklist

- [ ] The application opens at http://127.0.0.1:5000 with no errors in the terminal.
- [ ] In MySQL mode, the step 5.2 counts match and the search returns the `dml.sql` units.
- [ ] Voice works in Chrome or Edge, with the microphone allowed.
- [ ] The text field works as an alternative to voice.
- [ ] Searching "UPA mais próxima" shows the SAMU (192) notice.
- [ ] The "How do I get there?" button opens Google Maps.
- [ ] Accented characters appear correctly.

[↑ Back to top](#english)
---

## 13. API and Integration

Flask REST API with JSON input and output, at base address `http://127.0.0.1:5000`. The page and the API are served by the same Flask. Errors always come back as JSON, in the form `{"erro": "message"}`.

| Method | Endpoint | Purpose | Parameters | Response |
|---|---|---|---|---|
| GET | `/` | Delivers the page (front-end). | — | HTML |
| GET | `/api/servicos` | Lists active services. | — | List of `{id, nome, descricao}` |
| GET | `/api/unidades/<id>` | Details of one unit. | `id` in the URL | Unit with services, schedules and `aberto`. `404` if it does not exist |
| POST | `/api/unidades/buscar` | Searches units with filters. | `tipo`, `id_servico`, `bairro`, `cidade`, `limite` (1 to 20, default 3), `lat`, `lon` | List of units, nearest first when `lat` and `lon` are given. `400` for an invalid type |
| POST | `/api/comando` | Interprets a phrase and responds. | `texto` (required, up to 300 characters), `lat`, `lon`, `bairro`, `cidade` | `texto`, `intencao`, `mensagem`, `unidades` or `guia`, and `aviso` for emergencies. `400` if the text is empty |
| POST | `/api/voz` | Listens to the **server's** microphone and processes the phrase. Optional extra. | `lat`, `lon`, `bairro`, `cidade` | Same as `/api/comando`. `422` if voice fails |
| GET | `/api/guias` | Lists the step-by-step guides. | — | List of guides (outside the health scope, see section 5) |
| GET | `/api/guias/<chave>` | One specific guide. | `chave` in the URL | Guide with steps. `404` if it does not exist |

**Valid values for `tipo`:** `HOSPITAL`, `UPA`, `UBS`, `POLICLINICA`, `CAPS`.

**Fields of each unit:** `id`, `nome`, `tipo`, `tipo_nome`, `endereco`, `bairro`, `cidade`, `uf`, `cep`, `telefone`, `lat`, `lon`, `atendimento_24h`, `servicos`, `horarios`, `aberto` (`true`, `false`, or `null` if no schedule is registered). When the request includes a location, the response also has `dist_m`, `distancia` (e.g. "1,2 km") and `minutos` (estimated walking time).

[↑ Back to top](#english)
---

## 14. Accessibility

The practices below are design goals, with WCAG 2.2 as a reference. This project does not claim conformance or certification, which depend on testing.

| Practice | Description | Status |
|---|---|---|
| Responsive interface | Adapts to different screen sizes. | Goal, not verified |
| Adequate contrast | Sufficient color contrast between text and background. | Goal, not verified |
| Readable text | Size, spacing and plain language. | Goal, not verified |
| Clearly labeled buttons | Understandable text labels on every control. | Goal, not verified |
| Keyboard navigation | All functions available without a mouse, with visible focus. | Goal, not verified |
| Assistive technologies | Semantic structure compatible with screen readers. | Goal, not verified |
| Text alternative to voice | Every voice action also possible by text. | Goal, not verified |
| Visual and text feedback | Clear indication that the system is listening, processing or done. | Goal, not verified |
| Understandable error messages | Errors in plain language, with guidance on what to do. | Goal, not verified |
| Action confirmation | The system confirms its understanding before proceeding. | Goal, not verified |

[↑ Back to top](#english)

---

## 15. Security and Privacy

The recommendations below guide development. The implementation still needs to be validated and this project does not claim LGPD compliance (Brazil's General Data Protection Law).

**What the project already does**

- **Nothing is stored:** the back-end does not store voice, phrase, search history or location. Location travels only in the search request and is discarded right after.
- **No user data in the database:** the model has no tables for users, searches, transcripts or disability type.
- **Parameterized queries:** protect against SQL injection.
- **Input validation:** the back-end validates type, numbers and coordinates, and limits the text to 300 characters.
- **No default credentials:** in MySQL mode, `DB_USER` is required, with no passwordless `root` by default.
- **Local access:** the server listens only on `127.0.0.1` and debug mode stays off unless `FLASK_DEBUG=1` is set.
- **Public scope:** the database only accepts public units.

**What needs attention**

- **Voice audio:** browser voice recognition (and the `/api/voz` extra) may send audio to external services. Tell users and confirm the behavior before the presentation.
- **Location:** request only when needed, with the user's permission, and offer search without location.
- **Database user:** use the read-only user from step 5.3 and do not version passwords.
- **`voz_cidadao_app.db` file:** created in quick mode. Add `*.db` to `.gitignore` so it is not sent to GitHub.
- **HTTPS:** in a real deployment, use encrypted connections. Browser voice on mobile requires HTTPS.
- **Care with health information:** health data is sensitive personal data under the LGPD. Any future history would require consent and a retention period.

[↑ Back to top](#english)
---

## 16. Testing and Quality Assurance

Mark progress as tests are planned, executed and approved.

| Test type | Scope | Planned | Executed | Approved |
|---|---|:---:|:---:|:---:|
| Functional | Main system flows | ☐ | ☐ | ☐ |
| Integration | Communication between front-end, back-end and database | ☐ | ☐ | ☐ |
| Database | Structure, integrity and queries | ☐ | ☐ | ☐ |
| API | Endpoints, parameters and responses | ☐ | ☐ | ☐ |
| Interface | Usability and visual behavior | ☐ | ☐ | ☐ |
| Speech recognition | Capture, recognition, failures and confirmation | ☐ | ☐ | ☐ |
| Accessibility | Keyboard, contrast, screen readers and other practices | ☐ | ☐ | ☐ |

Use the script in [`docs/roteiro_de_testes.md`](docs/roteiro_de_testes.md) and keep the evidence in `docs/`. The API tests run so far used MariaDB and SQLite, and did not cover the browser interface or voice. Repeat them on MySQL 8 and in Chrome and Edge before marking as approved.

[↑ Back to top](#english)

---

## 17. Team

| Member | Responsibility |
|---|---|
| Eduarda | QA / Testing |
| Danilo | Back-End Development |
| Ludmila | Front-End Development |
| Wesley | Database / DBA |
| Mateus | Documentation, Repository and Presentation |

[↑ Back to top](#english)

---

## 18. Schedule

| Date | Stage | Deliverables | Status |
|---|---|---|---|
| 10/30/2026 | Checkpoint 1 | Repository, logical model and initial DDL | [UPDATE] |
| 11/13/2026 | Checkpoint 2 | Main endpoints and database connection | [UPDATE] |
| 11/27/2026 | Checkpoint 3 | Integrated MVP | [UPDATE] |
| 12/01 to 12/08/2026 | Official presentation | Technical pitch, final repository and demonstration | [UPDATE] |

The team needs to record the actual progress of each stage in the Status column.

[↑ Back to top](#english)

---

## 19. Project Roadmap

```mermaid
flowchart LR
    E1[1. Modeling and<br/>initial structure] --> E2[2. Back-end]
    E2 --> E3[3. Front-end]
    E3 --> E4[4. MySQL<br/>integration]
    E4 --> E5[5. Voice in<br/>the browser]
    E5 --> E6[6. Layer<br/>integration]
    E6 --> E7[7. Testing and<br/>validation]
    E7 --> E8[8. Final<br/>presentation]
```

| Stage | Description | Status |
|---|---|---|
| 1 | Modeling and initial structure | ERD, DDL and DML ready |
| 2 | Back-end development | API ready |
| 3 | Front-end development | 11-screen interface ready, embedded in the back-end |
| 4 | MySQL integration | Available when `DB_HOST` is set |
| 5 | Voice interaction implementation | Browser voice implemented in code |
| 6 | Integration of the layers | Front and back served by the same Flask |
| 7 | Testing and validation | In progress (script in `docs/roteiro_de_testes.md`) |
| 8 | Final presentation | Planned |

[↑ Back to top](#english)
---

## 20. Supplementary Documentation

The `docs/` folder gathers the project's supporting materials:

- Diagrams, such as the ERD in `docs/images/der.png`
- Architecture documentation
- Updated Documentation Template (call for projects deliverable)
- Test evidence
- Presentation materials

[↑ Back to top](#english)

---

## 21. Contributing

The following is a proposal for the team to validate.

- **Branches:** keep a stable main branch and develop each task in its own branch, named after its subject.
- **Commits:** short, descriptive messages in a single convention defined by the team. [FILL IN: convention]
- **Python code:** follow PEP 8 (`snake_case` names, short lines, small functions) and split the code into modules as the back-end grows.
- **Code review:** changes reviewed by another member before entering the main branch.
- **Documentation:** update this README and the `docs/` folder whenever a technical decision is made or a feature is completed.

[↑ Back to top](#english)

---

## 22. License and Credits

**License:** to be defined by the team. [FILL IN]

**Institutional credits:** academic project developed at Centro Universitário Maurício de Nassau (UNINASSAU), Recife (Graças) Campus, in the 2026.2 term, under the supervision of Professor Breno Holanda.

[↑ Back to top](#english)
