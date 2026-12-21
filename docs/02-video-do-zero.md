# 02 — Cenário A: Criar um Vídeo 100% do Zero

Use este fluxo quando você **não gravou câmera nem tela** e quer criar um vídeo inteiro (Reels/Shorts, divulgação de evento, explicativo técnico ou institucional) a partir de um briefing, roteiro, imagens ou slides.

---

## Onde o trabalho acontece?

> **IMPORTANTE:** todo o processo é comandado **diretamente no chat do Google Antigravity** com a pasta deste repositório aberta como workspace.
> Você **não precisa** abrir Premiere, CapCut, After Effects nem Midjourney: o Antigravity escreve o roteiro, gera a narração, anima em 1080p 60fps no HyperFrames, sincroniza os efeitos sonoros reais e entrega o MP4 pronto.

---

## Passo 1 — Crie a pasta do projeto duplicando `_template`

Copie `projects/_template/` para um novo nome sem espaços nem acentos (ex.: `projects/divulgacao-semana-tech/`):

```powershell
Copy-Item -Recurse projects\_template projects\divulgacao-semana-tech
```

Sua pasta ficará organizada assim:

```text
projects/divulgacao-semana-tech/
├── raw/          # (Fica vazia no Cenário A, a menos que você grave uma voz humana real)
├── assets/       # Coloque aqui imagens, fotos, prints, slides, gráficos, logo extra ou música
├── references/   # Coloque aqui 1 vídeo ou print de um estilo/ritmo que você quer imitar (opcional)
├── work/         # O Antigravity salva aqui roteiro, storyboard, cues e snapshots
└── renders/      # O Antigravity salva aqui o vídeo final (.mp4) e legendas (.srt)
```

---

## Passo 2 — Separe os materiais nas pastas certas

- **Briefing / roteiro:** você pode digitar direto no chat do Antigravity **ou** salvar um arquivo `projects/<nome>/work/briefing.md` com tema, datas, local, público e objetivo.
- **Imagens, prints, slides ou fotos do evento:** salve em `projects/<nome>/assets/`.
- **Referência de estilo ou ritmo (opcional):** salve um vídeo curto ou print em `projects/<nome>/references/` (para referência pontual deste vídeo) **ou** na pasta do estilo dentro da Biblioteca Viva em `references/<estilo>/` (ex.: `references/musicas/`) para o FrameCraft aprender de forma permanente no `playbook.md` daquele estilo (veja o guia completo em [06 — Referências, Análise por IA e Criatividade](06-referencias-e-criatividade.md)). Você pode baixar um vídeo de referência do YouTube diretamente com o `yt-dlp` da `.venv`:
  ```powershell
  # Vídeo completo como referência de estilo/ritmo (para análise com watch / rea-video):
  .\.venv\Scripts\yt-dlp.exe -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/references/%(title)s.%(ext)s" "<URL_DO_YOUTUBE>"

  # Trecho específico em raw/ quando precisar de um clipe com licença/autorização:
  .\.venv\Scripts\yt-dlp.exe --download-sections "*00:15-00:45" -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/raw/trecho_%(section_start)s.%(ext)s" "<URL_DO_YOUTUBE>"
  ```
  > **Direitos autorais:** vídeos baixados em `references/` servem apenas para análise de estilo e ritmo pelas skills `watch` e `rea-video`. Qualquer trecho reutilizado em vídeos públicos deve ter licença compatível (ex.: Creative Commons) ou autorização.
- **Logos da sua marca/canal:** ficam centralizados em `brand/logos/` e são reutilizados em todos os projetos.

---

## Passo 3 — Mande o prompt no chat do Google Antigravity

Abra o chat do **Google Antigravity** (com este workspace aberto) e peça em português normal — você pode pegar um modelo pronto em [05 — Prompts Prontos](05-prompts-prontos.md).

Exemplo rápido:

> *"Vamos criar um Reels vertical (9:16, 35 segundos, 1080p 60fps) do zero no projeto `projects/divulgacao-semana-tech/` divulgando nossa Semana de Tecnologia nos dias 12 a 14 de maio. Use a identidade em `brand/channel-style.md` e as fotos que coloquei em `assets/`. Quero narração energética em PT-BR, motion graphics limpos com física de molas e SFX reais nas transições. Antes de renderizar, me mostre o roteiro e o storyboard para eu aprovar."*

---

## Passo 4 — Escolha da narração

Quando o vídeo tiver narração falada, o Antigravity verifica o `.env`:
1. **Gemini Flash TTS (`gemini-3.8-flash-tts`, padrão):** se `GEMINI_API_KEY` estiver preenchida no `.env`, gera voz expressiva em PT-BR com controle de tom/ritmo (`--style`).
2. **Se o `.env` estiver sem chave:** o Antigravity vai te avisar claramente e oferecer duas opções imediatas:
   - Colar sua chave gratuita do Google AI Studio no `.env`, **ou**
   - Usar o fallback gratuito sem chave **`edge-tts`** (`--engine edge`, vozes neurais PT-BR + `.srt` automático).
3. **Voz humana real (opcional):** se preferir narrar no celular/microfone, salve o áudio em `projects/<nome>/raw/voz.wav` (ou `.mp3`) e avise no chat.

Mais detalhes em [04 — Narração e Efeitos Sonoros](04-narracao-e-sfx.md).

---

## Passo 5 — Aprovação do roteiro, storyboard e prévia no HyperFrames

1. **Roteiro e Storyboard:** o Antigravity propõe a sequência cena a cena (duração, texto na tela, assets usados e entrada de SFX). Peça qualquer mudança de texto ou ritmo antes de animar.
2. **Montagem 60fps:** o agente constrói a composição em HyperFrames aplicando as regras do PromptMotion (`motion-designer` / `kinetic-typography`), valida com `hyperframes check` (0 erros, contraste WCAG AA) e gera uma folha de contato visual para conferência.
3. **Prévia interativa:** você assiste à prévia no HyperFrames e pede ajustes finos no chat (ex.: *"troca a cor do card 2"*, *"deixa a cena final 1 segundo mais longa"*, *"aumenta o tamanho da data"*).

---

## Passo 6 — Mixagem de SFX e render final

Quando você aprovar a prévia e disser **"pode finalizar"**:
- O Antigravity renderiza o vídeo em **1080p 60fps** (`npx hyperframes render`).
- Extrai os timestamps exatos das transições (`from_hyperframes.py`), combina efeitos reais de `sfx/` + sons sob medida do **Earshot MCP**, faz a mixagem normalizada em **`-14 LUFS`** (`mix.py`) e valida o ritmo (`check_parado.py`).
- Entrega o arquivo pronto em **`projects/<nome>/renders/<nome>_final.mp4`** (e o `.srt`, se solicitado).
