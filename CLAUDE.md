# CLAUDE.md â€” caixa-do-agente

Kit pÃºblico (linnoff88-dev/caixa-do-agente, autor dos commits `linnoff88-dev <linnoff88-dev@gmail.com>`).

- `caixa.sh` â€” roda comando/agente em container descartÃ¡vel (sem rede, sem segredos, tetos). Lista de segredos igual Ã  do `auditar.py`: mudou uma, mude a outra.
- `auditar.py` â€” sÃ³ lÃª configuraÃ§Ãµes; nunca escrever nada na mÃ¡quina do usuÃ¡rio.
- Antes de commitar: `bash testes/teste.sh` â†’ `TUDO OK (18/18)`.
- Guia em `guia/` (PT) + `guia/en/` + `guia/es/`; README em 3 idiomas. Mudou o PT, retraduza os dois.
- Origem: vÃ­deo "A China trouxe nova mensagem: o fim dos agentes" (lives4, 10/11/2026). Sem citar o vÃ­deo de referÃªncia.

## Self-learning

Quando eu for corrigido ou perceber um erro: antes de seguir, acrescente a liÃ§Ã£o como regra de uma linha no TOPO de `## Lessons`.

## Lessons
- `--aplicar` Ã© uma rodada NOVA (nÃ£o aplica o patch lido): ensinar `patch -p1 < caixa-â€¦.patch` para levar exatamente o que foi revisado; o revisor do curso intelecto-v2 pegou o guia dizendo "leia o patch e aplique com --aplicar". (13/11/2026)
- PadrÃ£o `secrets.*` excluÃ­a o mÃ³dulo `secrets.py` (cÃ³digo) da cÃ³pia e quebrava projeto Python na caixa: lista de segredos sÃ³ com extensÃµes de dado (`secrets.json/.yaml/.yml/.toml/.env`, `.secrets`); teste 18. (12/11/2026)
- `npx @deepseek-ai/dsh` sem tag falha (sÃ³ hÃ¡ versÃµes de prÃ©via): usar `@deepseek-ai/dsh@latest`. (10/11/2026)
