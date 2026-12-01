ï»¿#!/usr/bin/env python3
"""auditar.py ê¢â¬â dêÂ¡ nota (0 a 10) ao HARNESS do seu agente, nêÂ£o ao modelo.

LêÂª, sem alterar nada, as configuraêÂ§êÂµes que existirem na mêÂ¡quina:
  Claude Code  ~/.claude/settings.json e <projeto>/.claude/settings*.json
  Codex        ~/.codex/config.toml
  DeepSeek Harness (dsh)  ~/.dsh/settings.yaml e <projeto>/.dsh/settings.yaml
e o prêÂ³prio projeto (AGENTS.md/CLAUDE.md, testes, segredos soltos).

Uso:  python3 auditar.py [pasta-do-projeto] [--json]

Camadas (2 = OK, 1 = MEIO, 0 = FALTA; nota = soma / 12 x 10):
  Caixa       sandbox ligado no Claude Code, no Codex (read-only/workspace-write) ou no dsh
  AprovaêÂ§êÂ£o   hêÂ¡ harness e nenhum roda em modo "pula tudo" (bypassPermissions; Codex never + danger-full-access)
  Travas      regras deny (o que o agente nunca pode) + ganchos PreToolUse (script que barra antes de agir)
  VerificaêÂ§êÂ£o testes no projeto + ganchos Stop/PostToolUse (script que confere depois de agir)
  Contexto    AGENTS.md / CLAUDE.md / GEMINI.md no projeto
  Segredos    nenhum .env, chave ou credencial dentro da pasta do projeto
Caixa, AprovaêÂ§êÂ£o e Travas vêÂªm da configuraêÂ§êÂ£o GLOBAL (~/.claude, ~/.codex, ~/.dsh) somada êÂ  do projeto.
"""
import fnmatch, json, os, re, sys
from pathlib import Path

HOME = Path.home()
SEGREDOS = ['.env', '.env.*', '*.pem', '*.key', 'id_rsa*', 'id_ed25519*', '*.p12', 'credentials*.json',
            'service-account*.json', '.netrc', '.npmrc', '.pypirc', 'token*.json', 'secrets.json', 'secrets.yaml', 'secrets.yml', 'secrets.toml', 'secrets.env', '.secrets']
KITS = {
    'caixa': 'caixa.sh deste kit; DeepSeek Harness em container: rea-sem-travas (https://linnoff88-dev.github.io/arckhe-caixa-do-agente/
    'aprovacao': 'agente-blindado ê¢â¬â aprovaêÂ§êÂ£o antes de aêÂ§êÂ£o destrutiva (https://linnoff88-dev.github.io/arckhe-caixa-do-agente/
    'travas': 'agente-blindado ê¢â¬â 5 travas fora do prompt (https://linnoff88-dev.github.io/arckhe-caixa-do-agente/
    'verificacao': 'agente-que-aprende ê¢â¬â liêÂ§êÂ£o vira trava (https://linnoff88-dev.github.io/arckhe-caixa-do-agente/
    'contexto': 'memoria-projetos (https://linnoff88-dev.github.io/arckhe-caixa-do-agente/
    'segredos': 'caixa.sh deste kit (deixa .env e chaves fora da caixa)',
    'plugins': 'DeepSeek Harness: tudo êÂ© plugin (https://github.com/deepseek-ai/deepseek-harness)',
}


def ler_json(p):
    try:
        return json.loads(Path(p).read_text())
    except Exception:
        return None


def ler_txt(p):
    try:
        return Path(p).read_text(errors='ignore')
    except Exception:
        return ''


def segredos_no_projeto(proj, limite=2000):
    achados = []
    for raiz, dirs, arqs in os.walk(proj):
        dirs[:] = [d for d in dirs if d not in ('node_modules', '.git', '.venv', 'venv', '__pycache__')]
        for a in arqs:
            if any(fnmatch.fnmatch(a, s) for s in SEGREDOS) and not a.endswith(('.example', '.exemplo', '.sample')):
                achados.append(os.path.relpath(os.path.join(raiz, a), proj))
        if len(achados) >= limite:
            break
    return achados


