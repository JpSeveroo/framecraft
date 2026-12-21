# 🎵 Playbook de Referências: `musicas`

> **Estilo:** lyric videos, edits musicais, tipografia cinética, colagem tátil/rotoscopia e motion 2.5D/3D sincronizados no beat.
> **Vídeos de referência:** nesta mesma pasta (`references/musicas/*.mp4`, ignorados no Git).
> **Uso automático:** quando formos criar uma edit/vídeo musical, o FrameCraft consulta este arquivo + [`../motion-playbook.md`](../motion-playbook.md) + [`../../brand/piso.md`](../../brand/piso.md).

---

## 📌 DNA Visual & 5 Sub-Estilos Extraídos (Frame a Frame)

Os 5 vídeos estudados formam um repertório coeso de **motion editorial musical** — nenhum usa templates genéricos de legenda em caixinha; em todos, **o texto e os recortes fazem parte física do cenário** e respondem à música.

| Sub-Estilo | Referência | Formato / FPS | Ritmo & Essência |
| :--- | :--- | :---: | :--- |
| **A. Colagem Analógica & Papel Rasgado** | `ig-DhLsyomBXJf.mp4` | `4:3` · `30fps` | Polaroids em 2.5D, papel texturizado, mãos rotoscopadas P&B com *rack-focus*, transição de papel rasgado stop-motion e humor retro (Win95). |
| **B. Plano-Sequência em Canvas Infinito** | `ig-Dc_o1rDTu7t.mp4` | `9:16` (palco `1:1`) · `60fps` | Zero cortes secos por 21s; câmera contínua rotaciona `-90°` e faz pan horizontal seguindo a letra sobre recortes P&B e adesivos *die-cut* com paralaxe. |
| **C. Cartaz Suíço / Risografia Brutalista** | `ig-DYc_-dxtJ37.mp4` | `1:1` · `24fps` | Cortes frenéticos (mediana `0.25s`), 3 cores puras, papel xerox, inversões de 1–2 frames, silhueta que estilhaça em crânio e contraste extremo de fonte. |
| **D. 3D Espacial Cinético & Física** | `ig-DerrAaVIxjl.mp4` | `9:16` · `60fps` | Movimento perpétuo (`still_ratio 0.4%`), mundos Claro ↔ Escuro por *whip-pan* + flash de 1 frame (`16.7ms`), anéis cilíndricos 3D com texto curvado e clímax de primitivas 3D. |
| **E. Mixed-Media Narrativo & 2.5D/3D Híbrido** | `ig-DaBkkWKTuDh.mp4` | `16:9` · `60fps` | Silhuetas *threshold* P&B, papel rasgado + letras com física de queda, UI real (WhatsApp + vinil girando), luz de persiana (*gobo*), texto orbitando objeto 3D e `textPath` serpenteante. |

---

## 🎨 Paletas de Cores Extraídas (HEX Reais)

Regra comum nos 5 vídeos: **cada ato trava em 2 a 4 cores dominantes + 1 textura de superfície** (papel, tecido, grão de filme ou grid 3D) — nunca arco-íris aleatório.

- **A — Índigo & Cartolina Creme** (`ig-DhLsyomBXJf`):
  - Base escura `#010102` · Azul-marinho `#242B54` · Lavanda/Índigo `#444D7C` · Papel creme `#E0DBD7` · Cinza grafite `#3F3F3E`.
- **B — Carmesim Pop & Ouro** (`ig-Dc_o1rDTu7t`):
  - Vermelho cereja `#DF183D` · Vinheta bordô `#911A26` → `#46121B` · Amarelo ouro `#EAB211` / `#F1D084` · Branco quente `#FBF5EE`.
- **C — Risografia Tricromática Suíça** (`ig-DYc_-dxtJ37`):
  - Carvão papel `#212121` · Vermelho sinal `#F51C1D` · Papel jornal off-white `#E2E2DC` / `#C7C8C8` / `#F7F7EC` (saturação média baixa `0.17`, contraste alto).
