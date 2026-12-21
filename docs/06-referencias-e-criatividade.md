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

## 📚 Parte 1 — Biblioteca Viva de Referências / Palácio Mental (`references/`)

A organização é simples e sem burocracia: **1 pasta por estilo** dentro de `references/`, mantendo os vídeos e o aprendizado daquele estilo sempre juntos (sem misturar edits musicais com aulas técnicas):

```text
references/
├── motion-playbook.md        ← Regras gerais (valem para qualquer vídeo)
├── musicas/                  ← Pasta de um estilo: vídeos (.mp4) + playbook.md juntos
│   ├── *.mp4                 (ignorados no Git)
│   └── playbook.md           (aprendizado consolidado desse estilo, salvo no Git)
└── <outro-estilo>/           ← Crie quantas pastas quiser (ex.: explicativos/, anuncios/)
```

### Passo 1 — Coloque os vídeos na pasta do estilo

Você tem **duas formas** de alimentar uma pasta de estilo:

1. **Arrastar arquivos locais:** salve qualquer `.mp4`, `.mov` ou `.webm` direto em `references/<estilo>/` (ex.: `references/musicas/`).
2. **Mandar os links direto no chat** (Instagram, YouTube, TikTok etc.) dizendo qual estilo é — a IA baixa automaticamente usando o `yt-dlp` local. Se preferir baixar pelo terminal:
   ```powershell
   .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL_DO_VIDEO>" --style musicas
   ```
   > **E se o Instagram (ou outra plataforma) barrar o link?**
   > O FrameCraft **isola o erro automaticamente** sem interromper os demais downloads: ele avisa no chat que aquele link não pôde ser baixado e registra o endereço + nome sugerido em `references/<estilo>/_pendentes_manual.md` (ignorado pelo Git) para você colocar o `.mp4` manualmente depois.

Para ver a qualquer momento todos os estilos, vídeos pendentes e links barrados:

```powershell
.\.venv\Scripts\python.exe scripts/ref_library.py status
```

---

### Passo 2 — Como pedir para a IA analisar os vídeos

Basta conversar normalmente no chat do **Google Antigravity** (com a pasta do FrameCraft aberta). A skill nativa `reference-library` cuida de tudo nos bastidores.

#### Exemplos práticos do que mandar no chat:

* **Analisar todos os vídeos de um estilo:**
  > *"Estuda os vídeos que estão em `references/musicas/`, me mostra o que cada um faz bem e atualiza o `references/musicas/playbook.md`."*

* **Mandar links só para baixar primeiro (sem analisar ainda):**
  > *"Baixa esses 3 links para `references/musicas/` e aguarda minhas próximas ordens."*

* **Focar só no que você gostou (e descartar o resto):**
  > *"Estuda `references/musicas/ig-DhLsyomBXJf.mp4`, mas foca só na tipografia sincronizada no beat e nas transições."*

* **Comparar duas referências diferentes:**
  > *"Compara os vídeos de `references/musicas/` e me diz qual ritmo de corte e tipo de animação funciona melhor para uma edit de 20 segundos."*

> **Dica de ouro:** sempre que possível, diga **em 1 frase o que chamou sua atenção** no vídeo (ex.: *"achei a letra entrando no beat muito forte"*, *"curti o silêncio antes do impacto"*). Isso faz a IA extrair exatamente a técnica que importa para o seu estilo.

---

### Passo 3 — O que a IA analisa nos bastidores

Quando você pede para estudar um vídeo, a IA combina as skills **`watch`** (assistindo ao vídeo completo via Gemini ou quadros locais), **`rea-video`** e **`reference-library`**:

