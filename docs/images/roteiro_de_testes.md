# Roteiro de testes manuais — VozCidadão

Use **Chrome ou Edge**. Rode a aplicação (veja o README, seção 12) e marque cada linha com ✅ (passou), ❌ (falhou) ou ➖ (não testado).
Anote a data, o navegador e o modo de banco (SQLite ou MySQL) usados.

| Nº | Teste | Resultado esperado | Resultado |
|---|---|---|---|
| 1 | Ativar a voz e permitir o microfone | A tela mostra que está ouvindo | |
| 2 | Dizer "Quero encontrar um posto de saúde perto de mim" | O sistema confirma o que entendeu | |
| 3 | Permitir a localização | Lista de UBS ordenadas por distância | |
| 4 | Escolher uma unidade | Detalhes com endereço, telefone e horário | |
| 5 | Dizer "Como faço para chegar?" | Abre o Google Maps com a rota a pé | |
| 6 | Dizer "UPA mais próxima" ou "estou passando mal" | UPA ou hospital, com o aviso do SAMU (192) | |
| 7 | Dizer "bom dia" | Mensagem de que não entendeu, sem erro | |
| 8 | Negar o microfone | Mensagem clara e o campo de texto disponível | |
| 9 | Negar a localização | Mostra unidades de Recife, sem travar | |
| 10 | Usar o campo de texto (ex.: "vacina para criança") | Mesmo resultado que por voz | |
| 11 | Navegar só com a tecla Tab | Dá para usar tudo sem mouse, com foco visível | |
| 12 | Aumentar o zoom do navegador para 200% | O layout não quebra | |
| 13 | Alternar alto contraste e tamanho da fonte (A−, A+) | A interface continua legível | |
| 14 | Modo MySQL: conferir que as unidades vêm de `dml.sql` | Aparecem as 3 unidades do `dml.sql` | |
| 15 | Acentos nas respostas | Aparecem corretos | |

Para simular celular: F12 no Chrome e ativar o modo de dispositivo. A voz no celular real exige HTTPS.

## Observações
Registre aqui falhas encontradas, com prints se possível, e salve as evidências em `docs/`.