- **D — Dualidade Pastel ↔ Neon Bordô** (`ig-DerrAaVIxjl`):
  - *Mundo Claro:* Rosa gelo `#F8DFE8` · Rosa médio `#EFC2D2` · Texto 3D vinho `#49041D` · Destaque rosa choque `#ED4D8C`.
  - *Mundo Escuro:* Vinho abissal `#2F0111` · Bordô `#49041D` / `#721636` · Wireframe/glow `#ED4D8C` + branco `#FFFFFF`.
- **E — Bordô Cinematográfico & Notas Pop** (`ig-DaBkkWKTuDh`):
  - Fundo vinho/terracota `#4B1416` · `#743339` · `#97090A` · Preto `#050104` · Luz rosa antigo `#D6A09A` · Papel `#EFECEC` · Cena UI noturna `#182C35` + bolha `#0F7A65` · Toques saturados pontuais apenas em recortes *ransom-note*.

---

## 1. 🪝 Ganchos e Aberturas (0–3s)

- **Crash-zoom de objeto recortado (oversize → pouso):** abrir com silêncio/micro-texto em fundo preto (`0–1.5s`) e no primeiro beat forte disparar Polaroid ou ícone entrando de `scale 3.5–4.5 → 1.0` com rotação `-25° → -6°` em `4–6 frames` (`ig-DhLsyomBXJf`).
- **Mãos convergindo no quadro:** duas mãos P&B rotoscopadas entram pelas laterais opostas apontando para o texto/objeto central, criando tensão visual antes mesmo do refrão (`ig-Dc_o1rDTu7t`, `ig-DaBkkWKTuDh`, `ig-DhLsyomBXJf`).
- **Impacto tipográfico em grade + flash imediato:** palavra cheia cortando as bordas no frame 0, seguida de corte para preto/vermelho em `0.08s–0.35s` (`ig-DYc_-dxtJ37`).
- **Escala física ligada à melodia:** pilar/régua 3D crescendo (`+3.6 M → +18.6 M`) enquanto a nota vocal sobe (`ig-DerrAaVIxjl`).

---

## 2. ⚡ Física de Motion, Curvas Smooth e Coreografia de Câmera

- **Regra do Smooth (60fps determinístico no HyperFrames + GSAP):**
  - **Entradas rápidas com cauda sedosa (zero quique barato):** `power4.out` ou `expo.out` (`cubic-bezier(0.16, 1, 0.3, 1)`), concentrando 80% do deslocamento nos primeiros `4–8 frames` e desacelerando suavemente até o próximo beat.
  - **Câmera contínua (Null Camera Rig 2.5D/3D):** em vez de cortar, animar um container pai (`translate3d`, `rotateZ`, `scale`, `perspective`) com `power3.inOut` — rotação de `-90°` de toda a cena + pan contínuo ao longo da frase (`ig-Dc_o1rDTu7t`).
  - **Momentum Handoff (Corte em Movimento):** nunca cortar com a cena parada; acelerar a saída da Cena A (`power3.in`) e entrar na Cena B já em alta velocidade na mesma direção (`power4.out`), ligando com *motion blur* direcional (`ig-DerrAaVIxjl`).
- **Dupla Taxa de Quadros Intencional (*Mixed Frame Clock*):**
  - Câmera e pans sempre lisos a **`60fps`** (ou `30fps` em colagem).
  - Elementos artesanais (rabiscos à mão, textura de papel, contorno *boil*, rasgos stop-motion) quantizados em **`8–12fps`** (`Math.floor(t * 10) / 10`) para sensação tátil sem perder a fluidez do movimento de câmera (`ig-DhLsyomBXJf`, `ig-DYc_-dxtJ37`).
- **Respiro planejado vs. Movimento vivo:**
  - Usar pausas breves no preto (`150–250ms` / `6 frames`) logo antes de viradas dramáticas (`ig-DhLsyomBXJf`).
  - Nunca congelar a tela sem micro-movimento (`drift` de câmera, grão, textura ou pulso luminoso) — respeitando o limite máximo de `2.0s` do `brand/piso.md`.

