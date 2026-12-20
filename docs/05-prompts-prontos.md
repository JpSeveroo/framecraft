# 05 — Biblioteca de Prompts Prontos (Google Antigravity)

Copie um dos prompts abaixo, substitua o que estiver entre colchetes `[...]` e envie **diretamente no chat do Google Antigravity** com a pasta deste repositório aberta como workspace.

---

## (a) Reels / Shorts `9:16` criado 100% do zero

```text
Vamos criar um vídeo vertical 9:16 (1080x1920, 60fps, cerca de 35 segundos) do zero na pasta projects/[nome-do-projeto]/.

Tema: [explique em 2 frases o assunto do Reels]
Objetivo / CTA final: [ex.: "Siga o canal e comente QUERO para receber o link"]
Materiais de apoio: use a identidade em brand/channel-style.md, o logo em brand/logos/ e as imagens que coloquei em projects/[nome-do-projeto]/assets/.

Regras:
1. Primeiro me apresente o roteiro (com gancho forte nos primeiros 2 segundos) e o storyboard cena a cena para eu aprovar.
2. Depois de aprovado, gere a narração em português brasileiro (tente Gemini Flash TTS `gemini-3.8-flash-tts` pelo .env; se estiver sem chave, me avise ou use edge-tts com voz pt-BR-AntonioNeural) e crie legendas dinâmicas dentro da área segura de Reels/Shorts.
3. Anime no HyperFrames aplicando física de molas (PromptMotion), sem deixar a tela parada por mais de 2 segundos, e sincronize efeitos sonoros reais (sfx/ + real-sfx + Earshot MCP) nas transições principais.
4. Abra a prévia no HyperFrames para eu revisar antes de renderizar o MP4 final em renders/.
```

---

## (b) Vídeo de divulgação de evento

```text
Vamos produzir um vídeo de divulgação de evento na pasta projects/[nome-do-evento]/.

Formato: [escolha: 9:16 vertical para Instagram/TikTok OU 16:9 horizontal para YouTube/telão] em 1080p 60fps, duração entre [25 e 40] segundos.
Dados obrigatórios do evento:
- Nome: [Nome do Evento]
- Data e horário: [DD/MM às HHh]
- Local / formato: [Auditório X / Online via YouTube]
- O que a pessoa vai aprender/ganhar: [3 tópicos curtos]
- Inscrição / CTA: [Link na bio / QR Code em assets/qrcode.png]

Materiais: use brand/channel-style.md, brand/logos/ e as fotos/artes em projects/[nome-do-evento]/assets/.

Fluxo:
1. Monte um roteiro objetivo (sem clichês genéricos) e um plano visual com cards animados com física de mola destacando data, tema e CTA.
2. Me peça aprovação antes de gerar a narração e montar no HyperFrames.
3. Use efeitos sonoros reais CC0 de sfx/ e um impacto/clique sob medida do Earshot MCP no encerramento com o logo em brand/logos/, mixando tudo em -14 LUFS.
4. Mostre a prévia no HyperFrames antes de exportar para projects/[nome-do-evento]/renders/.
```

---

## (c) Explicativo técnico / acadêmico `16:9`

```text
Vamos criar um vídeo explicativo técnico/acadêmico em 16:9 (1920x1080, 60fps, duração de [60 a 90] segundos) na pasta projects/[nome-do-explicativo]/.

Conceito a explicar: [ex.: "Como funciona o protocolo HTTP/3" ou "Introdução a Redes Neurais"]
Público-alvo: [ex.: estudantes de graduação / iniciantes na área]
Pontos-chave que precisam aparecer visualmente:
1. [Ponto 1 / problema]
2. [Ponto 2 / como funciona na prática]
3. [Ponto 3 / exemplo real ou comparativo]

Materiais extras: [se colocou diagramas, prints ou códigos em assets/, mencione aqui].

Instruções:
- Siga brand/channel-style.md e brand/piso.md (contraste WCAG AA, texto mínimo 26px, nada de tela congelada > 2s).
- Use animações didáticas limpas em SVG/Canvas no HyperFrames (diagramas animados, setas, barras de dados ou vista explodida com as skills do PromptMotion).
- Gere a narração didática em PT-BR com scripts/narrate.py e sincronize SFX sutis com real-sfx (--voice-safe) sem brigar com a voz.
- Me mostre o roteiro e o plano visual primeiro; depois abra a prévia no HyperFrames para revisão.
```

---

## (d) Edição de gravação própria (câmera, tela ou cobertura)

```text
Quero editar uma gravação própria que coloquei em projects/[nome-do-projeto]/raw/.

Arquivos em raw/: [ex.: "video.mp4" OU "screen.mp4 + cam.mp4" OU "palestra.mp4 + mic.wav"]
Materiais extras em assets/: [ex.: "fotos de cobertura e trilha.mp3" ou "nenhum"]
Tipo e formato final: [ex.: "Aula técnica 16:9 para YouTube" OU "Cobertura de evento 9:16" OU "Talking head 16:9"]

O que preciso:
1. Transcreva a fala localmente, identifique silêncios mortos, gaguejos e trechos repetidos, e me mostre o resumo de quanto o vídeo enxugou antes de montar a prévia.
2. [Se for aula com screen.mp4 + cam.mp4]: abre e fecha comigo em tela cheia, usa bolha circular aberta durante a demonstração e aplica zooms reais nos cliques/códigos importantes.
3. Adicione capítulos curtos limpos (2.1s) e motion graphics apenas onde a imagem sozinha não explica.
4. [Legendas]: [escolha: "gere apenas o arquivo .srt para o YouTube" OU "coloque legendas dinâmicas na tela dentro da área segura"].
5. [Áudio]: nivele a voz em -14 LUFS, [se houver música em assets/: aplique ducking automático na trilha] e adicione SFX sutis nos capítulos.
6. Abra a prévia no HyperFrames para eu assistir e pedir ajustes antes do render final.
```

