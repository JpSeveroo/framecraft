---
name: reference-library
description: Gerencia a Biblioteca Viva de Referências (Palácio Mental) do FrameCraft em references/, organizada com 1 pasta por estilo (ex.: references/musicas/ com vídeos + playbook.md). Use quando o usuário enviar links ou colocar vídeos de referência pedindo para baixar, "estudar", "aprender com esses vídeos", "extrair o estilo/motion" ou atualizar o playbook de um estilo.
---

# Biblioteca Viva de Referências / Palácio Mental (FrameCraft)

Esta skill transforma vídeos de referência em **memória criativa cumulativa**, organizada de forma simples: **1 pasta por estilo dentro de `references/`** (sem proliferar pastas extras).

## Estrutura
- `references/motion-playbook.md` — Memória geral (vale para qualquer vídeo).
- `references/<estilo>/` — 1 pasta por estilo (ex.: `references/musicas/`, `references/explicativos/`, `references/anuncios/`), contendo:
  - Os vídeos `.mp4`/`.mov`/`.webm` daquele estilo (ignorados no Git).
  - `playbook.md` — Memória consolidada + resumo dos vídeos estudados daquele estilo (versionado no Git).
- `scripts/ref_library.py` — Utilitário local para checar pendências (`status`) e baixar URLs (`fetch <URL> --style <estilo>`).

## Fluxo ao Baixar ou Estudar Referências

### 1. Baixar ou localizar os vídeos
- Se o usuário mandou **URL(s)** (YouTube, Instagram, TikTok etc.):
  ```powershell
  .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL>" --style "<estilo>"
  ```
- **Regra para links barrados (ex.: Instagram exigindo login / rate-limit):**
  - Se algum link falhar (`[BARRADO]`), **NÃO interrompa os demais vídeos** nem tente contornar login/CAPTCHA.
  - O script `ref_library.py` isola o erro em `references/<estilo>/_pendentes_manual.md` (ignorado no Git).
  - Informe claramente ao usuário em português qual vídeo foi barrado e onde salvar manualmente (`references/<estilo>/<nome>.mp4`).
- Se o usuário pediu **apenas para baixar** (*"só baixa e aguarda"*), pare aqui e informe o resultado.
- Para checar pendências:
  ```powershell
  .\.venv\Scripts\python.exe scripts/ref_library.py status
  ```
- **Direitos autorais:** vídeos em `references/` servem exclusivamente para análise de técnica, ritmo, motion e som. Nunca copie textos, marcas ou trechos protegidos.

### 2. Estudar os vídeos (quando o usuário pedir)
Para cada vídeo pendente em `references/<estilo>/`, use as skills **`watch`** (preferencialmente sobre o `.mp4` local; se passar URL direto ao `watch.py`, inclua `.venv\Scripts` no `PATH`) e **`rea-video`** nos bastidores — e **`reanimate`** se o usuário quiser **clonar um movimento específico quadro a quadro** em código GSAP/CSS/WebGL — extraindo:
1. **Gancho (0–3s):** o que prende atenção imediatamente.
2. **Ritmo e Cortes:** duração média dos planos, cadência e sincronia com o beat.
3. **Física de Motion e Coreografia:** curvas/springs, stagger, antecipação e transições.
4. **Tipografia e Composição:** hierarquia, escala, destaque por palavra/linha, espaço negativo.
5. **Câmera e Efeitos Visuais:** zooms motivados, parallax, glow, shakes sutis, 3D.
6. **Sound Design / Beat-Sync:** impactos, whooshes, cliques, pausas e cortes no beat.
7. **Receita replicável no FrameCraft:** como traduzir em 60fps determinístico (HyperFrames + GSAP + `librosa` + `real-sfx`/Earshot).

*(Frames temporários de análise, se extraídos, devem ir apenas para `references/.cache/`, nunca dentro de `references/<estilo>/`.)*

### 3. Consolidar no `references/<estilo>/playbook.md`
- Apresente um **resumo curto em português simples** do que foi aprendido nos vídeos.
- Pergunte o que o usuário quer fixar (ou salve direto se ele já autorizou) em **`references/<estilo>/playbook.md`**, mantendo o arquivo **enxuto, acionável e sem duplicação**, e registrando cada vídeo na tabela **Vídeos Estudados nesta Pasta**.

## Uso Automático na Criação de Vídeos
Ao planejar qualquer vídeo novo no FrameCraft:
1. Carregue `references/<estilo>/playbook.md` (se o vídeo corresponder a uma pasta de estilo existente, ex.: `musicas`) + `references/motion-playbook.md`.
2. Combine esse repertório com `antialgorithm`, `motionmaxxing`, `motion-design` e as regras fixas de `brand/piso.md` + `brand/channel-style.md`.
