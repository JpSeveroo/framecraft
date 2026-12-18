<div align="center">

# 🎬 FrameCraft

### Estúdio de Produção, Motion 60fps, Narração e Edição de Vídeos

Construído para a **LADES — Liga Acadêmica de Desenvolvimento e Engenharia de Software** e integrado nativamente ao **Google Antigravity** — **100% local, open-source e sem APIs pagas**.

<p>
  <img src="https://img.shields.io/badge/Google_Antigravity-Native_Studio-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Antigravity" />
  <img src="https://img.shields.io/badge/Custo-Zero_%7C_Open--Source-10B981?style=for-the-badge" alt="Custo Zero" />
  <img src="https://img.shields.io/badge/Render-1080p_60fps-8B5CF6?style=for-the-badge&logo=ffmpeg&logoColor=white" alt="1080p 60fps" />
  <img src="https://img.shields.io/badge/Python-3.12_%2B_uv-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Windows-PowerShell_5.1%2B-0078D4?style=for-the-badge&logo=windows&logoColor=white" alt="Windows" />
  <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge" alt="MIT License" />
</p>

<p>
  <a href="#-início-rápido-windows">Início Rápido</a> •
  <a href="#-arquitetura-da-stack">Arquitetura</a> •
  <a href="#-mapa-de-pastas">Estrutura</a> •
  <a href="#-baixando-referências-com-yt-dlp">yt-dlp</a> •
  <a href="#-guias-completos">Guias</a> •
  <a href="#-roadmap">Roadmap</a> •
  <a href="#-créditos-e-licenças">Créditos</a>
</p>

</div>

---

> [!TIP]
> **Como funciona o custo zero:** toda a orquestração e edição acontece dentro do próprio **Google Antigravity** (usando a disponibilidade da sua conta), combinada com ferramentas locais gratuitas (`FFmpeg`, `HyperFrames`, `faster-whisper`, `yt-dlp`, `Earshot MCP`, `real-sfx`, Openverse/Kenney CC0 e `edge-tts`). Para narração mais expressiva com **Gemini Flash TTS (`gemini-3.8-flash-tts`)**, basta colar uma **chave gratuita opcional** do Google AI Studio no `.env`.

### ✨ O que o FrameCraft entrega

| ⚡ Fluxo Guiado no Chat | 🎨 Motion 60fps Determinístico | 🔊 Áudio `-14 LUFS` Real | 🛡️ Piso Anti-AI-Slop |
| :--- | :--- | :--- | :--- |
| Peça em português no Antigravity — do roteiro ao MP4 final, sem precisar de Premiere ou After Effects. | Composições `16:9` e `9:16` em 1080p 60fps com física de molas analítica (*springs*) e prévia interativa. | Voz nivelada, *ducking* automático, biblioteca CC0 sincronizada por frame e foley sob medida via Earshot MCP. | Contraste WCAG AA, texto mínimo `26px`, máximo `2.0s` de tela parada e conferência visual antes do render. |

---

## 🔄 Fluxo de Produção

```mermaid
flowchart LR
    A["📥 Entrada<br/>Briefing · raw/ · assets/<br/>references/ (yt-dlp)"] --> B["🧠 Orquestração<br/>Google Antigravity<br/>video-editor-method + watch/rea-video"]
    B --> C["✂️ Decupagem & Voz<br/>faster-whisper · FFmpeg<br/>Gemini TTS / edge-tts"]
    B --> D["🎞️ Motion 60fps<br/>HyperFrames + PromptMotion<br/>Three.js · Shot Director"]
    C --> E["🔊 Mixagem -14 LUFS<br/>real-sfx + sfx/ CC0<br/>Earshot MCP"]
    D --> E
    E --> F["🚀 Entrega Final<br/>projects/&lt;nome&gt;/renders/<br/>MP4 1080p 60fps + SRT"]
```

---

## 🧩 Arquitetura da Stack