| Dimensão analisada | O que a IA extrai para o `playbook.md` do estilo |
| :--- | :--- |
| **1. Gancho (0–3s)** | O que prende o olhar no primeiro segundo (movimento imediato, contraste, quebra de padrão). |
| **2. Ritmo e cortes** | Duração média de cada plano/cena, cadência de estímulos, cortes no beat. |
| **3. Física e coreografia** | Sensação das curvas (*springs* secos vs. elásticos, desaceleração longa, *stagger*, antecipação). |
| **4. Transições** | *Match cuts*, *morphs*, *wipes* direcionais, zooms rápidos, cortes secos na batida. |
| **5. Tipografia e layout** | Hierarquia de escala/peso, destaque palavra por palavra, espaço negativo, alinhamento. |
| **6. Câmera e efeitos** | Zooms motivados, *parallax*, *glow*, *shakes* sutis, perspectiva/3D. |
| **7. Áudio e SFX** | Sincronia com o beat (`librosa`), onde entram impactos/whooshes e onde o som respira limpo. |
| **8. Receita FrameCraft** | Como traduzir tudo em 60fps determinístico (HyperFrames + GSAP + `librosa` + `real-sfx`/Earshot). |

---

### Passo 4 — Como o aprendizado vira memória permanente (`playbook.md`)

1. Depois de assistir aos vídeos, a IA te mostra um **resumo curto em português** com as técnicas descobertas.
2. Você escolhe o que quer guardar (ex.: *"salva o ritmo de letra e as transições, mas não usa shake exagerado"*).
3. A IA consolida tudo no **`references/<estilo>/playbook.md`** (incluindo a seção **🚫 O que Evitar** e a tabela de vídeos estudados).
4. A partir daí, **todo vídeo novo daquele estilo carrega automaticamente esse `playbook.md`** (somado ao `motion-playbook.md` geral), sem precisar re-assistir os MP4s antigos.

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
| **`reanimate`** | Quando você quer **clonar um movimento específico** de um vídeo, GIF ou site quadro a quadro em código GSAP/CSS. | *"Usa o `reanimate` para replicar a transição de 00:02 a 00:05 de `references/musicas/ig-DhLsyomBXJf.mp4` com o meu texto."* |
| **`huashu-art-motion`** | Vídeos explicativos estilo **Vox, Kurzgesagt, Whiteboard** ou estéticas artísticas (nanquim, Bauhaus, editorial) — sempre renderizados no **HyperFrames**. | *"Usa uma gramática estilo Vox do `huashu-art-motion` dentro do HyperFrames para explicar esse conceito."* |
| **`librosa` (`scripts/detect_beats.py`)** | Travar cortes, zooms, transições e palavras exatamente no BPM e batidas da música de fundo. | *"Roda `detect_beats.py` na trilha em `assets/musica.mp3` e sincroniza os cortes principais nos compassos."* |
| **`Manim` (`manim-inserts`)** | Fórmulas, gráficos, vetores, matrizes, algoritmos e provas estilo **3Blue1Brown** em 1080p 60fps compostos dentro do HyperFrames. | *"Cria uma cena no Manim animando essa função/grafo em 60fps e encaixa no segundo 10 da composição HyperFrames."* |

> **Nota sobre LaTeX no Manim:** gráficos (`Axes`, `NumberPlane`), vetores, geometria, `Text`, `MarkupText` e fórmulas Unicode funcionam sem nenhuma instalação extra. Para equações LaTeX complexas (`MathTex`), basta ter o MiKTeX instalado no Windows (`winget install -e --id MiKTeX.MiKTeX`).

---

## 🔒 Parte 4 — Git, Privacidade e Direitos Autorais

| Caminho | Vai para o Git? | Por quê |
| :--- | :---: | :--- |
| `references/motion-playbook.md` e `references/<estilo>/playbook.md` | **Sim** | Memória leve em texto com seu repertório aprendido por estilo. |
| `references/<estilo>/*.mp4` (e `.mov`/`.webm`) | **Não** | Ignorado no `.gitignore` para manter o repositório leve e evitar subir mídia de terceiros. |
| `references/<estilo>/_pendentes_manual.md` e `references/.cache/` | **Não** | Logs locais de links barrados e frames temporários de análise. |

> [!WARNING]
> **Direitos autorais:** vídeos colocados ou baixados em `references/` servem **exclusivamente para análise de estilo, ritmo, motion e design de som**. Nunca copie roteiros, marcas, músicas ou trechos de vídeo de terceiros para publicações sem licença compatível (ex.: Creative Commons) ou autorização expressa do autor.
