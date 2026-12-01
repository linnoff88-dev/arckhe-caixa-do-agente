# caixa-do-agente

[![Caja del agente](guia/assets/capa/capa.png)](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/

**ê°Å¸â¡Â§ê°Å¸â¡Â· [PortuguêÂªs](README.md) êÂ· ê°Å¸â¡Âºê°Å¸â¡Â¸ [English](README.en.md) êÂ· ê°Å¸â¡Âªê°Å¸â¡Â¸ [EspaêÂ±ol](README.es.md)**


## ê°Å¸Å½Â¬ Mira el video

**China trajo un nuevo mensaje: el fin de los agentes** (en portuguêÂ©s): https://www.youtube.com/watch?v=XX_yzA8xyt0 êÂ· versiêÂ³n vertical: https://www.youtube.com/watch?v=9LB89_ImgPo

**Tu agente de IA lee tus contraseêÂ±as: la caja del agente en palabras simples** (en portuguêÂ©s): https://www.youtube.com/watch?v=PiBmzECMBrk

## QuêÂ© es

La caixa-do-agente (caja del agente) es un kit gratuito de ARCKHê para quien ya usa agentes de IA en la computadora
(Claude Code, Codex, DeepSeek Harness) y quiere que trabajen con seguridad. La idea viene de lo que mostrêÂ³ DeepSeek:
**modelo + harness = agente**, y lo que hace rendir al agente es el harness, con el trabajo ejecutêÂ¡ndose en una caja
que nace, ejecuta y se destruye. El kit trae `caixa.sh`, que ejecuta cualquier agente o comando en una caja Docker
desechable, sin red y sin tus `.env`, y `auditar.py`, que le pone nota de 0 a 10 al harness que ya usas. Necesitas
Docker sin `sudo` y Python 3 (Linux; en macOS, `brew install coreutils`).

## ê°Å¸ââ GuêÂ­a de uso

GuêÂ­a completa (landing + paso a paso): **https://linnoff88-dev.github.io/arckhe-caixa-do-agente/

## En 1 minuto

```bash
git clone https://github.com/linnoff88-dev/arckhe-caixa-do-agente && cd caixa-do-agente

# 1. nota de tu harness (solo lee, no cambia nada)
python3 auditar.py ~/meu-projeto

# 2. ejecutar algo en una caja desechable: crea ê¢â â ejecuta ê¢â â destruye
./caixa.sh ~/meu-projeto -- npm test

# 3. agente con la clave del modelo: solo la variable pedida entra en la caja
./caixa.sh ~/meu-projeto --rede --env ANTHROPIC_API_KEY -- npx -y @anthropic-ai/claude-code -p "rode os testes" --dangerously-skip-permissions

# 4. comprobar que la caja funciona (18 verificaciones)
bash testes/teste.sh
```

Los flags y la salida de los scripts estêÂ¡n en portuguêÂ©s: `--aplicar` = aplicar, `--rede` = red, `--montar` = montar, `--interativo` = interactivo, `--memoria` = memoria, `--tempo` = tiempo, `--imagem` = imagen.

## El proceso, de principio a fin

| # | Paso | Comando | QuiêÂ©n |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/linnoff88-dev/arckhe-caixa-do-agente` | têÂº |
| 2 | Probar la caja | `bash testes/teste.sh` ê¢â â `TUDO OK (18/18)` | ê¢Å¡â¢ê¯Â¸Â script |
| 3 | Nota del harness | `python3 auditar.py ~/meu-projeto` | ê¢Å¡â¢ê¯Â¸Â script |
| 4 | Ejecutar en la caja | `./caixa.sh ~/meu-projeto -- <cmd>` | ê¢Å¡â¢ê¯Â¸Â script |
| 5 | Revisar el patch | `less caixa-*.patch` | têÂº |
| 6 | Aplicar lo que leêÂ­ste (opcional) | `cd ~/meu-projeto && patch -p1 < caixa-*.patch` | têÂº |
| 7 | Cerrar la capa que falta | el kit que seêÂ±alêÂ³ el auditor | têÂº |

## El ciclo de la caja

Quedan fuera de la copia: `.env`, claves y credenciales, `node_modules` y `.venv`. Agente con pantalla (login con la suscripciêÂ³n): `--interativo`.

| paso | quêÂ© sucede |
|---|---|
| **1. Crear** | copia del proyecto en una carpeta temporal, **sin** `.env`, claves `.pem`, `id_rsa`, `credentials*.json`ê¢â¬Â¦ |
| **2. Caja** | el comando se ejecuta en un contenedor **sin red** (`--rede` la habilita), con tope de memoria, CPU, procesos y tiempo, sin privilegios |
| **3. Destruir** | muestra cuêÂ¡ntos archivos cambiaron, guarda un `.patch`, borra el contenedor y la copia |

El proyecto original solo cambia si aplicas: `patch -p1 < caixa-ê¢â¬Â¦.patch` dentro del proyecto lleva exactamente lo que leêÂ­ste. `--aplicar` hace una ejecuciêÂ³n NUEVA y pregunta antes de copiar; lee el patch de esa ejecuciêÂ³n antes de responder `s` (con un agente, cada ejecuciêÂ³n sale distinta).
`--aplicar` copia archivos nuevos y modificados; un archivo borrado dentro de la caja no se borra en el original.

## Las 6 capas que revisa el auditor

| capa | quêÂ© mira | si falta, ve |
|---|---|---|
| Caja (sandbox) | sandbox de Claude Code, `sandbox_mode` de Codex, sandbox de dsh | `caixa.sh` êÂ· [rea-sem-travas](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| AprobaciêÂ³n | ningêÂºn harness en modo "saltar todo" (`bypassPermissions`; Codex `never` + `danger-full-access`) | [agente-blindado](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| Bloqueos fuera del prompt | reglas `deny` y hooks `PreToolUse` | [agente-blindado](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| VerificaciêÂ³n | pruebas en el proyecto, hooks `Stop`/`PostToolUse` | [agente-que-aprende](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| Contexto y memoria | `AGENTS.md`, `CLAUDE.md` | [memoria-projetos](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| Secretos fuera de alcance | `.env` y claves dentro del proyecto | `caixa.sh` |

## Mapa: los otros kits ARCKHê sobre harness

| quieresê¢â¬Â¦ | kit |
|---|---|
| entender quêÂ© es un harness (video) | [ai-harness](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| curso rêÂ¡pido: terminal y harness | [agentes-harness](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| curso completo de ingenierêÂ­a agêÂ©ntica | [hardnessai](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| ejecutar DeepSeek Harness local con modelo abierto | [rea-sem-travas](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| DeepSeek Harness + Codex + Claude Code en el mismo entorno | [dsh-orchestrator](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| modelo sin rechazos en DeepSeek Harness, para seguridad defensiva | [ia-sem-censura-defensiva](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| bloqueos contra inyecciêÂ³n de prompt | [agente-blindado](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |
| gastar menos esfuerzo del modelo | [esforco-certo](https://linnoff88-dev.github.io/arckhe-caixa-do-agente/ |

## Los nêÂºmeros de DeepSeek (fuente primaria)

- **DeepSeek Harness (`dsh`)**: cêÂ³digo abierto (MIT), arquitectura "todo es plugin", en vista previa para desarrolladores;
  se ejecuta con `npx @deepseek-ai/dsh@latest web` ê¢â¬â [github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness).
- **DSec**, la plataforma de cajas de DeepSeek: cerca de 3 millones de sandboxes por dêÂ­a por unidad de ~160
  mêÂ¡quinas, mêÂ¡s de 380 mil al mismo tiempo y mêÂ¡s de 5 mil creadas por segundo, segêÂºn la propia DeepSeek ê¢â¬â
  [arXiv 2609.22978](https://arxiv.org/abs/2609.22978) (19/09/2026).

## LêÂ­mites

- La caja aêÂ­sla archivos, red y recursos con Docker; no es una mêÂ¡quina virtual. Para cêÂ³digo en el que no confêÂ­as
  en absoluto, usa una VM.
- Con `--rede`, el agente puede enviar hacia afuera lo que estêÂ© en la copia (los secretos ya quedaron fuera).
- El auditor lee las configuraciones mêÂ¡s comunes; seêÂ±ala caminos, no garantiza seguridad.

Proyectos y cursos gratuitos: https://ARCKHê AI
