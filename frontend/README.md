# VozCidadão — Front-end (Prefeitura do Recife · Secretaria de Saúde)

Protótipo acadêmico (UNINASSAU) em **HTML5 + CSS3 + JavaScript puro**, sem frameworks.

## Como executar
1. Extraia a pasta e abra `index.html` no navegador (duplo clique). Não precisa de servidor.
2. Para usar o microfone e a localização, prefira Chrome/Edge e abra via `http://localhost` (ex.: `python3 -m http.server 8000`), pois alguns navegadores bloqueiam esses recursos em `file://`.

## Telas e fluxo
1 Início → 2 Pronto para ouvir → 3 Ouvindo → 4 Comando recebido → 5 Confirmar busca → 6 Permitir localização → 7 Unidades próximas → 8 Detalhes da unidade → 9 Como chegar? → 10 Orientação.
O botão voltar, "Cancelar", "Falar novamente" e "Agora não" estão todos ligados ao fluxo.

## Funcionalidades
- Reconhecimento de voz (Web Speech API, pt-BR); sem suporte ou sem permissão, usa uma frase de exemplo (simulação).
- Leitura em voz alta da resposta e da orientação (speechSynthesis).
- Permissão de localização (Geolocation API).
- Alto contraste e A−/A+, salvos no LocalStorage.
- Modais de Ouvidoria, LGPD e Acessibilidade; telefone 156 clicável; "Abrir no mapa" abre rotas a pé no Google Maps.
- Responsivo (celular, tablet e desktop).

## O que depende de Back-end (hoje simulado)
- Lista de unidades, distâncias, horários e serviços (`UNITS` em `js/app.js`).
- Cálculo de distância pela localização real (as coordenadas obtidas hoje não são usadas).
- Interpretação da intenção do comando de voz (hoje a busca sempre retorna as 3 unidades).
- Texto oficial de Ouvidoria e política de privacidade.

## Estrutura
```
index.html   css/style.css   js/app.js   README.md
```
As 10 telas são seções de uma única página (SPA simples), o que evita duplicar cabeçalho, rodapé e scripts.
