# 📚 Biblioteca Viva de Referências — FrameCraft

Esta pasta é o **repertório de estilo e motion** do seu estúdio. Em vez de só assistir a um vídeo de referência uma vez e esquecer, aqui o **FrameCraft** estuda cada vídeo que você gostar e acumula o aprendizado para os próximos projetos.

---

## Como funciona (3 passos)

```text
references/
├── inbox/                 ← 1. Solte aqui seus vídeos (.mp4/.mov/.webm) ou baixe com yt-dlp
├── studies/               ← 2. Fichas técnicas geradas pelo estudo (watch + rea-video)
│   └── _template-estudo.md
└── motion-playbook.md     ← 3. Memória permanente de padrões aprovados (lida antes de cada vídeo)
```

### 1. Adicione vídeos que você curte
- **Arquivo local:** arraste qualquer `.mp4`, `.mov` ou `.webm` para `references/inbox/`.
- **Link do YouTube / Instagram / TikTok:** mande o link no chat do Antigravity e diga *"baixa e estuda essa referência"*, ou rode:
  ```powershell
  .\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL>" --name nome-da-referencia
  ```
  > **Se algum link for barrado (ex.: Instagram pedindo login):** o download falha de forma isolada sem quebrar nada — o agente te avisa qual vídeo não pôde ser baixado e registra o link em `references/inbox/_pendentes_manual.md` (fora do Git) para você salvar o `.mp4` manualmente em `references/inbox/` quando quiser.

### 2. Peça no chat para estudar
Mande no chat do Google Antigravity:
> *"Estuda os vídeos novos que coloquei em `references/inbox/` e me mostra o que podemos aprender de motion, ritmo e edição."*

O agente vai:
1. Analisar o vídeo (ritmo de cortes, gancho inicial, física de movimento, transições, tipografia, câmera e SFX) usando `watch` + `rea-video`.
2. Salvar a ficha técnica em `references/studies/<nome>.md`.
3. Mostrar em linguagem simples o que encontrou e perguntar o que você quer **incorporar ao repertório fixo**.

### 3. Repertório acumulado (`motion-playbook.md`)
Tudo o que você aprovar entra em [`motion-playbook.md`](motion-playbook.md), organizado por categoria (Ganchos, Física & Motion, Transições, Tipografia Cinética, Enquadramento/Câmera, Áudio/SFX e O que Evitar).

A partir daí, **todo vídeo novo criado no FrameCraft consulta automaticamente o seu `motion-playbook.md`** + a skill `antialgorithm` (para manter criatividade alta sem repetir clichês).

---

## Comandos úteis (opcionais)

```powershell
# Ver quais vídeos em inbox/ ainda não foram estudados e quais fichas já existem:
.\.venv\Scripts\python.exe scripts/ref_library.py status

# Baixar uma referência por URL direto para references/inbox/:
.\.venv\Scripts\python.exe scripts/ref_library.py fetch "<URL>" --name estilo-apple-kinetic
```

> **Guia completo:** veja exemplos de prompts para pedir à IA para analisar vídeos, focar em técnicas específicas e combinar com o `antialgorithm` em [`docs/06-referencias-e-criatividade.md`](../docs/06-referencias-e-criatividade.md).
> **Privacidade e Git:** todos os vídeos em `references/inbox/` e imagens de cache ficam **fora do Git** (`.gitignore`). Apenas os arquivos de conhecimento (`.md`) ficam salvos no repositório.
> **Direitos autorais:** vídeos de referência servem exclusivamente para **estudo de estilo, ritmo, motion e edição**. Nunca reutilize trechos protegidos em vídeos públicos sem licença compatível ou autorização.