---

## 3. ✂️ Recortes, Colagem e Rotoscopia (Receitas Replicáveis no FrameCraft)

| Técnica Vista nas Referências | Onde Aparece | Como Replicar no FrameCraft (60fps Determinístico) |
| :--- | :--- | :--- |
| **Rotoscopia P&B Alto-Contraste (*Threshold*)** | Mãos, olho 3D, crânio e silhueta (`DaBkk`, `DhLsy`, `Dc_o1`, `DYc_`) | Em fotos/clipes: extrair sujeito com alfa (PNG transparente / vídeo alfa via `rembg`/segmentação local ou `ffmpeg lumakey`/`colorkey` em fundo limpo) + filtro CSS/SVG `grayscale(1) contrast(4–10)` + sombra projetada `drop-shadow(12px 16px 18px rgba(0,0,0,0.55))`. |
| **Adesivos Recortados (*Die-Cut Sticker*)** | Corações, nuvem, triângulo `!`, girassol, carro (`Dc_o1`) | Recorte alfa + contorno branco espesso via SVG `<feMorphology operator="dilate" radius="4"/>` + `<feFlood flood-color="#FBF5EE"/>` + sombra dura deslocada, animado em planos Z separados (paralaxe). |
| **Papel Rasgado (*Torn Paper Cutout* & *Wipe*)** | Palavras `YOU LOST YOUR` (`DaBkk`), Polaroids e transição `TE PEGUEI` (`DhLsy`) | Polígonos SVG irregulares + filtro `<feTurbulence>` + `<feDisplacementMap>` para borda fibrosa de rasgo + textura de papel em `mix-blend-mode: multiply`. Para *torn-paper wipe*, animar `clip-path`/máscara em 4–6 passos discretos (*stop-motion*) revelando a próxima cena. |
| **Rack-Focus + Dessaturação de Fundo (Foco no Recorte)** | Mãos P&B + estrela lavanda (`DhLsy`), `APART` (`DaBkk`) | Animar `filter: blur(0px → 10px) saturate(1 → 0) brightness(1 → 0.55)` na camada de fundo enquanto o recorte de primeiro plano entra nítido em `scale 1.0 → 1.06`. |
| **Silhueta que Estilhaça (*Shatter Morph*)** | Perfil negro → cacos + crânio (`DYc_`) | Decompor a máscara SVG/Canvas do perfil em polígonos Voronoi/triângulos deslocados radialmente por `f(t)` + **1 frame de inversão negativa (`filter: invert(1)`)** no pico da explosão. |
| **UI Real & Objetos Físicos Integrados** | Bolha WhatsApp + vinil girando (`DaBkk`), pop-up Win95 (`DhLsy`), balões 3D (`DerrAa`) | Construir UI fiel em HTML/CSS/SVG (sem card genérico de IA), aplicar inclinação 3D (`rotateX`/`rotateY`/`perspective`) e combinar com objetos reais/gerados (disco girando com `<textPath>` circular na borda). |

> **Nota técnica de ambiente (rotoscopia de vídeo real):** para recortar pessoas/objetos de **gravações de câmera reais sem fundo verde** em projetos futuros, prever no pipeline do projeto a segmentação alfa local (ex.: `rembg` / `mediapipe` em Python gerando sequência PNG RGBA ou WebM VP9 com canal alfa) antes de compor no HyperFrames. Recortes gráficos, *threshold* P&B, papel rasgado, máscaras SVG e 3D já funcionam 100% nativamente hoje.

---

## 4. 🔤 Tipografia Cinética, Letra na Tela e Sincronia no Beat

- **Regra de Contraste Tipográfico (2 personalidades por cena):**
  - *Editorial Colagem:* Serifada display alta/caligráfica (`OLHEI`, `HOJE`, `SOU`) + blocos condensados bold invertidos (`TE PEGUEI`, `CÊ PENSA`).
  - *Brutalista:* Alternância rápida entre **ultra-condensada fina** e **gótica extra-bold larga** na mesma frase (`THE CODES`), além de contraste de escala radical (palavra micro `36px` no vazio negro → corte seco para palavra `500px` vazando as bordas).
  - *3D Pop:* Trocar o estilo de fonte conforme a emoção do verso (extrudada 3D bold, serifada itálica em fita luminosa, outline neon, manuscrita com *stroke reveal* acompanhada por lápis).
