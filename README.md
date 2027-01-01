# Jardineiro RJ

Site em HTML, CSS e JS, sem WordPress. O domínio é jardineirorj.com.br (ainda não publicado).

## Gerar o site

```
python3 fonte/gerar.py
```

As páginas saem na pasta `site/`, que não vai para o repositório. Abra `site/index.html` no navegador.

## O que editar em `fonte/`

- `negocio.json`: telefone, serviços e dúvidas da página inicial. `"publicar": false` mantém o aviso de prévia e bloqueia o Google.
- `servicos.json`, `bairros.json` e `blog.json`: textos das páginas.
- `lotes/`: textos dos bairros por lote. `python3 fonte/lotes/montar.py` junta tudo em `bairros.json`.
- `formulario.html`: formulário da página de contato. O envio fica em `estatico/enviar-contato.php` e só funciona no domínio, porque precisa de PHP.
- `estatico/`: estilo, fonte, fotos e artes prontas.
- `exportar.py`: refaz as artes a partir das fotos. Precisa do Google Chrome e da biblioteca Pillow.
