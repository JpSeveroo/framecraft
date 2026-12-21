<div align="center">

# 🎬 FrameCraft

### Estúdio Local de Produção, Motion 60fps, Narração e Edição de Vídeos

Produza, anime e edite vídeos profissionais diretamente pelo chat do **Google Antigravity** — **100% local, open-source, adaptável a qualquer marca e sem APIs pagas**.

<p>
  <img src="https://img.shields.io/badge/Google_Antigravity-Native_Studio-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Antigravity" />
  <img src="https://img.shields.io/badge/Custo-Zero_%7C_Open--Source-10B981?style=for-the-badge" alt="Custo Zero" />
  <img src="https://img.shields.io/badge/Render-1080p_60fps-8B5CF6?style=for-the-badge&logo=ffmpeg&logoColor=white" alt="1080p 60fps" />
  <img src="https://img.shields.io/badge/Python-3.12_%2B_uv-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/OS-Windows_%7C_macOS_%7C_Linux-0078D4?style=for-the-badge" alt="Windows, macOS e Linux" />
  <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge" alt="MIT License" />
</p>

<p>
  <a href="#-o-que-você-pode-criar">O que criar</a> •
  <a href="#-fluxo-de-produção">Fluxo</a> •
  <a href="#-arquitetura-da-stack">Arquitetura</a> •
  <a href="#-início-rápido">Início Rápido</a> •
  <a href="#-mapa-de-pastas">Estrutura</a> •
  <a href="#-guias-completos">Guias</a> •
  <a href="#-roadmap">Roadmap</a> •
  <a href="#-créditos-e-licenças">Créditos</a>
</p>

</div>

---

> [!TIP]
> **Por que custo zero?** Toda a orquestração e edição acontece dentro do próprio **Google Antigravity**, combinada com ferramentas locais gratuitas (`FFmpeg`, `HyperFrames`, `faster-whisper`, `yt-dlp`, `Earshot MCP`, `real-sfx`, bibliotecas CC0 da Openverse/Kenney e `edge-tts`). Para narrações mais expressivas com **Gemini Flash TTS (`gemini-3.8-flash-tts`)**, basta adicionar uma **chave gratuita opcional** do Google AI Studio no `.env`.

## ✨ O que você pode criar

O **FrameCraft** reúne em um único workspace tudo o que você precisa para sair de uma ideia bruta ou de uma gravação longa até um MP4 final pronto para publicação — seja para YouTube, Reels, Shorts, TikTok, aulas, tutoriais ou vídeos institucionais.

| ⚡ Fluxo Guiado no Chat | 🎨 Motion 60fps Determinístico | 🔊 Áudio `-14 LUFS` Real | 🛡️ Piso Anti-AI-Slop |
| :--- | :--- | :--- | :--- |
| Descreva o vídeo em português no Antigravity — do roteiro ao MP4 final, sem precisar de Premiere ou After Effects. | Composições `16:9` e `9:16` em 1080p 60fps com física de molas analítica (*springs*) e prévia interativa. | Voz nivelada, *ducking* automático, biblioteca CC0 sincronizada por frame e foley sob medida via Earshot MCP. | Contraste WCAG AA, texto mínimo `26px`, máximo `2.0s` de tela parada e conferência visual antes do render. |

### Dois fluxos principais

- **Cenário A — Vídeo do zero:** a partir de um briefing ou roteiro, gere narração, cenas animadas em 60fps, trilha/SFX sincronizados e legendas prontas.
- **Cenário B — Edição de gravação própria:** entregue gravações de câmera, tela ou microfone e deixe o fluxo fazer transcrição palavra por palavra, remoção de silêncios e erros de fala, reenquadramento vertical, zooms, motion graphics e mixagem final.

---

## 🔄 Fluxo de Produção