- **Letra como Elemento Físico:**
  - Esticar sinais para virar trilho (`RUN!!!!!!!!!!!!!!` com placa `!` correndo em cima — `ig-Dc_o1rDTu7t`).
  - Letras com gravidade caindo dentro de outras letras (`EARRINGS` caindo em `B E D` — `ig-DaBkkWKTuDh`).
  - **Texto em Caminho Curvo (`SVG <textPath>`):** letra acompanhando a borda de um vinil girando, um arco neon ao redor de uma silhueta, ou serpenteando em curva Bezier sobre fundo branco (`From youuuuuuu...` — `ig-DaBkkWKTuDh`).
  - **Texto Orbital 3D / Cilindro 3D (`Three.js` / CSS 3D):** frase orbitando na frente e atrás de um objeto central com oclusão real (coração 3D em `ig-DaBkkWKTuDh`; anéis cilíndricos coaxiais em `ig-DerrAaVIxjl`).
- **Cadência de Entrada:** palavras aparecem exatamente na sílaba/batida (`0` a `-2 frames` de antecipação perceptiva); em ritmo acelerado (`ig-DYc_`), mediana de `0.25s` por estímulo; em ritmo fluido (`ig-DerrAa` / `ig-DaBkk`), `0.35s–1.15s` por beat principal.

---

## 5. 🔀 Transições, Câmera, Iluminação e Efeitos Visuais

1. **Flash Percussivo de 1–2 Frames (`16.7ms–83ms`):**
   - 1 frame branco estourado, 1 frame cor-tema sólida (`#ED4D8C` / `#F51C1D`), 2 frames de papel texturizado neutro ou **1 frame negativo (`invert(1)`)** exatamente na virada da batida (`ig-DerrAa`, `ig-DYc_`, `ig-DaBkk`).
2. **Whip-Pan / Whip-Roll com Shutter Motion Blur 180°:**
   - Giro ou arrasto de câmera rápido com blur direcional + troca de paleta (Mundo Claro ↔ Mundo Escuro) no frame de pico de velocidade (`ig-DerrAa`).
3. **Light Leak / Overexposure Bloom:**
   - Halo radial quente estourando a exposição por `6–10 frames` para transicionar de uma cena escura para outra (`9.40s` e `12.35s` em `ig-DaBkk`).
4. **Zoom-Out Contínuo de Enquadramento (Frame-within-Frame):**
   - A cena inteira encolhe virando um quadro arredondado no centro de um novo mundo maior (`6.8s–7.5s` em `ig-DaBkk`).
5. **Iluminação de Estúdio (Gobo / Persiana + Halation):**
   - Projetar faixas diagonais suaves de luz/sombra (efeito janela/persiana) sobre fundos de textura + *halation* sutil (brilho colorido nas bordas de fontes brancas/vermelhas) + textura de papel/grão contínua (`0.03–0.06` de opacidade) para eliminar cara "plástica" de vetor.

---

## 6. 🔊 Áudio, Beat-Sync (`librosa`) e Sound Design

- **Loudness medido nas 5 referências:** todos os 5 vídeos convergem exatamente para **`-14.0` a `-14.1 LUFS`** (True Peak `-1.7` a `-3.6 dBFS`) — 100% alinhado com o piso do FrameCraft (`-14 LUFS`, `<= -1.0 dBTP`).
- **Pipeline de Sincronia:**
  1. Rodar `.\.venv\Scripts\python.exe scripts/detect_beats.py <musica> -o work/beats.json --fps 60`.
  2. Travar cortes secos, flashes de 1 frame, inversões e viradas de câmera nos `downbeats_s` e `strong_onsets_s` (tolerância `<= 50–80ms`).
  3. Palavras cantadas seguem o timestamp real da voz (`transcribe.py` word-level), com antecipação de `1–2 frames` (`16–33ms`) para leitura instantânea.
  4. **SFX sutis (`real-sfx` / Earshot):** usar apenas em pontuações físicas (rasgo de papel, clique de câmera/erro Win95, *whoosh* no *whip-pan*, impacto grave no drop) sem competir com a música.

