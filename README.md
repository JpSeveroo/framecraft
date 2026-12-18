# FrameCraft — Estúdio de Produção e Edição de Vídeos (LADES)

Repositório oficial da **LADES — Liga Acadêmica de Desenvolvimento e Engenharia de Software** para **produção, animação 60fps, narração e edição de vídeos** construído nativamente para o **Google Antigravity** — 100% local, open-source e **sem APIs pagas**.

> **Como funciona o custo zero:**
> Toda a orquestração e edição acontece dentro do próprio **Google Antigravity** (usando o plano/disponibilidade da sua conta no Antigravity), combinada com ferramentas locais gratuitas (FFmpeg, HyperFrames, `faster-whisper`, Earshot MCP, `real-sfx`, Openverse/Kenney CC0 e `edge-tts`). Para narração mais expressiva com **Gemini 3.1 Flash TTS**, basta colar uma **chave gratuita opcional** do Google AI Studio no arquivo `.env`.

---

## Arquitetura da Stack

| Camada | Ferramentas & Skills | Papel no fluxo |
| :--- | :--- | :--- |
| **Orquestração & Edição** | **Google Antigravity** + `.agent/skills/video-editor-method` + `rough-cut` + `storyboard` + `rea-video` + `watch` | Conduz o vídeo em português no chat, decupa gravações, analisa referências e coordena todas as etapas. |
| **Motion Graphics 60fps** | **HyperFrames** (`npx hyperframes`) + **PromptMotion** (`motion-designer`, `kinetic-typography`, `launch-film`, `session-story`, `interactive-explainer`) + `threejs-*` + `shot-director` / `still-to-film` | Renderiza composições 1080p (16:9 ou 9:16) a 60fps determinísticos com física de mola analítica (*springs*), contraste WCAG AA e prévia interativa. |
| **Transcrição & Cortes** | **FFmpeg / FFprobe** + **`faster-whisper`** (local na `.venv`) + `scripts/transcribe.py`, `audit_cuts.py`, `apply_cuts.py`, `reframe.py`, `check_parado.py` | Transcreve fala em PT-BR palavra por palavra, remove silêncios/gaguejos e aplica cortes exatos sincronizados. |
| **Narração por IA** | **`scripts/narrate.py`** — **Gemini 3.1 Flash TTS** (padrão via chave gratuita `.env`) + **fallback `edge-tts`** (sem API key, PT-BR + `.srt`) | Gera narrações expressivas em português brasileiro ou trabalha diretamente com voz humana real em `raw/`. |
| **Efeitos Sonoros (SFX)** | **`scripts/fetch_sfx.py`** (Openverse Freesound CC0 + Kenney.nl CC0) + **`real-sfx`** (`from_hyperframes.py` + `mix.py`) + **Earshot MCP** (`earshot.exe mcp`) | Sincroniza efeitos sonoros reais quadro a quadro nas transições, cria foley/UI sob medida via MCP e normaliza em `-14 LUFS`. |

---

## Mapa de Pastas do Repositório

```text
.
├── README.md                              # Este guia geral
├── .env.example                           # Modelo de configuração da GEMINI_API_KEY gratuita (versionado)
├── .env                                   # Sua chave local (ignorado no Git)
├── .gitignore                             # Mantém mídia pesada, .env, .venv, sfx e .agents/skills fora do Git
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
├── references/                            # Referências globais reutilizáveis da liga (opcional)
├── templates/                             # Templates base HyperFrames (16:9 e 9:16)
├── scripts/                               # Utilitários locais (setup, narração, SFX, cortes, legendas)
│   ├── setup.ps1                          # Instalador reprodutível em 1 comando no Windows
│   ├── narrate.py                         # Gemini 3.1 Flash TTS + fallback edge-tts (+ .srt)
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

---

## Início Rápido (Windows)

```powershell
# 1. Instale os pré-requisitos (se ainda não tiver) e reabra o terminal:
winget install -e --id Git.Git OpenJS.NodeJS.LTS Gyan.FFmpeg astral-sh.uv

# 2. Clone o repositório da LADES e entre na pasta:
git clone https://github.com/JpSeveroo/framecraft.git
cd framecraft