```mermaid
flowchart LR
    A["📥 Entrada<br/>Briefing · raw/ · assets/<br/>references/ (yt-dlp)"] --> B["🧠 Orquestração<br/>Google Antigravity<br/>video-editor-method · antialgorithm<br/>watch · rea-video"]
    B --> C["✂️ Decupagem, Beats & Voz<br/>faster-whisper · librosa · FFmpeg<br/>Gemini TTS / edge-tts"]
    B --> D["🎞️ Motion 60fps & Math<br/>HyperFrames · motionmaxxing<br/>PromptMotion · Manim · Three.js"]
    C --> E["🔊 Mixagem -14 LUFS<br/>real-sfx · real-sound · sfx/ CC0<br/>Earshot MCP"]
    D --> E
    E --> F["🚀 Entrega Final<br/>projects/&lt;nome&gt;/renders/<br/>MP4 1080p 60fps + SRT"]
```

---

## 🧩 Arquitetura da Stack

| Camada | Ferramentas & Skills | Papel no fluxo |
| :--- | :--- | :--- |
| **🧠 Orquestração & Edição** | **Google Antigravity** · `.agent/skills/video-editor-method` · `reference-library` · `antialgorithm` · `reanimate` · `rough-cut` · `storyboard` · `rea-video` · `watch` · **`yt-dlp`** | Conduz o vídeo em português no chat, evita clichês criativos (`antialgorithm`), acumula repertório (`motion-playbook.md`), clona movimentos quadro a quadro (`reanimate`) e decupa gravações. |
| **🎞️ Motion, Estilos & Matemática 60fps** | **HyperFrames** (`npx hyperframes`) · **`motionmaxxing`** · **`motion-design-skill`** (LottieFiles) · **`huashu-art-motion`** · **PromptMotion** (5 skills) · **`Manim`** (`manim-inserts`) · `threejs-*` · `shot-director` / `still-to-film` | Renderiza composições 1080p (`16:9` ou `9:16`) a 60fps determinísticos com curvas medidas profissionalmente, 7 princípios anti-robô, estilos artísticos/Vox/Kurzgesagt, 3D leve e cenas matemáticas estilo 3Blue1Brown. |
| **✂️ Transcrição, Cortes & Beats** | **FFmpeg / FFprobe** · **`faster-whisper`** · **`librosa`** (`scripts/detect_beats.py`) · `scripts/transcribe.py`, `audit_cuts.py`, `apply_cuts.py`, `reframe.py`, `check_parado.py` | Transcreve fala em PT-BR palavra por palavra, remove silêncios/gaguejos, detecta BPM/batidas da música e aplica cortes sincronizados no ritmo. |
| **🎙️ Narração por IA** | **`scripts/narrate.py`** — **Gemini Flash TTS (`gemini-3.8-flash-tts`)** (padrão via chave gratuita `.env`) + **fallback `edge-tts`** (sem API key, PT-BR + `.srt`) | Gera narrações expressivas em português brasileiro ou trabalha diretamente com voz humana real em `raw/`. |
| **🔊 Efeitos Sonoros (SFX)** | **`scripts/fetch_sfx.py`** (Openverse Freesound CC0 + Kenney.nl CC0) · **`real-sfx`** (`from_hyperframes.py` + `mix.py`) · **`real-sound`** · **Earshot MCP** (`earshot mcp`) | Sincroniza efeitos sonoros reais quadro a quadro nas transições, cria foley/UI e sound design completo via MCP e normaliza em `-14 LUFS`. |

---

## 🚀 Início Rápido

### Windows (PowerShell 5.1+)

```powershell
# 1. Instale os pré-requisitos (se ainda não tiver) e reabra o terminal:
winget install -e --id Git.Git OpenJS.NodeJS.LTS Gyan.FFmpeg astral-sh.uv

# 2. Clone o repositório e entre na pasta:
git clone https://github.com/JpSeveroo/framecraft.git
cd framecraft

# 3. Rode o instalador completo (cria .venv, instala skills + yt-dlp, baixa SFX CC0 e configura MCP Earshot):
.\scripts\setup.ps1

# 4. Reinicie o Google Antigravity, abra esta pasta como workspace e comece a conversar no chat!
```

### macOS / Linux

