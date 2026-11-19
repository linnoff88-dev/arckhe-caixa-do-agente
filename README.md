# caixa-do-agente

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


[![Caixa do agente](guia/assets/banner.jpg)](https://inematds.github.io/caixa-do-agente/guia/)

**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**


## ðŸŽ¬ Assista ao vÃ­deo

**A China trouxe nova mensagem: o fim dos agentes**: https://www.youtube.com/watch?v=XX_yzA8xyt0 Â· versÃ£o vertical: https://www.youtube.com/watch?v=9LB89_ImgPo

**Seu agente de IA lÃª suas senhas: a caixa do agente em palavras simples**: https://www.youtube.com/watch?v=PiBmzECMBrk

## O que Ã©

A caixa-do-agente Ã© um kit gratuito do INEMA para quem jÃ¡ usa agentes de IA no computador (Claude Code, Codex,
DeepSeek Harness) e quer que eles trabalhem com seguranÃ§a. A ideia vem do que a DeepSeek mostrou: **modelo +
harness = agente**, e o que faz o agente render Ã© o harness, com o trabalho rodando numa caixa que nasce, executa
e Ã© destruÃ­da. O kit traz o `caixa.sh`, que roda qualquer agente ou comando numa caixa Docker descartÃ¡vel, sem
rede e sem os seus `.env`, e o `auditar.py`, que dÃ¡ nota de 0 a 10 ao harness que vocÃª jÃ¡ usa. VocÃª precisa de
Docker sem `sudo` e Python 3 (Linux; no macOS, `brew install coreutils`).

## ðŸ“– Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/caixa-do-agente/guia/**

## Em 1 minuto

```bash
git clone https://github.com/inematds/caixa-do-agente && cd caixa-do-agente

# 1. nota do seu harness (sÃ³ lÃª, nÃ£o muda nada)
python3 auditar.py ~/meu-projeto

# 2. rodar algo numa caixa descartÃ¡vel: cria â†’ roda â†’ destrÃ³i
./caixa.sh ~/meu-projeto -- npm test

# 3. agente com a chave do modelo: sÃ³ a variÃ¡vel pedida entra na caixa
./caixa.sh ~/meu-projeto --rede --env ANTHROPIC_API_KEY -- npx -y @anthropic-ai/claude-code -p "rode os testes" --dangerously-skip-permissions

# 4. provar que a caixa funciona (18 checagens)
bash testes/teste.sh
```

## O processo, do inÃ­cio ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/caixa-do-agente` | vocÃª |
| 2 | Provar a caixa | `bash testes/teste.sh` â†’ `TUDO OK (18/18)` | âš™ï¸ script |
| 3 | Nota do harness | `python3 auditar.py ~/meu-projeto` | âš™ï¸ script |
| 4 | Rodar na caixa | `./caixa.sh ~/meu-projeto -- <comando>` | âš™ï¸ script |
| 5 | Revisar o patch | `less caixa-*.patch` | vocÃª |
| 6 | Aplicar o que vocÃª leu (se quiser) | `cd ~/meu-projeto && patch -p1 < caixa-*.patch` | vocÃª |
| 7 | Fechar a camada que faltou | o kit que o auditor apontou | vocÃª |

## O ciclo da caixa

Ficam fora da cÃ³pia: `.env`, chaves e credenciais, `node_modules` e `.venv`. Agente com tela (login pela assinatura): `--interativo`.


| passo | o que acontece |
|---|---|
| **1. Criar** | cÃ³pia do projeto numa pasta temporÃ¡ria, **sem** `.env`, chaves `.pem`, `id_rsa`, `credentials*.json`â€¦ |
| **2. Caixa** | o comando roda num container **sem rede** (`--rede` libera), com teto de memÃ³ria, CPU, processos e tempo, sem privilÃ©gios |
| **3. Destruir** | mostra quantos arquivos mudaram, salva um `.patch`, apaga o container e a cÃ³pia |

O projeto original sÃ³ muda se vocÃª aplicar: `patch -p1 < caixa-â€¦.patch` dentro do projeto leva exatamente o que vocÃª leu. O `--aplicar` faz uma rodada NOVA e pergunta antes de copiar; leia o patch dessa rodada antes de responder `s` (com agente, cada rodada sai diferente).
O `--aplicar` copia arquivos novos e alterados; arquivo apagado dentro da caixa nÃ£o Ã© apagado no original.

## As 6 camadas que o auditor confere

| camada | o que olha | se faltar, veja |
|---|---|---|
| Caixa (sandbox) | sandbox do Claude Code, `sandbox_mode` do Codex, sandbox do dsh | `caixa.sh` Â· [rea-sem-travas](https://inematds.github.io/rea-sem-travas/guia/) |
| AprovaÃ§Ã£o | nenhum harness no modo "pula tudo" (`bypassPermissions`; Codex `never` + `danger-full-access`) | [agente-blindado](https://inematds.github.io/agente-blindado/guia/) |
| Travas fora do prompt | regras `deny` e ganchos `PreToolUse` | [agente-blindado](https://inematds.github.io/agente-blindado/guia/) |
| VerificaÃ§Ã£o | testes no projeto, ganchos `Stop`/`PostToolUse` | [agente-que-aprende](https://inematds.github.io/agente-que-aprende/guia/) |
| Contexto e memÃ³ria | `AGENTS.md`, `CLAUDE.md` | [memoria-projetos](https://inematds.github.io/memoria-projetos/guia/) |
| Segredos fora do alcance | `.env` e chaves dentro do projeto | `caixa.sh` |

## Mapa: os outros kits INEMA sobre harness

| querâ€¦ | kit |
|---|---|
| entender o que Ã© harness (vÃ­deo) | [ai-harness](https://inematds.github.io/ai-harness/) |
| curso rÃ¡pido: terminal e harness | [agentes-harness](https://inematds.github.io/agentes-harness/) |
| curso completo de engenharia agÃªntica | [hardnessai](https://inematds.github.io/hardnessai/) |
| rodar o DeepSeek Harness local com modelo aberto | [rea-sem-travas](https://inematds.github.io/rea-sem-travas/guia/) |
| DeepSeek Harness + Codex + Claude Code no mesmo ambiente | [dsh-orchestrator](https://inematds.github.io/dsh-orchestrator/guia/) |
| modelo sem recusa no DeepSeek Harness, para seguranÃ§a defensiva | [ia-sem-censura-defensiva](https://inematds.github.io/ia-sem-censura-defensiva/guia/) |
| travas contra injeÃ§Ã£o de prompt | [agente-blindado](https://inematds.github.io/agente-blindado/guia/) |
| gastar menos esforÃ§o do modelo | [esforco-certo](https://inematds.github.io/esforco-certo/guia/) |

## Os nÃºmeros da DeepSeek (fonte primÃ¡ria)

- **DeepSeek Harness (`dsh`)**: cÃ³digo aberto (MIT), arquitetura "tudo Ã© plugin", em prÃ©via para desenvolvedores;
  roda com `npx @deepseek-ai/dsh@latest web` â€” [github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness).
- **DSec**, a plataforma de caixas da DeepSeek: cerca de 3 milhÃµes de sandboxes por dia por unidade de ~160
  mÃ¡quinas, mais de 380 mil ao mesmo tempo e mais de 5 mil criadas por segundo, segundo a prÃ³pria DeepSeek â€”
  [arXiv 2609.22978](https://arxiv.org/abs/2609.22978) (19/09/2026).

## Limites

- A caixa isola arquivos, rede e recursos com Docker; nÃ£o Ã© uma mÃ¡quina virtual. Para cÃ³digo que vocÃª nÃ£o confia
  de jeito nenhum, use uma VM.
- Com `--rede`, o agente pode mandar para fora o que estiver na cÃ³pia (os segredos jÃ¡ ficaram de fora).
- O auditor lÃª as configuraÃ§Ãµes mais comuns; ele aponta caminhos, nÃ£o garante seguranÃ§a.

Projetos e cursos gratuitos: https://inema.club

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>