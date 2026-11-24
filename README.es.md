# caixa-do-agente

[![Caja del agente](guia/assets/banner-es.jpg)](https://linnoff88-dev.github.io/

**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**


## ðŸŽ¬ Mira el video

**China trajo un nuevo mensaje: el fin de los agentes** (en portuguÃ©s): https://www.youtube.com/watch?v=XX_yzA8xyt0 Â· versiÃ³n vertical: https://www.youtube.com/watch?v=9LB89_ImgPo

**Tu agente de IA lee tus contraseÃ±as: la caja del agente en palabras simples** (en portuguÃ©s): https://www.youtube.com/watch?v=PiBmzECMBrk

## QuÃ© es

La caixa-do-agente (caja del agente) es un kit gratuito de ARCKHÉ para quien ya usa agentes de IA en la computadora
(Claude Code, Codex, DeepSeek Harness) y quiere que trabajen con seguridad. La idea viene de lo que mostrÃ³ DeepSeek:
**modelo + harness = agente**, y lo que hace rendir al agente es el harness, con el trabajo ejecutÃ¡ndose en una caja
que nace, ejecuta y se destruye. El kit trae `caixa.sh`, que ejecuta cualquier agente o comando en una caja Docker
desechable, sin red y sin tus `.env`, y `auditar.py`, que le pone nota de 0 a 10 al harness que ya usas. Necesitas
Docker sin `sudo` y Python 3 (Linux; en macOS, `brew install coreutils`).

## ðŸ“– GuÃ­a de uso

GuÃ­a completa (landing + paso a paso): **https://linnoff88-dev.github.io/

## En 1 minuto

```bash
git clone https://github.com/linnoff88-dev/caixa-do-agente && cd caixa-do-agente

# 1. nota de tu harness (solo lee, no cambia nada)
python3 auditar.py ~/meu-projeto

# 2. ejecutar algo en una caja desechable: crea â†’ ejecuta â†’ destruye
./caixa.sh ~/meu-projeto -- npm test

# 3. agente con la clave del modelo: solo la variable pedida entra en la caja
./caixa.sh ~/meu-projeto --rede --env ANTHROPIC_API_KEY -- npx -y @anthropic-ai/claude-code -p "rode os testes" --dangerously-skip-permissions

# 4. comprobar que la caja funciona (18 verificaciones)
bash testes/teste.sh
```

Los flags y la salida de los scripts estÃ¡n en portuguÃ©s: `--aplicar` = aplicar, `--rede` = red, `--montar` = montar, `--interativo` = interactivo, `--memoria` = memoria, `--tempo` = tiempo, `--imagem` = imagen.

## El proceso, de principio a fin

| # | Paso | Comando | QuiÃ©n |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/linnoff88-dev/caixa-do-agente` | tÃº |
| 2 | Probar la caja | `bash testes/teste.sh` â†’ `TUDO OK (18/18)` | âš™ï¸ script |
| 3 | Nota del harness | `python3 auditar.py ~/meu-projeto` | âš™ï¸ script |
| 4 | Ejecutar en la caja | `./caixa.sh ~/meu-projeto -- <cmd>` | âš™ï¸ script |
| 5 | Revisar el patch | `less caixa-*.patch` | tÃº |
| 6 | Aplicar lo que leÃ­ste (opcional) | `cd ~/meu-projeto && patch -p1 < caixa-*.patch` | tÃº |
| 7 | Cerrar la capa que falta | el kit que seÃ±alÃ³ el auditor | tÃº |

## El ciclo de la caja

Quedan fuera de la copia: `.env`, claves y credenciales, `node_modules` y `.venv`. Agente con pantalla (login con la suscripciÃ³n): `--interativo`.

| paso | quÃ© sucede |
|---|---|
| **1. Crear** | copia del proyecto en una carpeta temporal, **sin** `.env`, claves `.pem`, `id_rsa`, `credentials*.json`â€¦ |
| **2. Caja** | el comando se ejecuta en un contenedor **sin red** (`--rede` la habilita), con tope de memoria, CPU, procesos y tiempo, sin privilegios |
| **3. Destruir** | muestra cuÃ¡ntos archivos cambiaron, guarda un `.patch`, borra el contenedor y la copia |

El proyecto original solo cambia si aplicas: `patch -p1 < caixa-â€¦.patch` dentro del proyecto lleva exactamente lo que leÃ­ste. `--aplicar` hace una ejecuciÃ³n NUEVA y pregunta antes de copiar; lee el patch de esa ejecuciÃ³n antes de responder `s` (con un agente, cada ejecuciÃ³n sale distinta).
`--aplicar` copia archivos nuevos y modificados; un archivo borrado dentro de la caja no se borra en el original.

## Las 6 capas que revisa el auditor

| capa | quÃ© mira | si falta, ve |
|---|---|---|
| Caja (sandbox) | sandbox de Claude Code, `sandbox_mode` de Codex, sandbox de dsh | `caixa.sh` Â· [rea-sem-travas](https://linnoff88-dev.github.io/ |
| AprobaciÃ³n | ningÃºn harness en modo "saltar todo" (`bypassPermissions`; Codex `never` + `danger-full-access`) | [agente-blindado](https://linnoff88-dev.github.io/ |
| Bloqueos fuera del prompt | reglas `deny` y hooks `PreToolUse` | [agente-blindado](https://linnoff88-dev.github.io/ |
| VerificaciÃ³n | pruebas en el proyecto, hooks `Stop`/`PostToolUse` | [agente-que-aprende](https://linnoff88-dev.github.io/ |
| Contexto y memoria | `AGENTS.md`, `CLAUDE.md` | [memoria-projetos](https://linnoff88-dev.github.io/ |
| Secretos fuera de alcance | `.env` y claves dentro del proyecto | `caixa.sh` |

## Mapa: los otros kits ARCKHÉ sobre harness

| quieresâ€¦ | kit |
|---|---|
| entender quÃ© es un harness (video) | [ai-harness](https://linnoff88-dev.github.io/ |
| curso rÃ¡pido: terminal y harness | [agentes-harness](https://linnoff88-dev.github.io/ |
| curso completo de ingenierÃ­a agÃ©ntica | [hardnessai](https://linnoff88-dev.github.io/ |
| ejecutar DeepSeek Harness local con modelo abierto | [rea-sem-travas](https://linnoff88-dev.github.io/ |
| DeepSeek Harness + Codex + Claude Code en el mismo entorno | [dsh-orchestrator](https://linnoff88-dev.github.io/ |
| modelo sin rechazos en DeepSeek Harness, para seguridad defensiva | [ia-sem-censura-defensiva](https://linnoff88-dev.github.io/ |
| bloqueos contra inyecciÃ³n de prompt | [agente-blindado](https://linnoff88-dev.github.io/ |
| gastar menos esfuerzo del modelo | [esforco-certo](https://linnoff88-dev.github.io/ |

## Los nÃºmeros de DeepSeek (fuente primaria)

- **DeepSeek Harness (`dsh`)**: cÃ³digo abierto (MIT), arquitectura "todo es plugin", en vista previa para desarrolladores;
  se ejecuta con `npx @deepseek-ai/dsh@latest web` â€” [github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness).
- **DSec**, la plataforma de cajas de DeepSeek: cerca de 3 millones de sandboxes por dÃ­a por unidad de ~160
  mÃ¡quinas, mÃ¡s de 380 mil al mismo tiempo y mÃ¡s de 5 mil creadas por segundo, segÃºn la propia DeepSeek â€”
  [arXiv 2609.22978](https://arxiv.org/abs/2609.22978) (19/09/2026).

## LÃ­mites

- La caja aÃ­sla archivos, red y recursos con Docker; no es una mÃ¡quina virtual. Para cÃ³digo en el que no confÃ­as
  en absoluto, usa una VM.
- Con `--rede`, el agente puede enviar hacia afuera lo que estÃ© en la copia (los secretos ya quedaron fuera).
- El auditor lee las configuraciones mÃ¡s comunes; seÃ±ala caminos, no garantiza seguridad.

Proyectos y cursos gratuitos: https://ARCKHÉ AI