| Camada | Ferramentas & Skills | Papel no fluxo |
| :--- | :--- | :--- |
| **🧠 Orquestração & Edição** | **Google Antigravity** · `.agent/skills/video-editor-method` · `rough-cut` · `storyboard` · `rea-video` · `watch` · **`yt-dlp`** | Conduz o vídeo em português no chat, baixa vídeos de referência (`.venv\Scripts\yt-dlp.exe`), decupa gravações, analisa estilo/ritmo e coordena todas as etapas. |
| **🎞️ Motion Graphics 60fps** | **HyperFrames** (`npx hyperframes`) · **PromptMotion** (`motion-designer`, `kinetic-typography`, `launch-film`, `session-story`, `interactive-explainer`) · `threejs-*` · `shot-director` / `still-to-film` | Renderiza composições 1080p (`16:9` ou `9:16`) a 60fps determinísticos com física de mola analítica (*springs*), contraste WCAG AA e prévia interativa. |
| **✂️ Transcrição & Cortes** | **FFmpeg / FFprobe** · **`faster-whisper`** (local na `.venv`) · `scripts/transcribe.py`, `audit_cuts.py`, `apply_cuts.py`, `reframe.py`, `check_parado.py` | Transcreve fala em PT-BR palavra por palavra, remove silêncios/gaguejos e aplica cortes exatos sincronizados. |
| **🎙️ Narração por IA** | **`scripts/narrate.py`** — **Gemini Flash TTS (`gemini-3.8-flash-tts`)** (padrão via chave gratuita `.env`) + **fallback `edge-tts`** (sem API key, PT-BR + `.srt`) | Gera narrações expressivas em português brasileiro ou trabalha diretamente com voz humana real em `raw/`. |
| **🔊 Efeitos Sonoros (SFX)** | **`scripts/fetch_sfx.py`** (Openverse Freesound CC0 + Kenney.nl CC0) · **`real-sfx`** (`from_hyperframes.py` + `mix.py`) · **Earshot MCP** (`earshot.exe mcp`) | Sincroniza efeitos sonoros reais quadro a quadro nas transições, cria foley/UI sob medida via MCP e normaliza em `-14 LUFS`. |

---

## 🚀 Início Rápido (Windows)

```powershell
# 1. Instale os pré-requisitos (se ainda não tiver) e reabra o terminal:
winget install -e --id Git.Git OpenJS.NodeJS.LTS Gyan.FFmpeg astral-sh.uv

# 2. Clone o repositório da LADES e entre na pasta:
git clone https://github.com/JpSeveroo/framecraft.git
cd framecraft

# 3. Rode o instalador completo (cria .venv, instala skills + yt-dlp, baixa SFX CC0 e configura MCP Earshot):
.\scripts\setup.ps1

# 4. Reinicie o Google Antigravity, abra esta pasta como workspace e comece a conversar no chat!
```

> [!IMPORTANT]
> **Antes do primeiro vídeo oficial:** preencha [`brand/channel-style.md`](brand/channel-style.md), coloque os logos oficiais da LADES em `brand/logos/` e (se quiser usar **Gemini Flash TTS — `gemini-3.8-flash-tts`**) cole sua chave gratuita do Google AI Studio no `.env`.

---

## 📥 Baixando Referências com `yt-dlp`

O `yt-dlp` já vem instalado localmente na `.venv` via `setup.ps1`:

```powershell
# Baixar vídeo do YouTube como referência de estilo/ritmo (salvo em references/ ou projects/<nome>/references/):
.\.venv\Scripts\yt-dlp.exe -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/references/%(title)s.%(ext)s" "<URL_DO_YOUTUBE>"

# Baixar apenas um trecho específico para raw/ quando necessário (ex.: de 00:30 até 01:05):
.\.venv\Scripts\yt-dlp.exe --download-sections "*00:30-01:05" -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/raw/trecho_%(section_start)s.%(ext)s" "<URL_DO_YOUTUBE>"
```

