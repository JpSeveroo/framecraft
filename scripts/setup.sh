#!/usr/bin/env bash
# setup.sh — Instalador Reprodutível macOS/Linux
# FrameCraft — Estúdio de Produção e Edição de Vídeos no Google Antigravity
#
# Uso:
#   ./scripts/setup.sh                 # Instalação completa (interativa no merge do MCP)
#   ./scripts/setup.sh --configure-mcp # Faz merge automático do MCP earshot sem perguntar
#   ./scripts/setup.sh --skip-sfx      # Pula o download inicial do pacote starter de SFX CC0

set -euo pipefail

CONFIGURE_MCP=false
SKIP_SFX=false
for arg in "$@"; do
  case "$arg" in
    --configure-mcp) CONFIGURE_MCP=true ;;
    --skip-sfx)      SKIP_SFX=true ;;
    --with-extra-skills) ;; # compatibilidade retroativa (todas as skills já são instaladas por padrão)
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$REPO_ROOT"

echo "================================================================="
echo "  FrameCraft — Setup Completo (Estúdio de Vídeo - macOS/Linux)   "
echo "================================================================="
echo "Diretório do repositório: $REPO_ROOT"
echo ""

# ------------------------------------------------------------------------------
# 1. Pré-requisitos
# ------------------------------------------------------------------------------
check_cmd() {
  if command -v "$1" >/dev/null 2>&1; then
    echo "  [OK] $1 encontrado ($(command -v "$1"))"
    return 0
  else
    echo "  [X]  $1 NÃO encontrado."
    return 1
  fi
}

echo "[1/6] Verificando pré-requisitos..."
MISSING=0
check_cmd git     || MISSING=1
check_cmd node    || MISSING=1
check_cmd npx     || MISSING=1
check_cmd ffmpeg  || MISSING=1
check_cmd ffprobe || MISSING=1
check_cmd uv      || MISSING=1

if [[ "$MISSING" -ne 0 ]]; then
  echo ""
  echo "Instale os pré-requisitos faltantes (git, node/npx, ffmpeg/ffprobe, uv) e rode ./scripts/setup.sh novamente."
  exit 1
fi

# ------------------------------------------------------------------------------
# 2. Ambiente virtual .venv via uv + pacotes Python (Earshot direto do GitHub!)
# ------------------------------------------------------------------------------
echo ""
echo "[2/6] Configurando .venv com uv (Python 3.12 + pacotes da stack)..."
VENV_PYTHON="$REPO_ROOT/.venv/bin/python"
if [[ ! -x "$VENV_PYTHON" ]]; then
  uv venv --python 3.12 .venv
else
  echo "  [OK] .venv já existe — atualizando pacotes..."
fi

# ATENÇÃO: NUNCA instale 'earshot' do PyPI (é outro pacote). Sempre direto do GitHub:
uv pip install --python "$VENV_PYTHON" \
  faster-whisper \
  numpy \
  onnxruntime \
  google-genai \
  edge-tts \
  yt-dlp \
  librosa \
  manim \
  "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"

echo "  Verificando HyperFrames CLI..."
npx --yes hyperframes --version

# ------------------------------------------------------------------------------
# 3. Arquivo .env local a partir de .env.example
# ------------------------------------------------------------------------------
echo ""
echo "[3/6] Verificando arquivo .env..."
if [[ ! -f "$REPO_ROOT/.env" ]]; then
  if [[ -f "$REPO_ROOT/.env.example" ]]; then
    cp "$REPO_ROOT/.env.example" "$REPO_ROOT/.env"
    echo "  [OK] .env criado a partir de .env.example (preencha GEMINI_API_KEY quando for usar Gemini TTS)."
  else
    printf 'GEMINI_API_KEY=\n' > "$REPO_ROOT/.env"
    echo "  [OK] .env básico criado."
  fi
else
  echo "  [OK] .env local já existe (preservado)."
fi

# ------------------------------------------------------------------------------
# 4. Skills externas em .agents/skills/
# ------------------------------------------------------------------------------
echo ""
echo "[4/6] Instalando Agent Skills em .agents/skills/..."
SKILLS_DIR="$REPO_ROOT/.agents/skills"
mkdir -p "$SKILLS_DIR"

FALLBACK_REPOS=(
  "mankidev/antialgorithm"
  "Tejashmakwana/motionmaxxing"
  "NiazMorshed2007/reanimate"
  "alchaincyf/huashu-art-motion"
  "LottieFiles/motion-design-skill"
  "bradautomates/claude-video"
  "AustinZ21/cinematic-skills"
  "JuneYaooo/rea-video"
  "CloudAI-X/threejs-skills"
  "matt-j-penny/storyboard"
  "matt-j-penny/rough-cut"
)

