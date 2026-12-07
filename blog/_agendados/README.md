# Posts agendados

Cada pasta tem `index.html` + `post.json` com a data de publicacao (`data_iso`).
O workflow `.github/workflows/publicar-posts.yml` roda todo dia as 09h (Brasilia) e publica os que atingiram a data.

Pastas iniciadas com `_` sao ignoradas pelo GitHub Pages (Jekyll) e nao ficam acessiveis publicamente.

Para testar sem commitar: `python scripts/publicar-agendados.py --dry-run --data 2026-07-16`

## Aviso juridico

Post que cite lei, juiz ou tribunal precisa do aviso ⚖️ (`class="aviso-legal"`) uma vez, no fim da ultima secao que faz a citacao. Textos por tema e HTML pronto em `SEO-RECOMENDACOES.md` ("Regras que valem por todo post"). O `publicar-agendados.py` avisa no log quando um post publicado cita lei e nao tem o aviso.
