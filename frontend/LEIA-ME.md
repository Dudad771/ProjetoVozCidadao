# Front-end

O front-end do VozCidadão (HTML5, CSS3 e JavaScript puro) está **embutido** no arquivo
[`../backend/voz_cidadao.py`](../backend/voz_cidadao.py), nas seções "CSS_PAGINA", "JS_PAGINA" e "PAGINA_HTML".

O Flask entrega a página em `GET /`, então não há nada para executar separadamente: ao rodar
`python voz_cidadao.py`, a interface abre em http://127.0.0.1:5000.

Separar o front-end em arquivos próprios nesta pasta é uma melhoria possível para depois da apresentação.
