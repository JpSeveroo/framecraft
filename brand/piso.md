# Piso de Qualidade (Anti-AI-Slop)

Regras técnicas e editoriais fixas que todo vídeo da **LADES** (Liga Acadêmica de Desenvolvimento e Engenharia de Software) deve respeitar — independente da identidade visual preenchida em `brand/channel-style.md`.

1. **Zero erro no HyperFrames:** `npx hyperframes check --json` deve passar com **0 erros** antes do render final. Use apenas fontes com `@font-face` declarado ou pilhas seguras (`system-ui` e `ui-monospace, monospace`) e marque elementos decorativos de fundo com `data-layout-allow-overflow`.
2. **Legibilidade e contraste WCAG AA:** texto mínimo de `26px` em 1080p; contraste validado pelo pass do HyperFrames; conteúdo principal dentro de `90%` (*action-safe*) e textos/legendas dentro de `80%` (*title-safe*) — nunca colidir com botões/barras do player (YouTube, Reels, Shorts, TikTok).
3. **100% determinístico a 60fps:** toda animação computada como função pura do tempo `f(t)` com física de mola analítica (*springs*); sem `Math.random()`, `Date.now()`, `repeat: -1` solto ou acúmulo de *frame-delta*.
4. **Sem "legenda de IA" (Anti-Slop):**
   - Nada de caixinhas genéricas com *eyebrow/kicker* redundante ("PASSO 1 · INTRODUÇÃO"), subtítulo repetindo o que a narração já falou ou pilha de chips decorativos.
   - Ação que uma gravação de tela já mostra (clicar, abrir menu, digitar) vira **zoom real na tela**, nunca texto por cima.
   - Texto na tela só existe para reforçar o que a imagem **não** diz sozinha (frase-chave, dado/data/local, cartão de capítulo curto de `2.0–2.5s`).
5. **Enquadramento real de zoom e câmera:** zooms mostram gatilho + resultado sem borda vazia fora do 16:9/9:16; câmera separada em bolha circular usa recorte aberto (`circle(520px at 50% 50%)` em 1080p) mostrando cabeça + ombros com respiro natural.
6. **Produto/interface real intacta:** quando o vídeo mostrar um software, site ou material real da LADES, exibir o material real em `assets/` (sem redesenhar em card fictício).
7. **Ritmo vivo (Regra dos 2 segundos em motions):** nenhuma cena/motion fica congelada por mais de `2.0s` — validar com `.\.venv\Scripts\python.exe scripts/check_parado.py <video.mp4>`.
8. **Conferência visual obrigatória:** gerar snapshots / contact sheet dos momentos-chave e inspecionar visualmente antes do render/entrega final.
9. **Decupagem auditada (para gravações próprias):** passar `cuts.json` por `scripts/audit_cuts.py` para remover gaguejos, regravações e silêncios residuais ≥ `0.38s` (`--auto-trim-silences --max-silence 0.38 --pad 0.09`).
10. **Padrão de áudio e SFX:**
    - Mixagem final nivelada em **`-14 LUFS`** com *true peak* ≤ `-1.0 dBTP` (sem clipping).
    - Trilha sonora (quando houver) sempre com *ducking* automático sob a voz.
    - Preferir efeitos sonoros reais CC0 de `sfx/` sincronizados com `real-sfx` (`from_hyperframes.py` + `mix.py`).
    - Ao gerar efeitos sob medida pelo **Earshot MCP** (`make`), usar estritamente um dos **9 temas válidos**: `soft`, `glass`, `wood`, `felt`, `tine`, `metal`, `electric`, `digital`, `retro` (temas fora dessa lista, como `"studio"`, retornam erro de validação).