# 3. Rode o instalador completo (cria .venv, instala skills, baixa SFX CC0 e configura MCP Earshot):
.\scripts\setup.ps1

# 4. Reinicie o Google Antigravity, abra esta pasta como workspace e comece a conversar no chat!
```

> **Antes do primeiro vídeo oficial:** preencha [brand/channel-style.md](brand/channel-style.md), coloque os logos em `brand/logos/` e (se quiser usar Gemini 3.1 Flash TTS) cole sua chave gratuita do Google AI Studio no `.env`.

---

## Guias Completos (`docs/`)

| Guia | Quando ler |
| :--- | :--- |
| [01 — Instalação do Zero](docs/01-instalacao.md) | Primeira vez configurando o PC (Antigravity, `setup.ps1`, MCP `earshot`, `.env` e `brand/`). |
| [02 — Vídeo 100% do Zero (Cenário A)](docs/02-video-do-zero.md) | Quando você **não tem gravação** e quer criar Reels, divulgação de evento ou explicativo animado só a partir de um briefing/roteiro. |
| [03 — Editar Gravação Própria (Cenário B)](docs/03-editar-gravacao.md) | Quando você **já gravou câmera, tela ou cobertura** e quer decupagem automática, legendas, zooms, motions e áudio mixado. |
| [04 — Narração e Efeitos Sonoros](docs/04-narracao-e-sfx.md) | Como configurar Gemini 3.1 Flash TTS, usar `edge-tts`, voz humana real, expandir `sfx/`, usar Earshot MCP e `real-sfx`. |
| [05 — Biblioteca de Prompts Prontos](docs/05-prompts-prontos.md) | Prompts prontos copiar-e-colar para mandar direto no chat do Google Antigravity. |

---

## Roadmap / Melhorias Futuras

Estes itens **não** estão instalados por padrão para manter o setup leve e compatível com notebooks de 4 GB de VRAM, mas estão mapeados para evolução futura:

- **TTS 100% offline com Kokoro-82M:** adicionar engine `--engine kokoro` em `scripts/narrate.py` para síntese local sem internet (requer download de pesos locais e `espeak-ng`).
- **Geração de B-rolls e cenas por IA (Fase 3 em nuvem / BYOK):**
  - **`wide-trace/open-higgsfield` (BYOK via API):** geração de cenas sob demanda sem exigir GPU local de 24 GB+ VRAM.
  - **ComfyUI em nuvem (ex.: RunPod) conectado por MCP:** ideal para máquinas com GPU dedicada ≤ 8 GB VRAM (como notebooks RTX 3050 de 4 GB).
- **Automação de publicação:** templates de thumbnail em alta resolução (1280×720) e extração em lote de múltiplos cortes verticais a partir de palestras completas da liga.

---

## Créditos e Licenças Open-Source

Este estúdio combina e adapta ferramentas abertas da comunidade — respeite a licença de cada projeto ao redistribuir:

- **[guilhermelaz/antigravity-video-editor](https://github.com/guilhermelaz/antigravity-video-editor)** (MIT) — Base do método guiado de edição local no Antigravity e scripts de corte/transcrição.
- **[HyperFrames](https://hyperframes.studio/)** — Motor de composição, prévia interativa, auditoria WCAG/layout e renderização 60fps.
- **[PromptMotion](https://promptmotion.io/skills)** (CC0 / MIT / CC-BY) — Skills de motion graphics 60fps (`motion-designer`, `kinetic-typography`, `launch-film`, `session-story`, `interactive-explainer`).
- **[Clipwing / real-sfx](https://github.com/Clipwing/skills)** (MIT / áudios `uisfx` CC0) — Extração de momentos do HyperFrames e mixagem frame-exact em `-14 LUFS`.
- **[Leonxlnx / earshot](https://github.com/Leonxlnx/earshot)** — Geração e auditoria de efeitos sonoros sob medida via servidor MCP.
- **[Openverse](https://openverse.org/) (Freesound CC0)** & **[Kenney.nl](https://kenney.nl/assets)** (CC0 1.0 Public Domain) — Efeitos sonoros reais livres para uso comercial e acadêmico sem atribuição obrigatória.
- **FFmpeg**, **`faster-whisper`**, **`edge-tts`** e **Google GenAI SDK (`google-genai`)**.