> [!WARNING]
> **Direitos autorais:** vídeos baixados em `references/` (ou `projects/<nome>/references/`) servem exclusivamente para **análise de estilo, ritmo e edição** pelas skills `watch` e `rea-video` (e ficam fora do Git via `.gitignore`). Qualquer trecho reutilizado em vídeos públicos da LADES deve possuir **licença compatível** (ex.: Creative Commons) ou **autorização expressa** do autor.

---

## 📂 Mapa de Pastas

<details open>
<summary><strong>Ver estrutura completa do repositório</strong></summary>

```text
framecraft/
├── README.md                              # Este guia geral
├── .env.example                           # Modelo de configuração da GEMINI_API_KEY gratuita (versionado)
├── .env                                   # Sua chave local (ignorado no Git)
├── .gitignore                             # Mantém mídia pesada, .env, .venv, sfx, references e skills externas fora do Git
├── skills-lock.json                       # Lockfile de skills base restauradas via npx skills
│
├── brand/                                 # Identidade visual e regras editoriais da LADES (preencher cores/logos)
│   ├── channel-style.md                   # Template de cores, tipografia, tom de voz e formatos
│   ├── piso.md                            # Piso fixo de qualidade anti-AI-slop (60fps, -14 LUFS, WCAG AA)
│   └── logos/                             # Logos oficiais da LADES (.svg / .png)
│
├── docs/                                  # Manuais passo a passo para qualquer membro da LADES
│   ├── 01-instalacao.md                   # Instalação do zero no Windows
│   ├── 02-video-do-zero.md                # Cenário A: criar vídeo 100% do zero
│   ├── 03-editar-gravacao.md              # Cenário B: editar gravação própria (câmera/tela)
│   ├── 04-narracao-e-sfx.md               # Narração (Gemini TTS / edge-tts / voz real) + SFX + Earshot
│   └── 05-prompts-prontos.md              # Prompts prontos copiar-e-colar para o chat do Antigravity
│
├── references/                            # Referências globais baixadas/salvas (ignorado no Git, exceto .gitkeep)
├── templates/                             # Templates base HyperFrames (16:9 e 9:16)
├── scripts/                               # Utilitários locais (setup, narração, SFX, cortes, legendas)
│   ├── setup.ps1                          # Instalador reprodutível em 1 comando no Windows
│   ├── narrate.py                         # Gemini Flash TTS (gemini-3.8-flash-tts) + fallback edge-tts (+ .srt)
│   ├── fetch_sfx.py                       # Download CC0 (Openverse Freesound + Kenney.nl)
│   └── transcribe.py / audit_cuts.py / apply_cuts.py / reframe.py / inject_captions.py / check_parado.py
│
├── .agent/skills/video-editor-method/     # Skill principal do método (versionada no Git)
├── .agents/skills/                        # Skills externas instaladas pelo setup.ps1 (ignorado no Git)
├── sfx/                                   # Biblioteca local de SFX CC0 + catalog.json (ignorado no Git)
├── .venv/                                 # Ambiente Python gerenciado via uv (ignorado no Git)
│
└── projects/                              # Um diretório por vídeo produzido (ignorado no Git, exceto _template/)
    └── _template/                         # Modelo oficial para duplicar a cada novo vídeo
        ├── raw/                           # Vídeos brutos e áudios gravados (câmera, tela, microfone)
        ├── assets/                        # Imagens, prints, slides, gráficos, músicas e narrações
        ├── references/                    # Vídeos ou prints de estilo/ritmo para o projeto
        ├── work/                          # Arquivos intermediários (transcrição, cortes, cues, snapshots)
        └── renders/                       # Vídeos finais exportados (.mp4) e legendas (.srt)
```

</details>

---

## 📚 Guias Completos

