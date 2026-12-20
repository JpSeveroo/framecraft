# setup.ps1 — Instalador Reprodutível Windows (PowerShell 5.1+)
# FrameCraft — Estúdio de Produção e Edição de Vídeos no Google Antigravity
#
# Uso:
#   .\scripts\setup.ps1                 # Instalação completa (interativa no merge do MCP)
#   .\scripts\setup.ps1 -ConfigureMcp   # Faz merge automático do MCP earshot sem perguntar
#   .\scripts\setup.ps1 -SkipSfx        # Pula o download inicial do pacote starter de SFX CC0

param(
    [switch]$ConfigureMcp,
    [switch]$SkipSfx
)

$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $RepoRoot

Write-Host "=================================================================" -ForegroundColor Cyan
Write-Host "  FrameCraft — Setup Completo (Estúdio de Vídeo)                 " -ForegroundColor Cyan
Write-Host "=================================================================" -ForegroundColor Cyan
Write-Host "Diretório do repositório: $RepoRoot" -ForegroundColor DarkGray
Write-Host ""

# ------------------------------------------------------------------------------
# 1. Pré-requisitos
# ------------------------------------------------------------------------------
function Check-Command {
    param(
        [string]$Name,
        [string]$WingetId,
        [string]$Hint
    )
    if (Get-Command $Name -ErrorAction SilentlyContinue) {
        Write-Host "  [OK] $Name encontrado" -ForegroundColor Green
        return $true
    } else {
        Write-Host "  [X]  $Name NÃO encontrado." -ForegroundColor Yellow
        if ($WingetId) {
            Write-Host "       Instale com: winget install -e --id $WingetId" -ForegroundColor DarkGray
        }
        if ($Hint) {
            Write-Host "       $Hint" -ForegroundColor DarkGray
        }
        return $false
    }
}

Write-Host "[1/6] Verificando pré-requisitos..." -ForegroundColor Cyan
$okGit     = Check-Command "git"     "Git.Git"
$okNode    = Check-Command "node"    "OpenJS.NodeJS.LTS"
$okNpx     = Check-Command "npx"     "OpenJS.NodeJS.LTS"
$okFfmpeg  = Check-Command "ffmpeg"  "Gyan.FFmpeg"
$okFfprobe = Check-Command "ffprobe" "Gyan.FFmpeg"
$okUv      = Check-Command "uv"      "astral-sh.uv"

if (-not ($okGit -and $okNode -and $okNpx -and $okFfmpeg -and $okFfprobe -and $okUv)) {
    Write-Host ""
    Write-Host "Instale os pré-requisitos faltantes acima, feche e reabra o PowerShell e rode .\scripts\setup.ps1 novamente." -ForegroundColor Red
    exit 1
}

# ------------------------------------------------------------------------------
# 2. Ambiente virtual .venv via uv + pacotes Python (Earshot direto do GitHub!)
# ------------------------------------------------------------------------------
Write-Host ""
Write-Host "[2/6] Configurando .venv com uv (Python 3.12 + pacotes da stack)..." -ForegroundColor Cyan
$VenvPython = Join-Path $RepoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $VenvPython)) {
    uv venv --python 3.12 .venv
    if ($LASTEXITCODE -ne 0) { throw "Falha ao criar .venv com uv." }
} else {
    Write-Host "  [OK] .venv já existe — atualizando pacotes..." -ForegroundColor Green
}

