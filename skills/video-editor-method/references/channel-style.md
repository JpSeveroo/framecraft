# Identidade Visual & Regras Editoriais — LADES

> **Template da LADES:** preencha os campos entre colchetes `[...]` abaixo antes de produzir o primeiro vídeo oficial.
> Enquanto estiver em branco, o Google Antigravity usa o tema neutro padrão (**Preto Cinema**) como base segura.

---

## 1. Sobre a Liga
- **Nome completo:** LADES — Liga Acadêmica de Desenvolvimento e Engenharia de Software
- **Sigla / arroba:** LADES / `[@ARROBA_DA_LIGA]`
- **Instituição / curso:** `[UNIVERSIDADE / CURSO]`
- **Propósito dos vídeos:** `[EX.: divulgar eventos, explicar conceitos técnicos, cobrir palestras e hackathons]`

---

## 2. Paleta de Cores (`[PALETA DE CORES]`)
> Substitua os códigos hex abaixo pelos da sua identidade. A versão padrão neutra (Preto Cinema) está preenchida como referência segura.

| Token | Uso principal | Cor atual (substituir) |
| :--- | :--- | :--- |
| `--brand-bg-edge` | Fundo principal (bordas / escuro) | `#09090b` *(ex.: `[COR_FUNDO_ESCURO]`)* |
| `--brand-bg-center` | Fundo radial / centro | `#18181b` *(ex.: `[COR_FUNDO_CENTRO]`)* |
| `--brand-surface` | Cards e superfícies | `#141417` *(ex.: `[COR_SUPERFICIE]`)* |
| `--brand-fg` | Texto principal | `#fafafa` *(ex.: `[COR_TEXTO_PRINCIPAL]`)* |
| `--brand-muted` | Texto secundário / legendas | `#a1a1aa` *(ex.: `[COR_TEXTO_SECUNDARIO]`)* |
| `--brand-accent` | Cor principal de destaque da liga | `[COR_PRIMARIA_DA_LIGA]` *(fallback: `#34d399`)* |
| `--brand-accent-2` | Cor secundária de apoio (opcional) | `[COR_SECUNDARIA_DA_LIGA]` |
| `--brand-border` | Bordas sutis de cards | `rgba(255, 255, 255, 0.16)` |

---

## 3. Tipografia (`[TIPOGRAFIA]`)
- **Títulos e frases cinéticas:** `[FONTE_TITULOS]` (peso `800`, tracking `-0.03em`)
- **Corpo e legendas:** `[FONTE_CORPO]` (peso `500–700`)
- **Números, códigos e timecodes:** `ui-monospace, monospace` (peso `700`, tracking `0.14em`)

> **Regra técnica obrigatória (HyperFrames Check):**
> Sempre declare `@font-face` apontando para o arquivo `.woff2` local (ou carregue explicitamente da lista auto-resolvida) para qualquer fonte personalizada. Caso não haja `.woff2` da fonte da liga disponível, use estritamente pilhas seguras do sistema (`system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` e `ui-monospace, monospace`) para passar com **0 erros** no `npx hyperframes check`.

---

## 4. Logos e Marcas (`[LOGOS]`)
- Coloque os arquivos oficiais da liga em `brand/logos/`:
  - `[LOGO_CLARA.svg / .png]` — versão branca/clara para fundos escuros
  - `[LOGO_ESCURA.svg / .png]` — versão escura para fundos claros
  - `[ICONE_QUADRADO.png]` — marca reduzida para selos e encerramentos
- **Regras de uso:** `[EX.: nunca distorcer, manter respiro mínimo ao redor, usar apenas no encerramento e/ou marca d'água discreta]`

---

## 5. Tom de Voz & Linguagem (`[TOM DE VOZ]`)
- **Estilo da narração e roteiros:** `[EX.: jovem, didático, direto ao ponto, sem formalidade excessiva]`
- **Público-alvo:** `[EX.: estudantes de graduação, calouros, comunidade tech/acadêmica]`
- **Voz padrão sugerida (TTS):**
  - Gemini Flash TTS (`gemini-3.8-flash-tts`): voz `[EX.: Kore / Puck / Aoede]` com estilo `"[EX.: tom entusiasmado, claro e acolhedor em português brasileiro]"`
  - Fallback `edge-tts`: `[EX.: pt-BR-AntonioNeural ou pt-BR-FranciscaNeural]`
- **Palavras / expressões a evitar:** `[EX.: jargões sem explicação, clichês genéricos de IA]`

---

## 6. Ritmo, Formatos e Áudio
- **Reels / Shorts / TikTok (`9:16` · 1080×1920 · 60fps):** gancho visual e falado nos primeiros `2s`, cortes dinâmicos (silêncios `> 0.30s` removidos), legendas dinâmicas na área segura.
- **YouTube / Aulas / Divulgação (`16:9` · 1920×1080 · 60fps):** cortes limpos (silêncios `> 0.38s` removidos), alternância suave de enquadramento (`100% ↔ 107%`), legenda em `.srt` (ou na tela quando solicitado).
- **Motion Graphics:** física de mola analítica (*springs*) sem *frame-delta*, transições fluidas e no máximo `2.0s` de quadro parado.
- **Áudio:** voz nivelada em `-14 LUFS`, trilha com *ducking* automático sob a fala, SFX reais sutis e pontuais (`sfx/` + `real-sfx` + Earshot MCP).
