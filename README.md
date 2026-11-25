# caixa-do-agente

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


[![Caixa do agente](guia/assets/banner.jpg)](https://linnoff88-dev.github.io/

**ê°Å¸â¡Â§ê°Å¸â¡Â· [PortuguêÂªs](README.md) êÂ· ê°Å¸â¡Âºê°Å¸â¡Â¸ [English](README.en.md) êÂ· ê°Å¸â¡Âªê°Å¸â¡Â¸ [EspaêÂ±ol](README.es.md)**


## ê°Å¸Å½Â¬ Assista ao vêÂ­deo

**A China trouxe nova mensagem: o fim dos agentes**: https://www.youtube.com/watch?v=XX_yzA8xyt0 êÂ· versêÂ£o vertical: https://www.youtube.com/watch?v=9LB89_ImgPo

**Seu agente de IA lêÂª suas senhas: a caixa do agente em palavras simples**: https://www.youtube.com/watch?v=PiBmzECMBrk

## O que êÂ©

A caixa-do-agente êÂ© um kit gratuito do ARCKHê para quem jêÂ¡ usa agentes de IA no computador (Claude Code, Codex,
DeepSeek Harness) e quer que eles trabalhem com seguranêÂ§a. A ideia vem do que a DeepSeek mostrou: **modelo +
harness = agente**, e o que faz o agente render êÂ© o harness, com o trabalho rodando numa caixa que nasce, executa
e êÂ© destruêÂ­da. O kit traz o `caixa.sh`, que roda qualquer agente ou comando numa caixa Docker descartêÂ¡vel, sem
rede e sem os seus `.env`, e o `auditar.py`, que dêÂ¡ nota de 0 a 10 ao harness que vocêÂª jêÂ¡ usa. VocêÂª precisa de
Docker sem `sudo` e Python 3 (Linux; no macOS, `brew install coreutils`).

## ê°Å¸ââ Guia de uso

Guia completo (landing + passo a passo): **https://linnoff88-dev.github.io/

## Em 1 minuto

```bash
git clone https://github.com/linnoff88-dev/caixa-do-agente && cd caixa-do-agente

# 1. nota do seu harness (sêÂ³ lêÂª, nêÂ£o muda nada)
python3 auditar.py ~/meu-projeto

# 2. rodar algo numa caixa descartêÂ¡vel: cria ê¢â â roda ê¢â â destrêÂ³i
./caixa.sh ~/meu-projeto -- npm test

# 3. agente com a chave do modelo: sêÂ³ a variêÂ¡vel pedida entra na caixa
./caixa.sh ~/meu-projeto --rede --env ANTHROPIC_API_KEY -- npx -y @anthropic-ai/claude-code -p "rode os testes" --dangerously-skip-permissions

# 4. provar que a caixa funciona (18 checagens)
bash testes/teste.sh
```

## O processo, do inêÂ­cio ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/linnoff88-dev/caixa-do-agente` | vocêÂª |
| 2 | Provar a caixa | `bash testes/teste.sh` ê¢â â `TUDO OK (18/18)` | ê¢Å¡â¢ê¯Â¸Â script |
| 3 | Nota do harness | `python3 auditar.py ~/meu-projeto` | ê¢Å¡â¢ê¯Â¸Â script |
| 4 | Rodar na caixa | `./caixa.sh ~/meu-projeto -- <comando>` | ê¢Å¡â¢ê¯Â¸Â script |
| 5 | Revisar o patch | `less caixa-*.patch` | vocêÂª |
| 6 | Aplicar o que vocêÂª leu (se quiser) | `cd ~/meu-projeto && patch -p1 < caixa-*.patch` | vocêÂª |
| 7 | Fechar a camada que faltou | o kit que o auditor apontou | vocêÂª |

## O ciclo da caixa

Ficam fora da cêÂ³pia: `.env`, chaves e credenciais, `node_modules` e `.venv`. Agente com tela (login pela assinatura): `--interativo`.


| passo | o que acontece |
|---|---|
| **1. Criar** | cêÂ³pia do projeto numa pasta temporêÂ¡ria, **sem** `.env`, chaves `.pem`, `id_rsa`, `credentials*.json`ê¢â¬Â¦ |
| **2. Caixa** | o comando roda num container **sem rede** (`--rede` libera), com teto de memêÂ³ria, CPU, processos e tempo, sem privilêÂ©gios |
| **3. Destruir** | mostra quantos arquivos mudaram, salva um `.patch`, apaga o container e a cêÂ³pia |

O projeto original sêÂ³ muda se vocêÂª aplicar: `patch -p1 < caixa-ê¢â¬Â¦.patch` dentro do projeto leva exatamente o que vocêÂª leu. O `--aplicar` faz uma rodada NOVA e pergunta antes de copiar; leia o patch dessa rodada antes de responder `s` (com agente, cada rodada sai diferente).
O `--aplicar` copia arquivos novos e alterados; arquivo apagado dentro da caixa nêÂ£o êÂ© apagado no original.

## As 6 camadas que o auditor confere

| camada | o que olha | se faltar, veja |
|---|---|---|
| Caixa (sandbox) | sandbox do Claude Code, `sandbox_mode` do Codex, sandbox do dsh | `caixa.sh` êÂ· [rea-sem-travas](https://linnoff88-dev.github.io/ |
| AprovaêÂ§êÂ£o | nenhum harness no modo "pula tudo" (`bypassPermissions`; Codex `never` + `danger-full-access`) | [agente-blindado](https://linnoff88-dev.github.io/ |
| Travas fora do prompt | regras `deny` e ganchos `PreToolUse` | [agente-blindado](https://linnoff88-dev.github.io/ |
| VerificaêÂ§êÂ£o | testes no projeto, ganchos `Stop`/`PostToolUse` | [agente-que-aprende](https://linnoff88-dev.github.io/ |
| Contexto e memêÂ³ria | `AGENTS.md`, `CLAUDE.md` | [memoria-projetos](https://linnoff88-dev.github.io/ |
| Segredos fora do alcance | `.env` e chaves dentro do projeto | `caixa.sh` |

## Mapa: os outros kits ARCKHê sobre harness

| querê¢â¬Â¦ | kit |
|---|---|
| entender o que êÂ© harness (vêÂ­deo) | [ai-harness](https://linnoff88-dev.github.io/ |
| curso rêÂ¡pido: terminal e harness | [agentes-harness](https://linnoff88-dev.github.io/ |
| curso completo de engenharia agêÂªntica | [hardnessai](https://linnoff88-dev.github.io/ |
| rodar o DeepSeek Harness local com modelo aberto | [rea-sem-travas](https://linnoff88-dev.github.io/ |
| DeepSeek Harness + Codex + Claude Code no mesmo ambiente | [dsh-orchestrator](https://linnoff88-dev.github.io/ |
| modelo sem recusa no DeepSeek Harness, para seguranêÂ§a defensiva | [ia-sem-censura-defensiva](https://linnoff88-dev.github.io/ |
| travas contra injeêÂ§êÂ£o de prompt | [agente-blindado](https://linnoff88-dev.github.io/ |
| gastar menos esforêÂ§o do modelo | [esforco-certo](https://linnoff88-dev.github.io/ |

## Os nêÂºmeros da DeepSeek (fonte primêÂ¡ria)

- **DeepSeek Harness (`dsh`)**: cêÂ³digo aberto (MIT), arquitetura "tudo êÂ© plugin", em prêÂ©via para desenvolvedores;
  roda com `npx @deepseek-ai/dsh@latest web` ê¢â¬â [github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness).
- **DSec**, a plataforma de caixas da DeepSeek: cerca de 3 milhêÂµes de sandboxes por dia por unidade de ~160
  mêÂ¡quinas, mais de 380 mil ao mesmo tempo e mais de 5 mil criadas por segundo, segundo a prêÂ³pria DeepSeek ê¢â¬â
  [arXiv 2609.22978](https://arxiv.org/abs/2609.22978) (19/09/2026).

## Limites

- A caixa isola arquivos, rede e recursos com Docker; nêÂ£o êÂ© uma mêÂ¡quina virtual. Para cêÂ³digo que vocêÂª nêÂ£o confia
  de jeito nenhum, use uma VM.
- Com `--rede`, o agente pode mandar para fora o que estiver na cêÂ³pia (os segredos jêÂ¡ ficaram de fora).
- O auditor lêÂª as configuraêÂ§êÂµes mais comuns; ele aponta caminhos, nêÂ£o garante seguranêÂ§a.

Projetos e cursos gratuitos: https://ARCKHê AI

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>