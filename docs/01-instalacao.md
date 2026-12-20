# 01 — Instalação do Zero (Windows)

Este guia prepara qualquer computador Windows para produzir e editar vídeos no **FrameCraft** com o **Google Antigravity** em menos de 10 minutos.

---

## 1. Instale os pré-requisitos do sistema

1. Instale o **Google Antigravity** e faça login com sua conta.
2. Abra o **PowerShell** e instale as ferramentas base via `winget`:

```powershell
winget install -e --id Git.Git
winget install -e --id OpenJS.NodeJS.LTS
winget install -e --id Gyan.FFmpeg
winget install -e --id astral-sh.uv
```

3. **Feche e reabra o PowerShell** para que `git`, `node`, `npx`, `ffmpeg`, `ffprobe` e `uv` entrem no `PATH`.

---

## 2. Clone o repositório

Escolha uma pasta de projetos no seu PC (ex.: `Documents\Projetos`) e clone o repositório:

```powershell
git clone https://github.com/JpSeveroo/framecraft.git
cd framecraft
```

---

## 3. Execute o instalador automático (`scripts/setup.ps1`)

Dentro da pasta do repositório, rode:

```powershell
.\scripts\setup.ps1
```

> Se o PowerShell bloquear a execução de scripts na primeira vez, rode:
> `powershell -ExecutionPolicy Bypass -File .\scripts\setup.ps1`

O script faz tudo automaticamente em 6 etapas:
1. Verifica se `git`, `node`, `npx`, `ffmpeg`, `ffprobe` e `uv` estão funcionando.
2. Cria o ambiente virtual `.venv` (Python 3.12 via `uv`) e instala `faster-whisper`, `numpy`, `onnxruntime`, `google-genai`, `edge-tts`, `yt-dlp`, **`librosa`** (detecção de BPM/batidas), **`manim`** (animações matemáticas 60fps) e o **Earshot MCP** direto do GitHub (`Leonxlnx/earshot` — nunca do PyPI).
3. Cria o arquivo `.env` local a partir do `.env.example` (se ainda não existir).
4. Instala todas as **Agent Skills** externas em `.agents/skills/`:
   - Skills base do `skills-lock.json` (`antialgorithm`, `motionmaxxing`, `motion-design-skill`, `reanimate`, `huashu-art-motion`, `watch`, `rea-video`, `rough-cut`, `storyboard`, `shot-director`, `still-to-film`, `threejs-*`);
   - As 5 skills do **PromptMotion** (`motion-designer`, `kinetic-typography`, `session-story`, `launch-film`, `interactive-explainer`);
   - Pasta completa da **`real-sfx`** (com scripts e 936 sons `uisfx` CC0);
   - Skills **`earshot`** e **`real-sound`**.
5. Baixa o pacote inicial de efeitos sonoros CC0 (`scripts/fetch_sfx.py --pack starter` — Openverse Freesound + Kenney.nl), conecta `sfx/` à `real-sfx` e gera o índice (`build_index.py`).
6. Exibe o bloco JSON do servidor MCP **`earshot`** e oferece fazer o merge seguro direto em `%USERPROFILE%\.gemini\config\mcp_config.json` (sem apagar nenhum outro servidor MCP que você já tenha).

---

## 4. Ative e confira o servidor MCP `earshot` no Google Antigravity

1. **Reinicie completamente o Google Antigravity** após o `setup.ps1` terminar.
2. Abra a pasta do repositório (`framecraft`) como workspace no Antigravity.
3. No menu **Opções Adicionais (`...`) > MCP Servers / Plugins**, confirme que o servidor **`earshot`** aparece conectado (com 20 ferramentas disponíveis, como `make`, `sounds`, `measure`, `critique`).
4. Se preferir configurar manualmente, abra `%USERPROFILE%\.gemini\config\mcp_config.json` e garanta que dentro de `"mcpServers"` exista:

```json
"earshot": {
  "command": "C:\\CAMINHO\\COMPLETO\\PARA\\framecraft\\.venv\\Scripts\\earshot.exe",
  "args": ["mcp"],
  "timeoutSeconds": -1
}
```

---

## 5. Configure o `.env` (opcional, recomendado para narração)

Para usar o **Gemini Flash TTS (`gemini-3.8-flash-tts`)** (voz expressiva com controle de tom e emoção):

1. Acesse **https://aistudio.google.com/** com sua conta Google.
2. Clique em **Get API key** → **Create API key** (chave gratuita).
3. Abra o arquivo `.env` na raiz do repositório e cole a chave:

```env
GEMINI_API_KEY=cole_sua_chave_aqui
```

> **Segurança:** o arquivo `.env` está no `.gitignore` e **nunca** é enviado ao GitHub.
> Se você deixar a chave em branco, ainda pode gerar narração gratuitamente sem chave usando o fallback `edge-tts` ou usar sua própria gravação de voz.

---

## 6. Preencha a identidade visual da sua marca (`brand/`)

Antes de produzir o primeiro vídeo oficial:
1. Abra [brand/channel-style.md](../brand/channel-style.md) e preencha os placeholders (`[@SEU_ARROBA]`, `[PALETA DE CORES]`, `[TIPOGRAFIA]`, `[TOM DE VOZ]`).
2. Coloque os logos da sua marca/canal em `brand/logos/`.
3. Confira [brand/piso.md](../brand/piso.md) para conhecer o padrão técnico mínimo (60fps, `-14 LUFS`, contraste WCAG AA, máximo `2s` parado).

Tudo pronto! Agora escolha seu fluxo:
- Vai criar um vídeo **sem gravação**? Siga para [02 — Vídeo 100% do Zero](02-video-do-zero.md).
- Já tem **vídeo gravado** para editar? Siga para [03 — Editar Gravação Própria](03-editar-gravacao.md).