---

## 7. 🚫 O que Evitar neste Estilo

- **Encerramento congelado longo:** evitar segurar tela estática no final como em `ig-Dc_o1rDTu7t.mp4` (`9.5s` parado no vermelho com `@` minúsculo) — encerrar em movimento ou com resolução curta (`0.6–1.4s`).
- **Legenda automática genérica de IA:** nada de barra de legenda fixa no rodapé enquanto o resto da tela fica vazio, nem cards roxos/neon genéricos com bullets.
- **Vetor "limpo demais" / estéril:** fundos chapados sem luz, vinheta, textura de papel/grão ou profundidade Z quebram o acabamento de estúdio visto nas 5 referências.
- **Bounce elástico exagerado em tudo:** os movimentos smooth das referências usam **desaceleração limpa (`expo.out` / `power4.out`)** e inércia contínua — reservar *overshoot/spring* para no máximo 1–2 acentos pontuais.

---

## 🗂️ Vídeos Estudados nesta Pasta

| Arquivo | Resumo do que extraímos |
| :--- | :--- |
| `ig-DhLsyomBXJf.mp4` | `1440×1080` · `30fps` · `15.2s` · ~172 BPM · `-14.1 LUFS` · Colagem analógica (índigo `#242B54` + papel creme `#E0DBD7`), Polaroids 2.5D, mãos rotoscopadas P&B com *rack-focus*, transição de papel rasgado stop-motion, pausa de 6 frames no preto + abertura de olho e *crash-zoom* Win95. |
| `ig-Dc_o1rDTu7t.mp4` | `1080×1920` (palco `1:1`) · `60fps` · `31.2s` (ativo `21.5s`) · `123 BPM` · `-14.1 LUFS` · Plano-sequência sem cortes secos; câmera 2.5D rotaciona `-90°` e faz pan contínuo sobre vermelho `#DF183D` + amarelo `#EAB211`, mãos P&B, adesivos *die-cut* em paralaxe, letra virando trilho (`RUN!!!!!`) e túnel poligonal hipnótico no refrão. |
| `ig-DYc_-dxtJ37.mp4` | `1080×1080` · `24fps` · `16.0s` · ~118–120 BPM · `-14.1 LUFS` · Cartaz suíço/risografia brutalista (`#212121`, `#F51C1D`, `#E2E2DC`), 48 cortes ultra-rápidos (mediana `0.25s`), flashes/inversões de 1–2 frames, alternância de largura tipográfica, silhueta que estilhaça em crânio com flash X-ray e *smear* de tinta. |
| `ig-DerrAaVIxjl.mp4` | `1080×1920` · `60fps` · `30.0s` · `123 BPM` · `-14.1 LUFS` · Motion 3D espacial contínuo (`still_ratio 0.4%`), alternância Mundo Claro (`#F8DFE8`) ↔ Mundo Escuro (`#2F0111` + `#ED4D8C`) via *whip-pan* + flash de 1 frame, anéis cilíndricos 3D com texto curvado e *power4.out*, *ransom tiles* 3D, enxame de chat 3D e clímax de primitivas físicas 3D. |
| `ig-DaBkkWKTuDh.mp4` | `1916×1080` · `60fps` · `33.4s` · ~162 BPM · `-14.0 LUFS` · Mixed-media narrativo (`#4B1416`, `#743339`, `#EFECEC`, `#182C35`), silhuetas *threshold* P&B, papel rasgado + física de queda (`EARRINGS` → `BED`), zoom-out para WhatsApp + vinil girando, *light leak*, texto em arco/curva (`textPath`), coração 3D com texto orbital e luz diagonal de persiana (*gobo*) + *rack-focus*. |
