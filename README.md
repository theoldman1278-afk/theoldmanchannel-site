# theoldmanchannel.com

Site do The Old Man Channel com os mods de Farming Simulator 25.

- Páginas em PT (`/`) e EN (`/en/`), HTML estático em `public/`, sem build. Cloudflare Workers serve `public/` (ver `wrangler.jsonc`).
- Para mudar textos, versões ou links: editar `tools/build.py` e correr `python3 tools/build.py`.
- Os ficheiros .zip dos mods vão para GitHub Releases (não para este repositório).
- Publicado pelo Cloudflare em theoldmanchannel.com.
