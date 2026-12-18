# 03 — Cenário B: Editar um Vídeo a partir de Gravação Própria

Use este fluxo quando você **já gravou um vídeo** — aula/tutorial de tela, talking head, entrevista, palestra, cobertura de evento da LADES ou vlog — e quer limpar erros de fala, adicionar legendas, zooms reais, motion graphics e mixagem profissional no **Google Antigravity**.

---

## Passo 1 — Duplique o template do projeto

Crie uma pasta nova a partir de `projects/_template/` (ex.: `projects/aula-git-calouros/`):

```powershell
Copy-Item -Recurse projects\_template projects\aula-git-calouros
```

---

## Passo 2 — Organize os arquivos nas pastas certas

| Pasta | O que colocar aqui | Exemplos |
| :--- | :--- | :--- |
| **`projects/<nome>/raw/`** | Seus arquivos brutos originais (nunca são sobrescritos) | `video.mp4`, ou câmera e tela separadas (`screen.mp4` + `cam.mp4`), ou áudio gravado em microfone externo (`mic.wav`) |
| **`projects/<nome>/assets/`** | Materiais de apoio que entram durante a edição | B-rolls, fotos do evento, slides, prints de código, gráficos, música de fundo (`.mp3` / `.wav`) |
| **`projects/<nome>/references/`** | Referência visual ou de ritmo (opcional) | 1 vídeo ou print de um canal/perfil cujo estilo você quer seguir |
| **`projects/<nome>/work/`** | *(Gerado pelo Antigravity)* | Transcrição, lista de cortes (`cuts.json`), vídeo cortado base, cue sheets e snapshots |
| **`projects/<nome>/renders/`** | *(Gerado pelo Antigravity)* | Vídeo final pronto (`.mp4`) e arquivo de legendas (`.srt`) |

> **Dica para aulas/tutoriais:** se você gravar a tela e a webcam em arquivos separados (`raw/screen.mp4` e `raw/cam.mp4` no OBS ou OpenScreen), o Antigravity consegue abrir e fechar com você em **tela cheia** e alternar automaticamente para a **bolha circular aberta** durante as demonstrações.
>
> **Baixando referências ou trechos licenciados com `yt-dlp`:** para estudar o estilo/ritmo de um vídeo do YouTube, baixe para `projects/<nome>/references/` (ou `references/`):
> ```powershell
> .\.venv\Scripts\yt-dlp.exe -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/references/%(title)s.%(ext)s" "<URL_DO_YOUTUBE>"
> ```
> Se precisar baixar apenas um trecho específico para `projects/<nome>/raw/`, use `--download-sections "*MM:SS-MM:SS"` (ex.: `.\.venv\Scripts\yt-dlp.exe --download-sections "*01:10-01:40" -f "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o "projects/<nome>/raw/clipe.%(ext)s" "<URL>"`).
> **Direitos autorais:** vídeos em `references/` servem apenas para análise pelas skills `watch`/`rea-video`; qualquer trecho reutilizado em vídeos públicos da LADES precisa ter licença compatível (ex.: Creative Commons) ou autorização.

---

## Passo 3 — Mande o pedido no chat do Google Antigravity

Com este workspace aberto no **Google Antigravity**, descreva no chat o que está em `raw/` e qual é o objetivo (veja modelos prontos em [05 — Prompts Prontos](05-prompts-prontos.md)).

Exemplo:

> *"Vamos editar a gravação em `projects/aula-git-calouros/raw/screen.mp4` e `cam.mp4`. É uma aula 16:9 para o YouTube da LADES usando `brand/channel-style.md`. Tira pausas mortas, erros de fala e regravações, cria capítulos curtos, aplica zooms reais nos momentos de terminal, coloca B-rolls de `assets/` onde fizer sentido e gera o arquivo de legenda `.srt`. Me mostra o plano de cortes antes de montar a prévia."*

---

## Passo 4 — Transcrição automática e revisão de *rough cut*

Nos bastidores, o Antigravity executa o pipeline local (100% offline e gratuito):
1. **Transcrição palavra por palavra:** usa `faster-whisper` (`scripts/transcribe.py --language pt`) direto na `.venv` local.
2. **Auditoria de cortes (*rough cut*):** identifica e marca automaticamente *false starts*, gaguejos, frases repetidas (mantendo sempre o último take limpo) e silêncios mortos (`>= 0.38s` em vídeos 16:9 ou `>= 0.30s` em Reels/Shorts 9:16) com `scripts/audit_cuts.py`.
3. **Aprovação do plano:** o agente te apresenta em português quanto tempo foi enxugado e o plano de capítulos/motions/zooms antes de seguir.
4. **Cortes sincronizados:** aplica os cortes com `scripts/apply_cuts.py` (se houver câmera e tela separadas, aplica exatamente o mesmo mapa de cortes nas duas para nunca perder sincronia) e nivela a voz em **`-14 LUFS`** com limpeza leve de graves (`highpass=80Hz`).

---

## Passo 5 — Legendas, zooms reais e motion graphics

Com a base limpa pronta, o Antigravity monta a composição no **HyperFrames**:
- **Zooms reais:** mede as coordenadas exatas em quadros reais para dar zoom mostrando o clique + resultado juntos, sem cortar bordas.
- **Motion graphics 60fps:** adiciona cartões de capítulo (`2.0–2.5s`), comparativos, gráficos ou tipografia cinética apenas onde a imagem sozinha não mostra a ideia (respeitando o piso anti-AI-slop de [brand/piso.md](../brand/piso.md)).
- **Legendas:**
  - Para **16:9 (YouTube/aulas):** gera arquivo `.srt` limpo em `renders/` (ou na tela se você pedir).
  - Para **9:16 (Reels/Shorts/TikTok):** pode extrair cortes verticais do vídeo longo (`scripts/reframe.py`) e injetar legendas dinâmicas na área segura (`scripts/inject_captions.py`).

---

## Passo 6 — Mixagem com *ducking* automático, prévia e exportação

1. **Áudio equilibrado:** a voz humana fica sempre em primeiro plano (`-14 LUFS`). Se você pedir música de fundo (colocada em `assets/`), o HyperFrames/FFmpeg aplica ***ducking* automático** para abaixar a trilha sempre que alguém falar. Efeitos sonoros reais (`sfx/` + `real-sfx` + Earshot MCP) entram de forma sutil apenas nos capítulos e transições importantes.
2. **Prévia interativa:** o Antigravity abre a prévia no HyperFrames para você assistir e pedir ajustes pontuais no chat (*"tira o zoom em 01:40"*, *"abaixa mais a música"*, *"corrige o nome no capítulo 2"*).
3. **Exportação final:** após o seu OK, o arquivo final é salvo em **`projects/<nome>/renders/<nome>_final.mp4`** junto com o `.srt`.
