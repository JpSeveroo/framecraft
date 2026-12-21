# 📚 Biblioteca Viva de Referências (Palácio Mental) — FrameCraft

Esta pasta é o **repertório de estilo e motion** do seu estúdio. A regra é simples: **1 pasta por estilo**, sem burocracia.

```text
references/
├── motion-playbook.md         ← Regras gerais (valem para qualquer vídeo)
├── musicas/                   ← Exemplo de estilo: vídeos .mp4 + playbook.md aprendidos juntos
│   ├── *.mp4                  (ignorados no Git)
│   └── playbook.md            (conhecimento consolidado deste estilo, salvo no Git)
└── <outro-estilo>/            ← Crie quantas pastas de estilo quiser (ex.: explicativos/, anuncios/)
```

---

## Como usar (3 passos)

### 1. Coloque os vídeos na pasta do estilo
- **Arquivo local:** arraste `.mp4`, `.mov` ou `.webm` direto para `references/<estilo>/` (ex.: `references/musicas/`).
- **Por link (Instagram, YouTube, TikTok):** mande os links no chat dizendo qual estilo é, ou rode:
  ```powershell
  .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL>" --style musicas
  ```
  > **Se algum link for barrado (ex.: Instagram pedindo login):** o erro fica isolado em `references/<estilo>/_pendentes_manual.md` (fora do Git) sem travar os demais links, e o agente te avisa para você salvar o `.mp4` manualmente depois.

### 2. Peça no chat para estudar o estilo
> *"Estuda os vídeos novos que estão em `references/musicas/` e registra o aprendizado no `references/musicas/playbook.md`."*

O agente assiste aos vídeos (`watch` + `rea-video`), resume em português o que cada referência faz de melhor e consolida os padrões que você aprovar no `playbook.md` daquela pasta.

### 3. Na hora de criar um vídeo
Quando você pedir uma edit/vídeo daquele estilo, o FrameCraft consulta automaticamente `references/<estilo>/playbook.md` + `references/motion-playbook.md` + `antialgorithm` (para manter criatividade sem repetir clichês).

---

## Comandos úteis

```powershell
# Ver todos os estilos, vídeos pendentes e eventuais links barrados:
.\.venv\Scripts\python.exe scripts/ref_library.py status

# Filtrar por um estilo específico:
.\.venv\Scripts\python.exe scripts/ref_library.py status --style musicas
```

> **Guia completo:** veja exemplos de prompts e integração com `antialgorithm`, `reanimate`, `motionmaxxing`, `librosa` e `Manim` em [`docs/06-referencias-e-criatividade.md`](../docs/06-referencias-e-criatividade.md).
> **Privacidade e Git:** vídeos (`.mp4`/`.mov`/`.webm`), `_pendentes_manual.md` e `.cache/` ficam **fora do Git** (`.gitignore`). Apenas os `playbook.md` (texto leve) são versionados.
> **Direitos autorais:** vídeos de referência servem exclusivamente para **estudo de estilo, ritmo, motion e edição**. Nunca reutilize trechos protegidos em vídeos públicos sem licença compatível ou autorização.