| # | Guia | Quando ler |
| :---: | :--- | :--- |
| 🛠️ | **[01 — Instalação do Zero](docs/01-instalacao.md)** | Primeira vez configurando o PC (Antigravity, `setup.ps1`, MCP `earshot`, `.env` e `brand/`). |
| ✨ | **[02 — Vídeo 100% do Zero (Cenário A)](docs/02-video-do-zero.md)** | Quando você **não tem gravação** e quer criar Reels, divulgação de evento ou explicativo animado a partir de um briefing/roteiro. |
| 🎥 | **[03 — Editar Gravação Própria (Cenário B)](docs/03-editar-gravacao.md)** | Quando você **já gravou câmera, tela ou cobertura** e quer decupagem automática, legendas, zooms, motions e áudio mixado. |
| 🎙️ | **[04 — Narração e Efeitos Sonoros](docs/04-narracao-e-sfx.md)** | Como configurar Gemini Flash TTS (`gemini-3.8-flash-tts`), usar `edge-tts`, voz humana real, expandir `sfx/`, usar Earshot MCP e `real-sfx`. |
| 💬 | **[05 — Biblioteca de Prompts Prontos](docs/05-prompts-prontos.md)** | Prompts prontos copiar-e-colar para mandar direto no chat do Google Antigravity. |

---

## 🗺️ Roadmap

Itens mapeados para evolução futura *(mantidos fora da instalação padrão para preservar o setup leve e compatível com notebooks de 4 GB de VRAM)*:

- [ ] **TTS 100% offline com Kokoro-82M:** adicionar engine `--engine kokoro` em `scripts/narrate.py` para síntese local sem internet (requer pesos locais e `espeak-ng`).
- [ ] **Geração de B-rolls e cenas por IA (Fase 3 em nuvem / BYOK):**
  - `wide-trace/open-higgsfield` (BYOK via API) para geração sob demanda sem exigir GPU local de 24 GB+ VRAM.
  - ComfyUI em nuvem (ex.: RunPod) conectado por MCP para máquinas com GPU dedicada ≤ 8 GB VRAM (como notebooks RTX 3050 de 4 GB).
- [ ] **Automação de publicação:** templates de thumbnail em alta resolução (`1280×720`) e extração em lote de múltiplos cortes verticais a partir de palestras completas da LADES.

---

## 🤝 Créditos e Licenças

Este estúdio combina e adapta ferramentas abertas da comunidade — respeite a licença de cada projeto ao redistribuir:

| Projeto | Licença | Papel |
| :--- | :---: | :--- |
| **[guilhermelaz/antigravity-video-editor](https://github.com/guilhermelaz/antigravity-video-editor)** | MIT | Base do método guiado de edição local no Antigravity e scripts de corte/transcrição. |
| **[HyperFrames](https://hyperframes.studio/)** | Open-Source | Motor de composição, prévia interativa, auditoria WCAG/layout e renderização 60fps. |
| **[PromptMotion](https://promptmotion.io/skills)** | CC0 / MIT / CC-BY | Skills de motion graphics 60fps (`motion-designer`, `kinetic-typography`, `launch-film`, `session-story`, `interactive-explainer`). |
| **[Clipwing / real-sfx](https://github.com/Clipwing/skills)** | MIT / CC0 | Extração de momentos do HyperFrames e mixagem frame-exact em `-14 LUFS` (+ `uisfx` CC0). |
| **[Leonxlnx / earshot](https://github.com/Leonxlnx/earshot)** | Open-Source | Geração e auditoria de efeitos sonoros sob medida via servidor MCP. |
| **[Openverse](https://openverse.org/) & [Kenney.nl](https://kenney.nl/assets)** | CC0 1.0 | Efeitos sonoros reais livres para uso comercial e acadêmico sem atribuição obrigatória. |
| **FFmpeg · `faster-whisper` · `yt-dlp` · `edge-tts` · `google-genai`** | Open-Source | Processamento de mídia, transcrição local, download de referências (`yt-dlp`, Unlicense) e síntese de voz. |

---

<div align="center">
  <sub>Feito com 💻 para a <strong>LADES — Liga Acadêmica de Desenvolvimento e Engenharia de Software</strong></sub>
</div>