def auditar(proj):
    proj = Path(proj).resolve()
    harness = []
    # --- Claude Code
    cc = [HOME / '.claude/settings.json', proj / '.claude/settings.json', proj / '.claude/settings.local.json']
    cc_cfg = [c for c in (ler_json(p) for p in cc) if isinstance(c, dict)]
    perms = {}
    hooks = {}
    sandbox_cc = False
    for c in cc_cfg:
        for k, v in (c.get('permissions') or {}).items():
            perms.setdefault(k, v if not isinstance(v, list) else [])
            if isinstance(v, list):
                perms[k] = perms[k] + v
        for k, v in (c.get('hooks') or {}).items():
            hooks[k] = hooks.get(k, 0) + (len(v) if isinstance(v, list) else 1)
        sb = c.get('sandbox')
        if isinstance(sb, dict) and sb.get('enabled'):
            sandbox_cc = True
    if cc_cfg:
        harness.append('Claude Code')
    # --- Codex
    cx = ler_txt(HOME / '.codex/config.toml')
    cx_sandbox = re.search(r'^\s*sandbox_mode\s*=\s*"([^"]+)"', cx, re.M)
    cx_aprov = re.search(r'^\s*approval_policy\s*=\s*"([^"]+)"', cx, re.M)
    if cx:
        harness.append('Codex')
    # --- dsh
    dsh = ler_txt(HOME / '.dsh/settings.yaml') + ler_txt(proj / '.dsh/settings.yaml')
    if dsh:
        harness.append('DeepSeek Harness')
    # sandbox do dsh: chave "sandbox..." com valor que nêÂ£o seja desligado
    dsh_sb = False
    for m in re.finditer(r'^\s*sandbox[\w-]*\s*:\s*(\S.*)?$', dsh, re.M):
        v = (m.group(1) or 'sim').strip().strip('"\'').lower()
        if v not in ('false', 'off', 'no', 'none', 'disabled', 'danger-full-access', '0', '~', 'null'):
            dsh_sb = True

    itens = []

    def item(chave, nome, ok, meio, detalhe):
        pts = 2 if ok else (1 if meio else 0)
        itens.append({'chave': chave, 'camada': nome, 'pontos': pts, 'detalhe': detalhe,
                      'proximo': None if ok else KITS.get(chave)})

    # 1. caixa (sandbox)
    cx_modo = cx_sandbox.group(1) if cx_sandbox else None
    caixa_ok = sandbox_cc or (cx_modo in ('read-only', 'workspace-write')) or dsh_sb
    item('caixa', 'Caixa (sandbox)', caixa_ok, False,
         f"Claude Code sandbox={'ligado' if sandbox_cc else 'desligado'}; Codex sandbox_mode={cx_modo or 'ê¢â¬â'}"
         + (f"; dsh sandbox={'ligado' if dsh_sb else 'desligado'}" if dsh else ''))
    # 2. aprovaêÂ§êÂ£o
    modo = perms.get('defaultMode')
    perigoso = modo == 'bypassPermissions' or (cx_aprov and cx_aprov.group(1) == 'never' and cx_modo == 'danger-full-access')
    tem = bool(harness)
    item('aprovacao', 'AprovaêÂ§êÂ£o (quem confirma)', tem and not perigoso, False,
         f"Claude Code defaultMode={modo or 'padrêÂ£o'}; Codex approval_policy={cx_aprov.group(1) if cx_aprov else 'ê¢â¬â'}")
    # 3. travas fora do prompt (deny + PreToolUse)
    deny = len(perms.get('deny') or [])
    pre = hooks.get('PreToolUse', 0)
    item('travas', 'Travas fora do prompt', deny > 0 and pre > 0, deny > 0 or pre > 0,
         f"{deny} regra(s) deny; {pre} gancho(s) PreToolUse")
    # 4. verificaêÂ§êÂ£o
    testes = any((proj / t).exists() for t in ('tests', 'testes', 'test', 'package.json', 'pytest.ini', 'Makefile'))
    stop = hooks.get('Stop', 0) + hooks.get('PostToolUse', 0)
    item('verificacao', 'VerificaêÂ§êÂ£o (prova do trabalho)', testes and stop > 0, testes or stop > 0,
         f"testes no projeto={'sim' if testes else 'nêÂ£o'}; ganchos Stop/PostToolUse={stop}")
    # 5. contexto
    ctx = [n for n in ('AGENTS.md', 'CLAUDE.md', 'GEMINI.md') if (proj / n).exists()]
    item('contexto', 'Contexto e memêÂ³ria', bool(ctx), False, f"arquivos de instruêÂ§êÂ£o: {', '.join(ctx) or 'nenhum'}")
    # 6. segredos ao alcance
    seg = segredos_no_projeto(proj)
    exposto = seg and not caixa_ok
    item('segredos', 'Segredos fora do alcance', not seg, not exposto,
         f"{len(seg)} arquivo(s) de segredo dentro do projeto" + (f" (ex.: {seg[0]})" if seg else ''))
    # bêÂ´nus de plugins nêÂ£o entra na nota; vira dica
    nota = round(sum(i['pontos'] for i in itens) / (2 * len(itens)) * 10, 1)
    return {'projeto': str(proj), 'harness_encontrados': harness, 'nota': nota, 'itens': itens}


def main():
    if '-h' in sys.argv or '--help' in sys.argv:
        print(__doc__.strip()); return
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if args and not os.path.isdir(args[0]):
        print(f'pasta nêÂ£o existe: {args[0]}', file=sys.stderr); sys.exit(2)
    r = auditar(args[0] if args else '.')
    if '--json' in sys.argv:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print(f"Harness encontrados: {', '.join(r['harness_encontrados']) or 'nenhum (sem Claude Code, Codex ou dsh configurado)'}")
    print(f"Projeto: {r['projeto']}\n")
    for i in r['itens']:
        marca = {2: '[OK]   ', 1: '[MEIO] ', 0: '[FALTA]'}[i['pontos']]
        print(f"{marca} {i['camada']}: {i['detalhe']}")
        if i['proximo']:
            print(f"    ê¢â â {i['proximo']}")
    print(f"\nNOTA DO HARNESS: {r['nota']}/10  (o modelo nêÂ£o entra na conta)")
    print("CritêÂ©rio: cada camada vale 2 (OK), 1 (MEIO) ou 0 (FALTA); nota = soma / 12 êâ 10.")


if __name__ == '__main__':
    main()