```bash
# 1. Garanta git, node/npx, ffmpeg/ffprobe e uv instalados, clone o repo e rode o setup completo:
git clone https://github.com/JpSeveroo/framecraft.git
cd framecraft
chmod +x scripts/setup.sh
./scripts/setup.sh
```

> [!IMPORTANT]
> **Personalize para a sua marca antes do primeiro vídeo:** edite [`brand/channel-style.md`](brand/channel-style.md) com suas cores, fontes e tom de voz, adicione seus logos em `brand/logos/` e (se quiser usar **Gemini Flash TTS — `gemini-3.8-flash-tts`**) cole sua chave gratuita do Google AI Studio no `.env`.

---

## 📥 Biblioteca Viva de Referências (`references/` + `yt-dlp`)

Você pode acumular vídeos de referência para o FrameCraft **ir aprendendo** seu estilo — com **1 pasta por estilo** dentro de `references/` (ex.: `references/musicas/`, `references/explicativos/`):

1. **Adicione vídeos na pasta do estilo:** arraste `.mp4`/`.mov`/`.webm` direto para `references/<estilo>/` ou baixe por URL com o helper local:
   ```powershell
   # Baixar referência direto para a pasta do estilo (ex.: references/musicas/):
   .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL_DO_VIDEO>" --style musicas

   # Conferir pendências de estudo por estilo:
   .\.venv\Scripts\python.exe scripts/ref_library.py status
   ```
2. **Peça no chat para estudar:** diga *"estuda os vídeos em `references/musicas/` e atualiza o `playbook.md` da pasta"*. O agente consolida os padrões aprovados em `references/<estilo>/playbook.md` (além das regras gerais em [`references/motion-playbook.md`](references/motion-playbook.md)), carregados automaticamente nos próximos vídeos daquele estilo.

Para baixar uma referência pontual apenas para um projeto (ou um trecho específico para `raw/`):

```powershell
# Referência pontual em um projeto específico:
.\.venv\Scripts\yt-dlp.exe -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/references/%(title)s.%(ext)s" "<URL_DO_YOUTUBE>"

# Baixar apenas um trecho específico para raw/ quando necessário (ex.: de 00:30 até 01:05):
.\.venv\Scripts\yt-dlp.exe --download-sections "*00:30-01:05" -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/raw/trecho_%(section_start)s.%(ext)s" "<URL_DO_YOUTUBE>"
```

> [!WARNING]
> **Direitos autorais:** vídeos baixados em `references/` (ou `projects/<nome>/references/`) servem exclusivamente para **análise de estilo, ritmo e edição** pelas skills `watch`, `rea-video` e `reference-library` (os arquivos de vídeo ficam fora do Git via `.gitignore`, enquanto o `playbook.md` de cada estilo e o `motion-playbook.md` ficam versionados). Qualquer trecho reutilizado em vídeos públicos deve possuir **licença compatível** (ex.: Creative Commons) ou **autorização expressa** do autor.

---

## 📂 Mapa de Pastas

<details open>
<summary><strong>Ver estrutura completa do repositório</strong></summary>