# ATENÇÃO: NUNCA instale 'earshot' do PyPI (é outro pacote). Sempre direto do GitHub:
uv pip install --python $VenvPython `
    faster-whisper `
    numpy `
    onnxruntime `
    google-genai `
    edge-tts `
    yt-dlp `
    librosa `
    manim `
    "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot"
if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar pacotes Python na .venv via uv pip." }

Write-Host "  Verificando HyperFrames CLI..." -ForegroundColor DarkGray
npx --yes hyperframes --version
if ($LASTEXITCODE -ne 0) { throw "Falha ao verificar HyperFrames via npx." }

# ------------------------------------------------------------------------------
# 3. Arquivo .env local a partir de .env.example
# ------------------------------------------------------------------------------
Write-Host ""
Write-Host "[3/6] Verificando arquivo .env..." -ForegroundColor Cyan
$EnvFile = Join-Path $RepoRoot ".env"
$EnvExample = Join-Path $RepoRoot ".env.example"
if (-not (Test-Path $EnvFile)) {
    if (Test-Path $EnvExample) {
        Copy-Item $EnvExample $EnvFile
        Write-Host "  [OK] .env criado a partir de .env.example (preencha GEMINI_API_KEY quando for usar Gemini TTS)." -ForegroundColor Green
    } else {
        "GEMINI_API_KEY=" | Out-File -FilePath $EnvFile -Encoding utf8
        Write-Host "  [OK] .env básico criado." -ForegroundColor Green
    }
} else {
    Write-Host "  [OK] .env local já existe (preservado)." -ForegroundColor Green
}

# ------------------------------------------------------------------------------
# 4. Skills externas em .agents/skills/
# ------------------------------------------------------------------------------
Write-Host ""
Write-Host "[4/6] Instalando Agent Skills em .agents/skills/..." -ForegroundColor Cyan
$SkillsDir = Join-Path $RepoRoot ".agents\skills"
New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null

# 4a. Skills rastreadas no skills-lock.json (via npx skills)
if (Test-Path (Join-Path $RepoRoot "skills-lock.json")) {
    Write-Host "  -> Restaurando skills de skills-lock.json via npx skills install..." -ForegroundColor DarkGray
    npx --yes skills install -y
    if ($LASTEXITCODE -ne 0) {
        Write-Host "  [AVISO] 'npx skills install' retornou aviso; tentando fallback via 'npx skills add'..." -ForegroundColor Yellow
        $FallbackRepos = @(
            "mankidev/antialgorithm",
            "Tejashmakwana/motionmaxxing",
            "NiazMorshed2007/reanimate",
            "alchaincyf/huashu-art-motion",
            "LottieFiles/motion-design-skill",
            "bradautomates/claude-video",
            "AustinZ21/cinematic-skills",
            "JuneYaooo/rea-video",
            "CloudAI-X/threejs-skills",
            "matt-j-penny/storyboard",
            "matt-j-penny/rough-cut"
        )
        foreach ($repo in $FallbackRepos) {
            npx --yes skills add $repo -y
        }
    }
    $RequiredSkills = @(
        @{ Folder = "antialgorithm";     Repo = "mankidev/antialgorithm" },
        @{ Folder = "motionmaxxing";     Repo = "Tejashmakwana/motionmaxxing" },
        @{ Folder = "reanimate";         Repo = "NiazMorshed2007/reanimate" },
        @{ Folder = "huashu-art-motion"; Repo = "alchaincyf/huashu-art-motion" }
    )
    foreach ($item in $RequiredSkills) {
        if (-not (Test-Path (Join-Path $SkillsDir $item.Folder))) {
            Write-Host "  -> Instalando skill complementar ($($item.Repo))..." -ForegroundColor DarkGray
            npx --yes skills add $item.Repo -y
        }
    }
    if (-not ((Test-Path (Join-Path $SkillsDir "shot-director")) -and (Test-Path (Join-Path $SkillsDir "still-to-film")))) {
        Write-Host "  -> Instalando skills cinematográficas complementares (AustinZ21/cinematic-skills)..." -ForegroundColor DarkGray
        npx --yes skills add AustinZ21/cinematic-skills -y
    }
} else {
    Write-Host "  -> Instalando skills base via npx skills add..." -ForegroundColor DarkGray
    foreach ($repo in @(
        "mankidev/antialgorithm",
        "Tejashmakwana/motionmaxxing",
        "NiazMorshed2007/reanimate",
        "alchaincyf/huashu-art-motion",
        "LottieFiles/motion-design-skill",
        "bradautomates/claude-video",
        "AustinZ21/cinematic-skills",
        "JuneYaooo/rea-video",
        "CloudAI-X/threejs-skills",
        "matt-j-penny/storyboard",
        "matt-j-penny/rough-cut"
    )) {
        npx --yes skills add $repo -y
    }
}

# 4a2. Skill motion-design (LottieFiles/motion-design-skill) via git clone se ainda não presente
$MotionDesignDest = Join-Path $SkillsDir "motion-design"
if (-not (Test-Path (Join-Path $MotionDesignDest "SKILL.md"))) {
    Write-Host "  -> Instalando skill motion-design (LottieFiles/motion-design-skill)..." -ForegroundColor DarkGray
    $TmpLottie = Join-Path $env:TEMP ("lottie-skill-" + [guid]::NewGuid().ToString("N").Substring(0, 8))
    try {
        git clone --depth 1 https://github.com/LottieFiles/motion-design-skill.git $TmpLottie
        if ($LASTEXITCODE -eq 0 -and (Test-Path (Join-Path $TmpLottie "skills\motion-design"))) {
            if (Test-Path $MotionDesignDest) { Remove-Item -Recurse -Force $MotionDesignDest }
            Copy-Item -Recurse -Force (Join-Path $TmpLottie "skills\motion-design") $MotionDesignDest
            Write-Host "     [OK] motion-design instalada em .agents/skills/motion-design/" -ForegroundColor Green
        }
    } finally {
        if (Test-Path $TmpLottie) { Remove-Item -Recurse -Force $TmpLottie }
    }
}

# 4b. As 5 skills do PromptMotion (download direto de Markdown)
Write-Host "  -> Baixando as 5 skills do PromptMotion..." -ForegroundColor DarkGray
$PromptMotionSlugs = @(
    "motion-designer",
    "kinetic-typography",
    "session-story",
    "launch-film",
    "interactive-explainer"
)
foreach ($slug in $PromptMotionSlugs) {
    $destDir = Join-Path $SkillsDir $slug
    $destFile = Join-Path $destDir "SKILL.md"
    $url = "https://promptmotion.io/api/skills/raw/$slug"
    try {
        $resp = Invoke-WebRequest -Uri $url -UseBasicParsing -TimeoutSec 25 -Headers @{ "User-Agent" = "AntigravityVideoEditor-Setup/1.0" }
        $content = [string]$resp.Content
        if ($content -match "<html" -or -not $content.TrimStart().StartsWith("---")) {
            throw "Conteúdo inválido retornado por $url"
        }
        New-Item -ItemType Directory -Force -Path $destDir | Out-Null
        [System.IO.File]::WriteAllText($destFile, $content, (New-Object System.Text.UTF8Encoding($false)))
        Write-Host "     [OK] promptmotion/$slug" -ForegroundColor Green
    } catch {
        Write-Host "     [AVISO] Falha ao baixar skill PromptMotion '$slug': $($_.Exception.Message)" -ForegroundColor Yellow
    }
}

# 4c. Skill real-sfx completa (incluindo scripts e sons CC0 embutidos) de Clipwing/skills
Write-Host "  -> Instalando skill completa real-sfx (Clipwing/skills)..." -ForegroundColor DarkGray
$TmpClipwing = Join-Path $env:TEMP ("clipwing-skills-" + [guid]::NewGuid().ToString("N").Substring(0, 8))
$RealSfxDest = Join-Path $SkillsDir "real-sfx"
try {
    git clone --depth 1 https://github.com/Clipwing/skills.git $TmpClipwing
    if ($LASTEXITCODE -ne 0) { throw "git clone Clipwing/skills falhou." }
    $RealSfxSrc = Join-Path $TmpClipwing "skills\real-sfx"
    if (Test-Path $RealSfxDest) { Remove-Item -Recurse -Force $RealSfxDest }
    Copy-Item -Recurse -Force $RealSfxSrc $RealSfxDest
    Write-Host "     [OK] real-sfx copiada integralmente para .agents/skills/real-sfx/" -ForegroundColor Green
} finally {
    if (Test-Path $TmpClipwing) { Remove-Item -Recurse -Force $TmpClipwing }
}

# 4d. Skills earshot e real-sound de Leonxlnx/earshot
Write-Host "  -> Instalando skills earshot e real-sound (Leonxlnx/earshot)..." -ForegroundColor DarkGray
$TmpEarshot = Join-Path $env:TEMP ("earshot-skills-" + [guid]::NewGuid().ToString("N").Substring(0, 8))
try {
    git clone --depth 1 --filter=blob:none --sparse https://github.com/Leonxlnx/earshot.git $TmpEarshot
    if ($LASTEXITCODE -ne 0) { throw "git clone Leonxlnx/earshot falhou." }
    git -C $TmpEarshot sparse-checkout set skills
    foreach ($ename in @("earshot", "real-sound")) {
        $eSrc = Join-Path $TmpEarshot "skills\$ename"
        $eDst = Join-Path $SkillsDir $ename
        if (Test-Path $eSrc) {
            if (Test-Path $eDst) { Remove-Item -Recurse -Force $eDst }
            Copy-Item -Recurse -Force $eSrc $eDst
            Write-Host "     [OK] $ename instalada em .agents/skills/$ename/" -ForegroundColor Green
        }
    }
} finally {
    if (Test-Path $TmpEarshot) { Remove-Item -Recurse -Force $TmpEarshot }
}

# ------------------------------------------------------------------------------
# 5. Biblioteca local de SFX CC0 + conexão e indexação na real-sfx
# ------------------------------------------------------------------------------
Write-Host ""
Write-Host "[5/6] Configurando biblioteca CC0 local (sfx/) e indexando na real-sfx..." -ForegroundColor Cyan
$SfxDir = Join-Path $RepoRoot "sfx"
New-Item -ItemType Directory -Force -Path $SfxDir | Out-Null

if (-not $SkipSfx) {
    & $VenvPython (Join-Path $RepoRoot "scripts\fetch_sfx.py") --pack starter
    if ($LASTEXITCODE -ne 0) {
        Write-Host "  [AVISO] fetch_sfx.py retornou aviso; continuando indexação do que foi baixado." -ForegroundColor Yellow
    }
} else {
    Write-Host "  [SKIP] Download de SFX pulado por -SkipSfx." -ForegroundColor DarkGray
}

$RealSfxSetup = Join-Path $RealSfxDest "scripts\setup.py"
$RealSfxBuild = Join-Path $RealSfxDest "scripts\build_index.py"
if ((Test-Path $RealSfxSetup) -and (Test-Path $RealSfxBuild)) {
    & $VenvPython $RealSfxSetup add-library local_sfx $SfxDir --tier main
    & $VenvPython $RealSfxBuild
    & $VenvPython $RealSfxSetup check
} else {
    Write-Host "  [AVISO] Scripts da real-sfx não encontrados em $RealSfxDest." -ForegroundColor Yellow
}

# ------------------------------------------------------------------------------
# 6. Configuração do servidor MCP "earshot" no Google Antigravity
# ------------------------------------------------------------------------------
Write-Host ""
Write-Host "[6/6] Configuração do servidor MCP 'earshot' para o Google Antigravity" -ForegroundColor Cyan
$EarshotExe = (Resolve-Path (Join-Path $RepoRoot ".venv\Scripts\earshot.exe")).Path
$EarshotJsonEscaped = $EarshotExe.Replace("\", "\\")
$McpConfigPath = Join-Path $env:USERPROFILE ".gemini\config\mcp_config.json"

$McpSnippet = @"
{
  "mcpServers": {
    "earshot": {
      "command": "$EarshotJsonEscaped",
      "args": ["mcp"],
      "timeoutSeconds": -1
    }
  }
}
"@

Write-Host ""
Write-Host "Bloco JSON do servidor MCP 'earshot' (destino: $McpConfigPath):" -ForegroundColor White
Write-Host $McpSnippet -ForegroundColor DarkCyan

$doMerge = $ConfigureMcp.IsPresent
if (-not $doMerge) {
    Write-Host ""
    $ans = Read-Host "Deseja adicionar/atualizar 'earshot' automaticamente em $McpConfigPath sem apagar servidores existentes? [S/n]"
    if ([string]::IsNullOrWhiteSpace($ans) -or $ans -match "^[sSyY]") {
        $doMerge = $true
    }
}

if ($doMerge) {
    $mcpParent = Split-Path $McpConfigPath -Parent
    New-Item -ItemType Directory -Force -Path $mcpParent | Out-Null

    $mergeScript = @'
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
print("Servidores configurados:", ", ".join(sorted(servers.keys())))
'@
    $mergeScript | & $VenvPython - $McpConfigPath $EarshotExe
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  [OK] Merge seguro concluído em $McpConfigPath." -ForegroundColor Green
    } else {
        Write-Host "  [AVISO] Não foi possível atualizar $McpConfigPath automaticamente. Cole o bloco JSON acima manualmente." -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "=================================================================" -ForegroundColor Green
Write-Host "  Setup concluído! Próximos passos:" -ForegroundColor Green
Write-Host "  1. REINICIE o Google Antigravity para ativar o servidor MCP 'earshot'." -ForegroundColor White
Write-Host "  2. (Opcional) Cole sua chave gratuita do Google AI Studio em .env para usar Gemini Flash TTS (gemini-3.8-flash-tts)." -ForegroundColor White
Write-Host "  3. Complete brand/channel-style.md com cores, fontes e logos da sua marca." -ForegroundColor White
Write-Host "  4. Leia docs/01-instalacao.md e docs/02-video-do-zero.md para começar!" -ForegroundColor White
Write-Host "=================================================================" -ForegroundColor Green
