---
name: reference-library
description: Gerencia a Biblioteca Viva de Referências do FrameCraft (references/inbox/, references/studies/ e references/motion-playbook.md). Use quando o usuário enviar um link ou colocar vídeos de referência em references/inbox/ pedindo para "estudar", "aprender com esses vídeos", "extrair o estilo/motion", "alimentar o repertório" ou atualizar o motion-playbook.md.
---

# Biblioteca Viva de Referências (FrameCraft)

Esta skill transforma vídeos de referência soltos em **memória criativa cumulativa** para todos os vídeos futuros do FrameCraft, sem precisar re-assistir arquivos pesados em cada projeto.

## Estrutura
- `references/inbox/` — Vídeos (`.mp4`, `.mov`, `.webm`) colocados pelo usuário ou baixados via `yt-dlp`.
- `references/studies/` — Fichas técnicas em Markdown (`<slug>.md`) geradas a partir do modelo `references/studies/_template-estudo.md`.
- `references/motion-playbook.md` — Memória viva consolidada que o `video-editor-method` consulta automaticamente antes de planejar qualquer novo vídeo.
- `scripts/ref_library.py` — Utilitário local para checar pendências (`status`) e baixar URLs para a inbox (`fetch`).

## Fluxo Obrigatório ao Estudar Referências

### 1. Identificar ou baixar os vídeos
- Se o usuário mandou **URL(s)** (YouTube, Instagram, TikTok etc.):
  ```powershell
  .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL>" --name "<slug-descritivo>"
  ```
- **Regra para links barrados (ex.: Instagram exigindo login / rate-limit):**
  - Se algum link falhar no download automático (`[BARRADO]`), **NÃO interrompa o fluxo dos demais vídeos** nem tente contornar login/CAPTCHA.
  - O script `ref_library.py` já isola o erro localmente em `references/inbox/_pendentes_manual.md` (ignorado pelo Git).
  - Informe claramente ao usuário em português qual vídeo foi barrado e qual nome/caminho (`references/inbox/<slug>.mp4`) usar quando ele quiser colocar manualmente depois.
- Se o usuário já colocou arquivos em `references/inbox/`, liste os pendentes:
  ```powershell
  .\.venv\Scripts\python.exe scripts/ref_library.py status
  ```
- **Regra de direitos autorais:** vídeos em `references/inbox/` servem exclusivamente para análise de técnica, ritmo, motion e som. Nunca copie textos, marcas ou trechos protegidos.

### 2. Estudar o vídeo (Engenharia Reversa de Motion e Edição)
Para cada vídeo pendente, use as skills `watch` (preferencialmente sobre o `.mp4` local já em `references/inbox/`; se passar URL direto ao `watch.py`, inclua `.venv\Scripts` no `PATH` da sessão) e `rea-video` nos bastidores (e **`reanimate`** quando o usuário pedir para **clonar uma animação ou movimento específico quadro a quadro** em código GSAP/CSS/WebGL) para extrair:
1. **Gancho (0–3s):** o que captura atenção imediatamente (movimento, contraste, pergunta visual, corte).
2. **Ritmo e Cortes:** duração média dos planos, cadência, pausas dramáticas.
3. **Física de Motion e Coreografia:** sensação das curvas/springs (seco, elástico, pesado, fluido), stagger entre elementos, antecipação e transições (match cut, morph, wipe, zoom).
4. **Tipografia e Composição:** hierarquia, escala, espaço negativo, alinhamento, leitura por palavra/linha.
5. **Câmera e Profundidade:** zooms motivados, parallax, 3D/perspectiva, texturas/iluminação.
6. **Sound Design:** onde entram impactos, whooshes, cliques, risers e onde o áudio respira limpo.
7. **Receita replicável no FrameCraft:** como traduzir o efeito em código 60fps determinístico (`f(t)`, HyperFrames + PromptMotion + `real-sfx` / Earshot MCP).

### 3. Salvar a Ficha Técnica
- Crie `references/studies/<slug>.md` seguindo `references/studies/_template-estudo.md`.
- Salve eventuais frames temporários apenas em `references/.cache/` (ignorado pelo Git) — nunca polua `references/studies/` com imagens soltas.

### 4. Apresentar Resumo e Promover para o `motion-playbook.md`
- Fale em **português brasileiro simples e direto** (sem jargão técnico excessivo), resumindo em tópicos curtos o que foi aprendido no vídeo.
- Pergunte ao usuário quais técnicas ele quer **incorporar permanentemente** no `references/motion-playbook.md` (ou, se o usuário já pediu *"estuda e já atualiza o playbook"*, atualize diretamente e mostre o que foi adicionado).
- Ao atualizar `references/motion-playbook.md`:
  - Mescle padrões semelhantes para manter o playbook **enxuto, acionável e sem duplicação**.
  - Adicione a linha correspondente na tabela **Índice de Referências Estudadas**.
  - Marque a ficha em `references/studies/<slug>.md` como `[x] Incorporado ao motion-playbook.md`.

## Uso Automático na Criação de Vídeos
Sempre que um novo vídeo for planejado no FrameCraft:
1. Leia `references/motion-playbook.md` para absorver o gosto visual e repertório acumulado do criador.
2. Combine esse repertório com a skill `antialgorithm` (para não repetir a mesma solução criativa de vídeos anteriores) e com `brand/piso.md` + `brand/channel-style.md` (que sempre prevalecem em requisitos técnicos e de marca).
