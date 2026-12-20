---
name: manim-inserts
description: Cria cenas matemáticas, fórmulas, gráficos, vetores, algoritmos e explicações estilo 3Blue1Brown com Manim Community Edition (Python na .venv) e integra os clipes 1080p 60fps diretamente no HyperFrames dentro do FrameCraft. Use quando o vídeo pedir animações matemáticas, equações, funções, matrizes, grafos, redes neurais didáticas ou geometria animada de alta precisão.
---

# Manim Inserts no FrameCraft (1080p 60fps + HyperFrames)

Use **Manim Community Edition** (`.venv\Scripts\manim.exe`) como gerador de cenas matemáticas/científicas de precisão para compor dentro da timeline principal do **HyperFrames** (como `<video>` em `projects/<nome>/assets/`).

## Quando usar Manim vs. HyperFrames puro
- **Use Manim** para: equações e transformações algébricas, funções em `Axes` / `NumberPlane`, vetores e transformações lineares, derivadas/integrais visuais, grafos/árvores/algoritmos passo a passo, redes neurais e provas geométricas estilo 3Blue1Brown.
- **Use HyperFrames + PromptMotion / Three.js** para: tipografia cinética, cards de UI, títulos, capítulos, edição de fala, Reels comerciais e 3D leve interativo.

## Regra Crítica no Windows: LaTeX opcional
Antes de usar `MathTex(...)` ou `Tex(...)`, verifique se `latex` existe no sistema (`Get-Command latex -ErrorAction SilentlyContinue`):
- **Se `latex` NÃO estiver instalado:** use `Text(...)`, `MarkupText(...)`, `Code(...)`, `DecimalNumber(...)`, `Axes(...)`, `NumberPlane(...)`, `Graph(...)` e símbolos matemáticos Unicode limpos (`∑`, `∫`, `π`, `α`, `β`, `→`, `≈`, `≤`, `≥`, `²`, `√`, `∞`). Tudo renderiza em 60fps nativo sem precisar instalar MiKTeX!
- **Se o usuário precisar de equações LaTeX complexas (frações aninhadas, matrizes com `MathTex`):** avise em português simples que basta instalar o MiKTeX gratuitamente (`winget install -e --id MiKTeX.MiKTeX`) e reiniciar o terminal.

## Padrão de Renderização para o FrameCraft

1. **Salve o roteiro da cena** em `projects/<nome>/work/manim_<cena>.py`.
2. **Alinhe o visual à marca:** leia `brand/channel-style.md` e defina `self.camera.background_color` igual ao fundo do vídeo (`#09090b` por padrão) e cores de destaque coerentes (`--brand-accent`).
3. **Respeite a zona segura e legibilidade (`brand/piso.md`):**
   - Evite texto microscópico; prefira `font_size >= 36` em `1920x1080`.
   - Deixe margem de respiro nas bordas (`buff >= 0.6`), especialmente em `9:16`.
4. **Renderize sempre com `--media_dir` dentro de `projects/<nome>/work/manim_media`** (nunca suje a raiz do repositório com pasta `media/`) e copie o MP4 final para `projects/<nome>/assets/`:

### Comando para `16:9` (1920×1080 · 60fps)
```powershell
.\.venv\Scripts\manim.exe render -r 1920,1080 --fps 60 --format mp4 `
  --media_dir projects/<nome>/work/manim_media `
  -o manim_<cena>.mp4 `
  projects/<nome>/work/manim_<cena>.py MinhaCena
```

### Comando para `9:16` (1080×1920 · 60fps — Reels/Shorts)
No arquivo Python da cena, configure o frame vertical antes da classe:
```python
from manim import *
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 60
```
E renderize com:
```powershell
.\.venv\Scripts\manim.exe render --format mp4 `
  --media_dir projects/<nome>/work/manim_media `
  -o manim_<cena>.mp4 `
  projects/<nome>/work/manim_<cena>.py MinhaCena
```

### Fundo transparente (opcional, para sobrepor no HyperFrames)
Quando quiser colocar a animação matemática **por cima** de outro fundo no HyperFrames, renderize em WebM com canal alfa (`-t --format webm`):
```powershell
.\.venv\Scripts\manim.exe render -t -r 1920,1080 --fps 60 --format webm `
  --media_dir projects/<nome>/work/manim_media `
  -o manim_<cena>.webm `
  projects/<nome>/work/manim_<cena>.py MinhaCena
```

5. **Integre no HyperFrames:** copie o arquivo gerado para `projects/<nome>/assets/` e inclua como `<video>` sincronizado na timeline (com SFX reais via `real-sfx` / Earshot MCP e conferência visual por snapshot).