if [[ -f "$REPO_ROOT/skills-lock.json" ]]; then
  echo "  -> Restaurando skills de skills-lock.json via npx skills install..."
  if ! npx --yes skills install -y; then
    echo "  [AVISO] 'npx skills install' retornou aviso; tentando fallback via 'npx skills add'..."
    for repo in "${FALLBACK_REPOS[@]}"; do
      npx --yes skills add "$repo" -y || true
    done
  fi
  for pair in \
    "antialgorithm:mankidev/antialgorithm" \
    "motionmaxxing:Tejashmakwana/motionmaxxing" \
    "reanimate:NiazMorshed2007/reanimate" \
    "huashu-art-motion:alchaincyf/huashu-art-motion"
  do
    folder="${pair%%:*}"
    repo="${pair#*:}"
    if [[ ! -d "$SKILLS_DIR/$folder" ]]; then
      echo "  -> Instalando skill complementar ($repo)..."
      npx --yes skills add "$repo" -y || true
    fi
  done
  if [[ ! -d "$SKILLS_DIR/shot-director" || ! -d "$SKILLS_DIR/still-to-film" ]]; then
    echo "  -> Instalando skills cinematográficas complementares (AustinZ21/cinematic-skills)..."
    npx --yes skills add AustinZ21/cinematic-skills -y || true
  fi
else
  echo "  -> Instalando skills base via npx skills add..."
  for repo in "${FALLBACK_REPOS[@]}"; do
    npx --yes skills add "$repo" -y || true
  done
fi

# 4a2. Skill motion-design (LottieFiles/motion-design-skill) via git clone se ainda não presente
MOTION_DESIGN_DEST="$SKILLS_DIR/motion-design"
if [[ ! -f "$MOTION_DESIGN_DEST/SKILL.md" ]]; then
  echo "  -> Instalando skill motion-design (LottieFiles/motion-design-skill)..."
  TMP_LOTTIE="$(mktemp -d)"
  if git clone --depth 1 https://github.com/LottieFiles/motion-design-skill.git "$TMP_LOTTIE" \
     && [[ -d "$TMP_LOTTIE/skills/motion-design" ]]; then
    rm -rf "$MOTION_DESIGN_DEST"
    cp -R "$TMP_LOTTIE/skills/motion-design" "$MOTION_DESIGN_DEST"
    echo "     [OK] motion-design instalada em .agents/skills/motion-design/"
  fi
  rm -rf "$TMP_LOTTIE"
fi

# 4b. As 5 skills do PromptMotion (download direto de Markdown)
echo "  -> Baixando as 5 skills do PromptMotion..."
for slug in motion-designer kinetic-typography session-story launch-film interactive-explainer; do
  dest_dir="$SKILLS_DIR/$slug"
  dest_file="$dest_dir/SKILL.md"
  url="https://promptmotion.io/api/skills/raw/$slug"
  tmp_md="$(mktemp)"
  if curl -fsSL --max-time 25 -A "FrameCraft-Setup/1.0" "$url" -o "$tmp_md" \
     && head -n 1 "$tmp_md" | grep -q '^---'; then
    mkdir -p "$dest_dir"
    mv "$tmp_md" "$dest_file"
    echo "     [OK] promptmotion/$slug"
  else
    rm -f "$tmp_md"
    echo "     [AVISO] Falha ao baixar skill PromptMotion '$slug'"
  fi
done

# 4c. Skill real-sfx completa (Clipwing/skills)
echo "  -> Instalando skill completa real-sfx (Clipwing/skills)..."
TMP_CLIPWING="$(mktemp -d)"
REAL_SFX_DEST="$SKILLS_DIR/real-sfx"
if git clone --depth 1 https://github.com/Clipwing/skills.git "$TMP_CLIPWING" \
   && [[ -d "$TMP_CLIPWING/skills/real-sfx" ]]; then
  rm -rf "$REAL_SFX_DEST"
  cp -R "$TMP_CLIPWING/skills/real-sfx" "$REAL_SFX_DEST"
  echo "     [OK] real-sfx copiada integralmente para .agents/skills/real-sfx/"
fi
rm -rf "$TMP_CLIPWING"

