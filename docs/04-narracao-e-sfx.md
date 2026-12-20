# 04 — Guia de Narração e Efeitos Sonoros (Áudio Completo)

Este estúdio combina **3 caminhos de narração** (todos gratuitos) e **3 camadas de efeitos sonoros reais** sincronizados quadro a quadro.

---

## Parte 1 — Narração (Voz)

### Opção 1 (Padrão): Gemini Flash TTS (`gemini-3.8-flash-tts`, via `.env` gratuito)
Oferece a narração mais natural e expressiva, aceitando instruções de tom, emoção e ritmo (`--style`).

1. Gere uma chave gratuita em **https://aistudio.google.com/** (*Get API key* → *Create API key*).
2. Abra o arquivo `.env` na raiz do repositório e cole sua chave:
   ```env
   GEMINI_API_KEY=AIza...
   ```
3. Uso pelo terminal (ou peça diretamente no chat do Antigravity):
   ```powershell
   .\.venv\Scripts\python.exe scripts/narrate.py `
     --text "Fala pessoal! Estão abertas as inscrições para o nosso hackathon." `
     --out projects/meu-video/assets/voz.wav `
     --engine gemini `
     --style "Fale em português brasileiro com energia de apresentação, claro e envolvente."
   ```

> **O que acontece se o `.env` estiver sem chave?**
> Ao rodar `--engine gemini` sem `GEMINI_API_KEY`, o `scripts/narrate.py` **não quebra com erro técnico**: ele encerra com o aviso claro `[ACTION_REQUIRED] GEMINI_API_KEY não configurada no .env` e o Google Antigravity pede para você colar a chave no `.env` ou confirma se você prefere seguir com o fallback `edge-tts`.

---

### Opção 2 (Fallback gratuito sem API key): `edge-tts`
Funciona imediatamente sem criar conta nem chave, com vozes neurais em PT-BR e geração opcional de legenda `.srt` sincronizada:

```powershell
.\.venv\Scripts\python.exe scripts/narrate.py `
  --text "Bem-vindos ao canal! Hoje vamos ver como montar vídeos incríveis." `
  --out projects/meu-video/assets/voz.mp3 `
  --engine edge `
  --voice pt-BR-AntonioNeural `
  --srt projects/meu-video/work/voz.srt
```

**Vozes PT-BR recomendadas no `edge-tts`:**
- `pt-BR-AntonioNeural` (masculina, clara — padrão)
- `pt-BR-FranciscaNeural` (feminina, natural)
- `pt-BR-ThalitaMultilingualNeural` (feminina, moderna)

> **Modo automático (`--engine auto`):** tenta **Gemini Flash TTS (`gemini-3.8-flash-tts`)** primeiro; se a chave estiver vazia ou ocorrer limite de cota/API, faz **fallback automático para `edge-tts`** e informa no log qual engine foi usada.

---

### Opção 3: Voz humana gravada por você
Se preferir gravar no microfone ou celular:
1. Salve o áudio em `projects/<nome>/raw/voz.wav` (ou `.mp3` / `.m4a`).
2. Avise no chat do Antigravity: *"Use a narração humana que coloquei em `projects/<nome>/raw/voz.wav`, limpa as pausas e sincroniza as cenas pela fala."*
3. O agente transcreve com `faster-whisper`, limpa erros/silêncios, nivela em **`-14 LUFS`** e encaixa os motions no ritmo da fala real.

---

## Parte 2 — Efeitos Sonoros Reais (SFX)

### 1. Biblioteca local CC0 (`sfx/`) via `scripts/fetch_sfx.py`
O setup já baixa o pacote starter CC0 (Openverse Freesound + pacotes oficiais **Impact Sounds** e **Interface Sounds** do Kenney.nl) com catálogo em `sfx/catalog.json` (todos livres para uso comercial e acadêmico, licença **CC0**).

Precisa de mais efeitos para um tema específico (ex.: digitação, moeda, sino, aplauso)? Baixe sob demanda e reindexe:

```powershell
# Baixar 4 efeitos CC0 para uma subpasta de sfx/:
.\.venv\Scripts\python.exe scripts/fetch_sfx.py --query "applause" --limit 4 --category crowd

# Rebaixar/completar o pacote starter (idempotente — pula o que já existe):
.\.venv\Scripts\python.exe scripts/fetch_sfx.py --pack starter

# Atualizar o índice da real-sfx para ela enxergar os novos arquivos:
.\.venv\Scripts\python.exe .\.agents\skills\real-sfx\scripts\build_index.py
```

---

### 2. Efeitos sob medida via servidor MCP **Earshot**
Quando você precisa de um som específico que não está na pasta `sfx/` (ex.: um clique de vidro para um card final, passos em cascalho, *thump* seco de logo), basta pedir no chat do Antigravity — o agente chama a ferramenta MCP `earshot.make` (ou `earshot.build`) e salva o `.wav` em `projects/<nome>/assets/`.

> **Atenção aos temas válidos do Earshot MCP (`theme`):**
> O parâmetro `theme` aceita **estritamente** um destes 9 valores:
> `soft` · `glass` · `wood` · `felt` · `tine` · `metal` · `electric` · `digital` · `retro`
> *(Passar qualquer outro nome, como `"studio"`, retorna erro de validação.)*

---

### 3. Sincronização quadro a quadro e mixagem (`real-sfx`)
A skill `real-sfx` lê diretamente os timestamps da sua composição HyperFrames e mixa tudo com precisão de frame:

1. **Extrair momentos exatos do HyperFrames:**
   ```powershell
   .\.venv\Scripts\python.exe .\.agents\skills\real-sfx\scripts\from_hyperframes.py `
     projects/meu-video/index.html `
     --video projects/meu-video/renders/base.mp4 `
     --out projects/meu-video/work/moments.json
   ```
2. **Mixar no vídeo final (normalizado em `-14 LUFS`, true peak ≤ `-1 dBTP`):**
   ```powershell
   .\.venv\Scripts\python.exe .\.agents\skills\real-sfx\scripts\mix.py `
     projects/meu-video/work/cues.json `
     --out projects/meu-video/renders/meu_video_final.mp4 `
     --target-lufs -14
   ```
   *(Use `--voice-safe` quando houver narração ou fala no vídeo para abaixar automaticamente os SFX durante a voz.)*

---

## Parte 3 — Sincronia na Batida da Música (`librosa` + `scripts/detect_beats.py`)

Quando o vídeo tiver trilha sonora em `projects/<nome>/assets/trilha.mp3` (ou `.wav`), o FrameCraft detecta automaticamente o **BPM**, os timestamps exatos de **cada batida (`beats_s` / `beat_frames`)**, os **compassos (`downbeats_s`)** e os **picos fortes (`strong_onsets_s`)** para travar cortes, zooms e entradas de texto no ritmo exato da música:

```powershell
.\.venv\Scripts\python.exe scripts/detect_beats.py `
  projects/meu-video/assets/trilha.mp3 `
  -o projects/meu-video/work/beats.json `
  --fps 60
```

No chat do Antigravity, basta dizer: *"Detecta as batidas da música em `assets/trilha.mp3` e sincroniza as transições e entradas de texto no beat."*

---

## Roadmap de Áudio (Melhoria Futura)
- **Kokoro-82M (TTS 100% offline):** planejado para uma futura atualização do `scripts/narrate.py` (`--engine kokoro`), permitindo sintetizar vozes localmente sem acesso à internet. Atualmente não é instalado pelo `setup.ps1` para manter o ambiente leve.