---

## (e) Copiar ritmo e estilo de um vídeo de referência (arquivo local ou link do YouTube com `yt-dlp`)

```text
Quero usar como referência de estilo e ritmo [escolha: "o arquivo em projects/[nome-do-projeto]/references/[nome-do-arquivo.mp4]" OU "este vídeo do YouTube: [URL_DO_YOUTUBE] — baixe primeiro com .\.venv\Scripts\yt-dlp.exe para projects/[nome-do-projeto]/references/"].

Quero criar um vídeo novo sobre [seu tema/assunto] na pasta projects/[nome-do-projeto]/ usando o mesmo estilo visual, ritmo de cortes, dinâmica de tipografia e sensação de áudio dessa referência — mas adaptado à identidade visual em brand/channel-style.md (e respeitando brand/piso.md).

Passo a passo:
1. Primeiro baixe a referência (se for URL, via yt-dlp em references/) e analise o vídeo (usando watch / rea-video), me devolvendo um resumo curto do ritmo, paleta, transições, tipo de tipografia e design de som dele.
2. Com base nessa análise, proponha o roteiro e o storyboard do nosso vídeo usando os materiais em projects/[nome-do-projeto]/assets/ (ou raw/). Se precisar baixar algum trecho específico licenciado/autorizado para raw/, use yt-dlp com --download-sections.
3. Só avance para a narração, animação 60fps no HyperFrames e mixagem com real-sfx + Earshot MCP depois que eu aprovar o plano.
```

> **Direitos autorais:** vídeos baixados em `references/` servem apenas para análise de estilo/ritmo pelas skills `watch`, `rea-video` e `reference-library`. Qualquer trecho reutilizado em vídeos públicos deve ter licença compatível (ex.: Creative Commons) ou autorização.

---

## (f) Alimentar a Biblioteca Viva de Referências (ensinar seu estilo ao FrameCraft)

Use este prompt sempre que encontrar um vídeo com motion, edição ou ritmo que você quer que o FrameCraft **aprenda e leve para os próximos projetos** *(guia detalhado em [06 — Referências, Análise por IA e Criatividade](06-referencias-e-criatividade.md))*:

```text
Quero alimentar minha Biblioteca Viva de Referências com [escolha: "os vídeos novos que coloquei em references/inbox/" OU "este link: [URL_DO_VIDEO]"].

O que mais gostei nessa referência: [ex.: "transições rápidas sem exagero, tipografia gigante com ritmo de batida e entradas com física firme"].

Passo a passo:
1. Se eu mandei um link, baixe primeiro para references/inbox/ usando scripts/ref_library.py fetch.
2. Estude o vídeo (usando watch + rea-video) e salve a ficha técnica estruturada em references/studies/<slug>.md.
3. Me mostre um resumo curto em português do que esse vídeo faz bem (gancho, curvas de motion, transições, tipografia, câmera e SFX) e sugira o que vale incorporar no references/motion-playbook.md para os próximos vídeos.
```

---

## (g) Criar um vídeo com direção criativa fora do óbvio (`antialgorithm` + `motion-playbook.md`)

```text
Vamos criar um vídeo [9:16 ou 16:9, duração aproximada] na pasta projects/[nome-do-projeto]/ sobre [seu tema].

Quero um visual realmente autoral — nada de card genérico de IA.
1. Consulte meu references/motion-playbook.md (para aproveitar as técnicas que já aprovamos) e use a skill antialgorithm para propor um conceito visual e de motion fora do padrão, explicando em 1 frase por que essa direção faz sentido para o tema.
2. Mantenha a identidade de brand/channel-style.md e o piso técnico de brand/piso.md (60fps determinístico, contraste WCAG AA, máximo 2s parado).
3. Me mostre primeiro o conceito, roteiro e storyboard cena a cena antes de animar no HyperFrames.
```

---

## (h) Clonar uma animação específica quadro a quadro (`reanimate`)

```text
Quero recriar a animação de [descreva o trecho: ex. "entrada do card nos primeiros 4 segundos" ou "transição de texto em 00:12"] que está em [caminho do arquivo em references/inbox/... OU URL].

Use a skill reanimate para extrair o timing e as curvas de movimento quadro a quadro e trazer essa animação para a nossa composição no HyperFrames (adaptada com o meu texto e as cores de brand/channel-style.md).
```

---

## (i) Vídeo explicativo com matemática / fórmulas estilo 3Blue1Brown (`Manim` + `HyperFrames`)

```text
Vamos criar um vídeo explicativo em [16:9 ou 9:16, 1080p 60fps] na pasta projects/[nome-do-projeto]/ explicando [ex.: "Como funciona o Gradiente Descendente" ou "O que é Transformada de Fourier"].

Instruções:
1. Use a skill manim-inserts (.venv\Scripts\manim.exe) para gerar as cenas matemáticas/gráficos/fórmulas em 1080p 60fps alinhadas às cores de brand/channel-style.md e salve os clipes em projects/[nome-do-projeto]/assets/.
2. Monte o vídeo completo no HyperFrames combinando os clipes do Manim com narração em PT-BR (scripts/narrate.py), tipografia cinética limpa (motionmaxxing + motion-design-skill) e SFX reais sutis (--voice-safe).
3. Se houver trilha sonora em assets/, rode scripts/detect_beats.py para sincronizar as viradas principais na batida.
4. Me mostre o roteiro visual antes de renderizar as cenas do Manim e abra a prévia do HyperFrames antes da exportação final.
```
