ï»¿# CLAUDE.md ê¢â¬â caixa-do-agente

Kit pêÂºblico (linnoff88-dev/caixa-do-agente, autor dos commits `linnoff88-dev <linnoff88-dev@gmail.com>`).

- `caixa.sh` ê¢â¬â roda comando/agente em container descartêÂ¡vel (sem rede, sem segredos, tetos). Lista de segredos igual êÂ  do `auditar.py`: mudou uma, mude a outra.
- `auditar.py` ê¢â¬â sêÂ³ lêÂª configuraêÂ§êÂµes; nunca escrever nada na mêÂ¡quina do usuêÂ¡rio.
- Antes de commitar: `bash testes/teste.sh` ê¢â â `TUDO OK (18/18)`.
- Guia em `guia/` (PT) + `guia/en/` + `guia/es/`; README em 3 idiomas. Mudou o PT, retraduza os dois.
- Origem: vêÂ­deo "A China trouxe nova mensagem: o fim dos agentes" (lives4, 10/11/2026). Sem citar o vêÂ­deo de referêÂªncia.

## Self-learning

Quando eu for corrigido ou perceber um erro: antes de seguir, acrescente a liêÂ§êÂ£o como regra de uma linha no TOPO de `## Lessons`.

## Lessons
- `--aplicar` êÂ© uma rodada NOVA (nêÂ£o aplica o patch lido): ensinar `patch -p1 < caixa-ê¢â¬Â¦.patch` para levar exatamente o que foi revisado; o revisor do curso intelecto-v2 pegou o guia dizendo "leia o patch e aplique com --aplicar". (13/11/2026)
- PadrêÂ£o `secrets.*` excluêÂ­a o mêÂ³dulo `secrets.py` (cêÂ³digo) da cêÂ³pia e quebrava projeto Python na caixa: lista de segredos sêÂ³ com extensêÂµes de dado (`secrets.json/.yaml/.yml/.toml/.env`, `.secrets`); teste 18. (12/11/2026)
- `npx @deepseek-ai/dsh` sem tag falha (sêÂ³ hêÂ¡ versêÂµes de prêÂ©via): usar `@deepseek-ai/dsh@latest`. (10/11/2026)
