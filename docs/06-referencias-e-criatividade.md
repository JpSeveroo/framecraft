# 06 — Referências, Análise de Vídeos por IA e Criatividade (`motion-playbook` + `antialgorithm`)

Este guia mostra como fazer o **FrameCraft aprender com os vídeos que você mais gosta** e como usar a direção criativa anti-clichê (`antialgorithm`) para elevar o nível de motion, ritmo e originalidade dos seus projetos.

---

## 🧠 Como as 4 camadas criativas trabalham juntas

Toda vez que você cria ou edita um vídeo no FrameCraft, o Google Antigravity combina **4 camadas em ordem de prioridade**:

```mermaid
flowchart TD
    A["1. Piso Técnico — brand/piso.md<br/>60fps determinístico · WCAG AA · -14 LUFS · máx 2s parado"] --> B["2. Identidade da Marca — brand/channel-style.md<br/>Cores, fontes, logos e tom de voz (sempre prevalecem)"]
    B --> C["3. Memória Viva — references/motion-playbook.md<br/>Padrões de motion, ritmo, transições e SFX que você aprovou"]
    C --> D["4. Direção Anti-Clichê — antialgorithm<br/>Quebra layouts genéricos de IA e varia soluções entre vídeos"]
```

- **Piso técnico e marca nunca são quebrados.**
- **O `motion-playbook.md` acumula o seu gosto pessoal** ao longo do tempo (sem você precisar explicar tudo de novo a cada vídeo).
- **O `antialgorithm` evita repetição e "cara de template de IA"** nas escolhas criativas abertas (gancho, metáfora visual, layout de cena, composição).

---

## 📚 Parte 1 — Biblioteca Viva de Referências (`references/`)

Em vez de mandar um vídeo de referência uma única vez e perder o aprendizado quando o chat acaba, o FrameCraft organiza suas referências em **3 estágios**:

```text
references/
├── inbox/                    ← 1. Onde você solta vídeos (.mp4/.mov/.webm) ou baixa links
├── studies/                  ← 2. Fichas técnicas geradas pela IA (1 arquivo .md por vídeo)
│   └── _template-estudo.md
└── motion-playbook.md        ← 3. Repertório consolidado que a IA lê antes de todo vídeo novo
```

### Passo 1 — Coloque os vídeos que você quer que a IA estude

Você tem **duas formas** de alimentar a biblioteca:

1. **Arrastar arquivos locais:** salve qualquer `.mp4`, `.mov` ou `.webm` dentro de `references/inbox/` (ex.: `references/inbox/reel-tipografia-rapida.mp4`).
2. **Mandar o link direto no chat** (YouTube, Instagram, TikTok etc.) — a IA baixa automaticamente para `references/inbox/` usando o `yt-dlp` local. Se preferir baixar pelo terminal:
   ```powershell
   .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL_DO_VIDEO>" --name estilo-tipografia
   ```
   > **E se o Instagram (ou outra plataforma) barrar o link?**
   > O FrameCraft **isola o erro automaticamente** sem interromper outros downloads: ele avisa no chat que aquele link não pôde ser baixado e registra o endereço + nome sugerido em `references/inbox/_pendentes_manual.md` (ignorado pelo Git) para você colocar o `.mp4` manualmente depois.

Para ver a qualquer momento quais vídeos estão esperando análise, quais fichas já foram criadas e se existe algum link barrado aguardando envio manual:

```powershell
.\.venv\Scripts\python.exe scripts/ref_library.py status
```

---

### Passo 2 — Como pedir para a IA analisar os vídeos

Basta conversar normalmente no chat do **Google Antigravity** (com a pasta do FrameCraft aberta). A skill nativa `reference-library` cuida de tudo nos bastidores.

#### Exemplos práticos do que mandar no chat:

* **Analisar todos os vídeos novos que você colocou na pasta:**
  > *"Coloquei 3 vídeos novos em `references/inbox/`. Estuda todos eles, gera as fichas técnicas e me diz o que vale colocar no meu `motion-playbook.md`."*

* **Mandar um link direto para baixar e aprender:**
  > *"Baixa e analisa esse vídeo como referência: https://... — gostei muito da forma como o texto entra e das transições entre as telas. Extrai o que dá para replicar no FrameCraft."*

* **Focar só no que você gostou (e descartar o resto):**
  > *"Estuda `references/inbox/anuncio-app.mp4`, mas foca só no gancho dos primeiros 3 segundos e nos efeitos sonoros. Ignora as cores porque vou usar a minha marca."*

* **Comparar duas referências diferentes:**
  > *"Compara os dois vídeos que coloquei em `references/inbox/` e me diz qual ritmo de corte e tipo de animação combina melhor com Reels técnicos de 30 segundos."*