# 4d. Skills earshot e real-sound (Leonxlnx/earshot)
echo "  -> Instalando skills earshot e real-sound (Leonxlnx/earshot)..."
TMP_EARSHOT="$(mktemp -d)"
if git clone --depth 1 --filter=blob:none --sparse https://github.com/Leonxlnx/earshot.git "$TMP_EARSHOT"; then
  git -C "$TMP_EARSHOT" sparse-checkout set skills
  for ename in earshot real-sound; do
    if [[ -d "$TMP_EARSHOT/skills/$ename" ]]; then
      rm -rf "$SKILLS_DIR/$ename"
      cp -R "$TMP_EARSHOT/skills/$ename" "$SKILLS_DIR/$ename"
      echo "     [OK] $ename instalada em .agents/skills/$ename/"
    fi
  done
fi
rm -rf "$TMP_EARSHOT"

# ------------------------------------------------------------------------------
# 5. Biblioteca local de SFX CC0 + conexão e indexação na real-sfx
# ------------------------------------------------------------------------------
echo ""
echo "[5/6] Configurando biblioteca CC0 local (sfx/) e indexando na real-sfx..."
SFX_DIR="$REPO_ROOT/sfx"
mkdir -p "$SFX_DIR"

if [[ "$SKIP_SFX" != "true" ]]; then
  "$VENV_PYTHON" "$REPO_ROOT/scripts/fetch_sfx.py" --pack starter || \
    echo "  [AVISO] fetch_sfx.py retornou aviso; continuando indexação do que foi baixado."
else
  echo "  [SKIP] Download de SFX pulado por --skip-sfx."
fi

REAL_SFX_SETUP="$REAL_SFX_DEST/scripts/setup.py"
REAL_SFX_BUILD="$REAL_SFX_DEST/scripts/build_index.py"
if [[ -f "$REAL_SFX_SETUP" && -f "$REAL_SFX_BUILD" ]]; then
  "$VENV_PYTHON" "$REAL_SFX_SETUP" add-library local_sfx "$SFX_DIR" --tier main
  "$VENV_PYTHON" "$REAL_SFX_BUILD"
  "$VENV_PYTHON" "$REAL_SFX_SETUP" check
else
  echo "  [AVISO] Scripts da real-sfx não encontrados em $REAL_SFX_DEST."
fi

# ------------------------------------------------------------------------------
# 6. Configuração do servidor MCP "earshot" no Google Antigravity
# ------------------------------------------------------------------------------
echo ""
echo "[6/6] Configuração do servidor MCP 'earshot' para o Google Antigravity"
EARSHOT_BIN="$REPO_ROOT/.venv/bin/earshot"
MCP_CONFIG_PATH="$HOME/.gemini/config/mcp_config.json"

cat <<EOF

Bloco JSON do servidor MCP 'earshot' (destino: $MCP_CONFIG_PATH):
{
  "mcpServers": {
    "earshot": {
      "command": "$EARSHOT_BIN",
      "args": ["mcp"],
      "timeoutSeconds": -1
    }
  }
}
EOF

DO_MERGE="$CONFIGURE_MCP"
if [[ "$DO_MERGE" != "true" ]]; then
  echo ""
  read -r -p "Deseja adicionar/atualizar 'earshot' automaticamente em $MCP_CONFIG_PATH sem apagar servidores existentes? [S/n] " ans || true
  if [[ -z "${ans:-}" || "$ans" =~ ^[sSyY] ]]; then
    DO_MERGE=true
  fi
fi

if [[ "$DO_MERGE" == "true" ]]; then
  mkdir -p "$(dirname "$MCP_CONFIG_PATH")"
  "$VENV_PYTHON" - "$MCP_CONFIG_PATH" "$EARSHOT_BIN" <<'PY'
import json, sys
from pathlib import Path

cfg_path = Path(sys.argv[1])
exe_path = sys.argv[2]

data = {}
if cfg_path.is_file() and cfg_path.stat().st_size > 0:
    data = json.loads(cfg_path.read_text(encoding="utf-8-sig"))
if not isinstance(data, dict):
    data = {}
servers = data.setdefault("mcpServers", {})
if not isinstance(servers, dict):
    servers = {}
    data["mcpServers"] = servers

servers["earshot"] = {
    "command": exe_path,
    "args": ["mcp"],
    "timeoutSeconds": -1,
}

cfg_path.write_text(json.dumps(data, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
print("  [OK] Servidores configurados:", ", ".join(sorted(servers.keys())))
PY
fi

echo ""
echo "================================================================="
echo "  Setup concluído! Próximos passos:"
echo "  1. REINICIE o Google Antigravity para ativar o servidor MCP 'earshot'."
echo "  2. (Opcional) Cole sua chave gratuita do Google AI Studio em .env para usar Gemini Flash TTS."
echo "  3. Complete brand/channel-style.md com cores, fontes e logos da sua marca."
echo "  4. Leia docs/01-instalacao.md e docs/02-video-do-zero.md para começar!"
echo "================================================================="