```text
framecraft/
├── README.md                              # Visão geral e início rápido
├── .env.example                           # Modelo de configuração da GEMINI_API_KEY gratuita (versionado)
├── .env                                   # Sua chave local (ignorado no Git)
├── .gitignore                             # Mantém mídia pesada, .env, .venv, sfx, references e skills externas fora do Git
├── skills-lock.json                       # Lockfile de skills base restauradas via npx skills
│
├── brand/                                 # Identidade visual e regras editoriais do seu canal/marca
│   ├── channel-style.md                   # Template de cores, tipografia, tom de voz e formatos
│   ├── piso.md                            # Piso fixo de qualidade anti-AI-slop (60fps, -14 LUFS, WCAG AA)
│   └── logos/                             # Logos do projeto ou canal (.svg / .png)
│
├── docs/                                  # Manuais passo a passo de instalação e produção
│   ├── 01-instalacao.md                   # Instalação do zero no Windows
│   ├── 02-video-do-zero.md                # Cenário A: criar vídeo 100% do zero
│   ├── 03-editar-gravacao.md              # Cenário B: editar gravação própria (câmera/tela)
│   ├── 04-narracao-e-sfx.md               # Narração (Gemini TTS / edge-tts / voz real) + SFX + Earshot
│   ├── 05-prompts-prontos.md              # Prompts prontos copiar-e-colar para o chat do Antigravity
│   └── 06-referencias-e-criatividade.md   # Biblioteca Viva de Referências, análise por IA e antialgorithm
│
├── references/                            # Biblioteca Viva de Referências (1 pasta por estilo; playbooks no Git, vídeos ignorados)
│   ├── README.md                          # Como alimentar e estudar referências por estilo
│   ├── motion-playbook.md                 # Memória geral de padrões de motion, ritmo e SFX
│   └── musicas/                           # Exemplo de pasta de estilo (vídeos .mp4 ignorados + playbook.md versionado)
├── templates/                             # Templates base HyperFrames (16:9 e 9:16)
├── scripts/                               # Utilitários locais (setup, narração, SFX, beats, referências, cortes, legendas)
│   ├── setup.ps1                          # Instalador reprodutível em 1 comando no Windows
│   ├── setup.sh                           # Instalador reprodutível em 1 comando no macOS/Linux
│   ├── ref_library.py                     # Gerencia references/<estilo>/ (status e download via yt-dlp)
│   ├── detect_beats.py                    # Detecta BPM, batidas e picos da música com librosa (beat-sync 60fps)
│   ├── narrate.py                         # Gemini Flash TTS (gemini-3.8-flash-tts) + fallback edge-tts (+ .srt)
│   ├── fetch_sfx.py                       # Download CC0 (Openverse Freesound + Kenney.nl)
│   └── transcribe.py / audit_cuts.py / apply_cuts.py / reframe.py / inject_captions.py / check_parado.py
│
├── .agent/skills/                         # Skills nativas do estúdio (versionadas no Git)
│   ├── video-editor-method/               # Skill principal do método de edição e motion
│   ├── reference-library/                 # Skill da Biblioteca Viva de Referências (estudo + playbook)
│   └── manim-inserts/                     # Skill de cenas matemáticas/fórmulas 60fps (Manim -> HyperFrames)
├── .agents/skills/                        # Skills externas instaladas pelo setup.ps1 (ignorado no Git)
├── sfx/                                   # Biblioteca local de SFX CC0 + catalog.json (ignorado no Git)
├── .venv/                                 # Ambiente Python gerenciado via uv (ignorado no Git)
│
└── projects/                              # Um diretório por vídeo produzido (ignorado no Git, exceto _template/)
    └── _template/                         # Modelo padrão para duplicar a cada novo vídeo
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
| ✨ | **[02 — Vídeo 100% do Zero (Cenário A)](docs/02-video-do-zero.md)** | Quando você **não tem gravação** e quer criar Reels, anúncios, divulgações ou explicativos animados a partir de um briefing/roteiro. |
| 🎥 | **[03 — Editar Gravação Própria (Cenário B)](docs/03-editar-gravacao.md)** | Quando você **já gravou câmera, tela ou cobertura** e quer decupagem automática, legendas, zooms, motions e áudio mixado. |
| 🎙️ | **[04 — Narração e Efeitos Sonoros](docs/04-narracao-e-sfx.md)** | Como configurar Gemini Flash TTS (`gemini-3.8-flash-tts`), usar `edge-tts`, voz humana real, expandir `sfx/`, usar Earshot MCP e `real-sfx`. |
| 💬 | **[05 — Biblioteca de Prompts Prontos](docs/05-prompts-prontos.md)** | Prompts prontos copiar-e-colar para mandar direto no chat do Google Antigravity. |
| 🧠 | **[06 — Referências, Análise por IA e Criatividade](docs/06-referencias-e-criatividade.md)** | Como organizar pastas de estilo em `references/`, pedir para a IA estudar vídeos e usar `antialgorithm`, `motionmaxxing`, `librosa` e `Manim`. |

---

## 🗺️ Roadmap

Itens mapeados para evolução futura *(mantidos fora da instalação padrão para preservar o setup leve e compatível com notebooks de 4 GB de VRAM)*:

- [ ] **TTS 100% offline com Kokoro-82M:** adicionar engine `--engine kokoro` em `scripts/narrate.py` para síntese local sem internet (requer pesos locais e `espeak-ng`).
- [ ] **Geração de B-rolls e cenas por IA (Fase 3 em nuvem / BYOK):**
  - `wide-trace/open-higgsfield` (BYOK via API) para geração sob demanda sem exigir GPU local de 24 GB+ VRAM.
  - ComfyUI em nuvem (ex.: RunPod) conectado por MCP para máquinas com GPU dedicada ≤ 8 GB VRAM (como notebooks RTX 3050 de 4 GB).
- [ ] **Automação de publicação:** templates de thumbnail em alta resolução (`1280×720`) e extração em lote de múltiplos cortes verticais a partir de palestras, aulas ou vídeos longos.

---

## 🤝 Créditos e Licenças

O FrameCraft combina e adapta ferramentas abertas da comunidade — respeite a licença de cada projeto ao redistribuir:

| Projeto | Licença | Papel |
| :--- | :---: | :--- |
| **[guilhermelaz/antigravity-video-editor](https://github.com/guilhermelaz/antigravity-video-editor)** | MIT | Base do método guiado de edição local no Antigravity e scripts de corte/transcrição. |
| **[mankidev/antialgorithm](https://github.com/mankidev/antialgorithm)** | MIT | Skill de direção criativa anti-clichê que evita soluções genéricas e registra variação entre projetos. |
| **[Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing)** | Open-Source | Protocolo sênior de motion design para HyperFrames + GSAP com curvas medidas e portões de qualidade. |
| **[LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill)** | Open-Source | 7 princípios clássicos de motion design para animações orgânicas sem cara de robô. |
| **[NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate)** | Open-Source | Engenharia reversa e clonagem de animações quadro a quadro em código (GSAP/CSS/WebGL). |
| **[alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion)** | Open-Source | Catálogo de estilos artísticos e gramáticas de vídeos explicativos (Vox, Kurzgesagt, editorial). |
| **[ManimCommunity/manim](https://github.com/ManimCommunity/manim)** & **[librosa](https://github.com/librosa/librosa)** | MIT / ISC | Cenas matemáticas/científicas em 60fps estilo 3Blue1Brown e detecção de BPM/batidas para sincronia musical. |
| **[HyperFrames](https://hyperframes.studio/)** | Open-Source | Motor de composição, prévia interativa, auditoria WCAG/layout e renderização 60fps. |
| **[PromptMotion](https://promptmotion.io/skills)** | CC0 / MIT / CC-BY | Skills de motion graphics 60fps (`motion-designer`, `kinetic-typography`, `launch-film`, `session-story`, `interactive-explainer`). |
| **[Clipwing / real-sfx](https://github.com/Clipwing/skills)** | MIT / CC0 | Extração de momentos do HyperFrames e mixagem frame-exact em `-14 LUFS` (+ `uisfx` CC0). |
| **[Leonxlnx / earshot](https://github.com/Leonxlnx/earshot)** | Open-Source | Geração e auditoria de efeitos sonoros sob medida via servidor MCP + skill `real-sound` de sound design. |
| **[Openverse](https://openverse.org/) & [Kenney.nl](https://kenney.nl/assets)** | CC0 1.0 | Efeitos sonoros reais livres para uso comercial e educacional sem atribuição obrigatória. |
| **FFmpeg · `faster-whisper` · `yt-dlp` · `edge-tts` · `google-genai`** | Open-Source | Processamento de mídia, transcrição local, download de referências (`yt-dlp`, Unlicense) e síntese de voz. |

---

<div align="center">
  <sub><strong>FrameCraft</strong> — Distribuído sob a licença <a href="LICENSE">MIT</a>.</sub>
</div>