* **Aprender e já salvar direto no playbook (sem esperar confirmação):**
  > *"Estuda os vídeos pendentes em `references/inbox/`, cria as fichas em `references/studies/` e já incorpora os melhores padrões de motion e tipografia no `references/motion-playbook.md`."*

> **Dica de ouro:** sempre que possível, diga **em 1 frase o que chamou sua atenção** no vídeo (ex.: *"achei o movimento dos cards muito fluido"*, *"curti o silêncio antes do impacto"*, *"gostei de como os números crescem"*). Isso faz a IA extrair exatamente a técnica que importa para o seu estilo.

---

### Passo 3 — O que a IA analisa nos bastidores

Quando você pede para estudar um vídeo, a IA combina as skills **`watch`**, **`rea-video`** e **`reference-library`** para fazer uma engenharia reversa completa:

| Dimensão analisada | O que a IA extrai para a ficha (`references/studies/<slug>.md`) |
| :--- | :--- |
| **1. Gancho (0–3s)** | O que prende o olhar no primeiro segundo (movimento imediato, contraste, quebra de padrão, pergunta visual). |
| **2. Ritmo e cortes** | Duração média de cada plano/cena, cadência de estímulos, uso de pausas dramáticas. |
| **3. Física e coreografia** | Sensação das curvas (*springs* secos vs. elásticos, desaceleração longa, *stagger* entre elementos, antecipação). |
| **4. Transições** | *Match cuts*, *morphs* de forma/card, *wipes* direcionais, cortes secos na batida. |
| **5. Tipografia e layout** | Hierarquia de escala/peso, espaço negativo, alinhamento, revelação palavra por palavra vs. bloco inteiro. |
| **6. Câmera e profundidade** | Zooms motivados, *parallax* em camadas, perspectiva/3D, foco seletivo. |
| **7. Áudio e SFX** | Quais movimentos recebem *whoosh*, clique, impacto ou *riser* — e onde o som fica propositalmente limpo. |
| **8. Receita FrameCraft** | Como traduzir aquilo em código 60fps determinístico (`f(t)`, HyperFrames + PromptMotion + `real-sfx` / Earshot MCP). |

---

### Passo 4 — Como o aprendizado vira memória permanente (`motion-playbook.md`)

1. Depois de gerar a ficha detalhada em `references/studies/<slug>.md`, a IA te mostra um **resumo curto em português** com as técnicas descobertas.
2. Você escolhe o que quer guardar (ex.: *"salva o padrão de transição e o ritmo de tipografia, mas não salva o zoom exagerado"*).
3. A IA atualiza [`references/motion-playbook.md`](../references/motion-playbook.md) nas seções certas — incluindo a seção **🚫 O que Evitar**, que é tão valiosa quanto o que copiar.
4. A partir daí, **todo vídeo novo que você criar no FrameCraft já nasce consultando esse playbook automaticamente**, sem precisar re-assistir os MP4s antigos.

> **Manutenção rápida:** você pode abrir [`references/motion-playbook.md`](../references/motion-playbook.md) a qualquer momento para editar manualmente ou pedir no chat: *"revisa meu `motion-playbook.md`, remove o que estiver repetido e destaca minhas 5 técnicas favoritas"*.

---

## 🎨 Parte 2 — Direção Criativa Anti-Clichê (`antialgorithm`)

Mesmo com boas ferramentas de motion, IAs tendem a repetir a mesma solução "segura" e previsível: fundo escuro genérico, card centralizado com borda brilhante, 3 tópicos com ícone, título com frase de efeito óbvia.

Para combater isso, o FrameCraft integra a skill open-source **[`mankidev/antialgorithm`](https://github.com/mankidev/antialgorithm)** (instalada automaticamente pelo `scripts/setup.ps1`).

### O que o `antialgorithm` faz nos bastidores
1. **Identifica o clichê antes de criar:** antes de propor um roteiro, gancho ou layout de cena, o agente reconhece qual seria a resposta mais genérica ("o padrão óbvio aqui seria X") e **se afasta dela propositalmente**, escolhendo algo ligado ao assunto real do seu vídeo.
2. **Evita repetir a mesma fórmula entre vídeos (`moves.py`):** mantém um registro leve das soluções criativas já usadas para que o seu próximo vídeo não pareça cópia do anterior.
3. **Destrava ideias quando o briefing é curto (`seed.py`):** quando você só tem um tema vago, sorteia ângulos visuais e narrativos inesperados como ponto de partida.
4. **Dá organicidade quando faz sentido (`rough.py` / `visuals.md`):** evita geometria robótica em peças onde um traço mais editorial ou tátil combina melhor com o tema.

### Quando o `antialgorithm` entra em ação (e quando NÃO entra)
- **Atua em:** ganchos de abertura, metáforas visuais de cada cena, composições de motion, ritmo de tipografia, ideias de storyboard e variações entre vídeos.
- **NÃO sobrescreve:** código técnico/scripts, sua paleta/fontes oficiais em [`brand/channel-style.md`](../brand/channel-style.md), nem o padrão técnico de [`brand/piso.md`](../brand/piso.md).

### Como pedir criatividade extra no chat
* *"Quero um conceito visual bem fora do óbvio para esse Reels — usa o `antialgorithm` e meu `motion-playbook.md` para me propor 2 caminhos bem diferentes antes de animar."*
* *"Essa cena 2 ficou muito genérica / cara de IA. Refaz a direção visual usando `antialgorithm` com algo mais ligado ao tema."*
* *"Me dá 3 ideias de gancho visual nos primeiros 2 segundos que fujam do clichê de card centralizado."*

Veja modelos prontos para copiar e colar em [05 — Biblioteca de Prompts Prontos](05-prompts-prontos.md) (seções **(f)** a **(i)**).

---

## ⚡ Parte 3 — Pacote Avançado de Motion, Estilos, Batidas e Matemática

Além da Biblioteca Viva e do `antialgorithm`, o FrameCraft agora integra **6 ferramentas especializadas** que trabalham juntas sem sair do motor **HyperFrames 60fps**:

| Ferramenta | Quando usar no chat | Exemplo de pedido |
| :--- | :--- | :--- |
| **`motionmaxxing`** | Reels, promos, *launch films* e anúncios com acabamento de estúdio no **HyperFrames + GSAP** (curvas medidas + gates de qualidade). | *"Aplica o padrão do `motionmaxxing` nesse Reels para refinar as curvas, timing e contraste antes do render."* |
| **`LottieFiles/motion-design-skill`** | Qualquer animação de UI, cards ou tipografia que precisa de peso, antecipação e zero "cara de robô". | *"Revisa as entradas da cena 2 com os 7 princípios da `motion-design-skill` para ficar mais fluido."* |
| **`reanimate`** | Quando você quer **clonar um movimento específico** de um vídeo, GIF ou site quadro a quadro em código GSAP/CSS. | *"Usa o `reanimate` para replicar a transição de 00:02 a 00:05 de `references/inbox/ref.mp4` com o meu texto."* |
| **`huashu-art-motion`** | Vídeos explicativos estilo **Vox, Kurzgesagt, Whiteboard** ou estéticas artísticas (nanquim, Bauhaus, editorial) — sempre renderizados no **HyperFrames**. | *"Usa uma gramática estilo Vox do `huashu-art-motion` dentro do HyperFrames para explicar esse conceito."* |
| **`librosa` (`scripts/detect_beats.py`)** | Travar cortes, zooms, transições e palavras exatamente no BPM e batidas da música de fundo. | *"Roda `detect_beats.py` na trilha em `assets/musica.mp3` e sincroniza os cortes principais nos compassos."* |
| **`Manim` (`manim-inserts`)** | Fórmulas, gráficos, vetores, matrizes, algoritmos e provas estilo **3Blue1Brown** em 1080p 60fps compostos dentro do HyperFrames. | *"Cria uma cena no Manim animando essa função/grafo em 60fps e encaixa no segundo 10 da composição HyperFrames."* |

> **Nota sobre LaTeX no Manim:** gráficos (`Axes`, `NumberPlane`), vetores, geometria, `Text`, `MarkupText` e fórmulas Unicode funcionam sem nenhuma instalação extra. Para equações LaTeX complexas (`MathTex`), basta ter o MiKTeX instalado no Windows (`winget install -e --id MiKTeX.MiKTeX`).

---

## 🔒 Parte 4 — Git, Privacidade e Direitos Autorais

| Caminho | Vai para o Git? | Por quê |
| :--- | :---: | :--- |
| `references/motion-playbook.md` | **Sim** | Memória leve em texto com seu repertório aprendido. |
| `references/studies/*.md` | **Sim** | Fichas técnicas leves em Markdown (sem mídia pesada). |
| `references/inbox/*` (`.mp4`, `.mov`, `.webm`) | **Não** | Ignorado no `.gitignore` para manter o repositório leve e evitar subir mídia de terceiros. |
| `references/.cache/` | **Não** | Frames temporários extraídos durante a análise da IA. |

> [!WARNING]
> **Direitos autorais:** vídeos colocados ou baixados em `references/inbox/` servem **exclusivamente para análise de estilo, ritmo, motion e design de som**. Nunca copie roteiros, marcas, músicas ou trechos de vídeo de terceiros para publicações sem licença compatível (ex.: Creative Commons) ou autorização expressa do autor.
