#!/usr/bin/env python3
"""
Gerenciador da Biblioteca Viva de Referências do FrameCraft.

Subcomandos:
  status                                  Lista vídeos em references/inbox/, fichas em studies/ e falhas manuais
  fetch <URL> [URL2 ...] [--name <slug>]  Baixa 1 ou mais vídeos de referência para references/inbox/ via yt-dlp local.
                                          Se algum link for barrado (ex.: Instagram exigindo login), isola o erro em
                                          references/inbox/_pendentes_manual.md sem interromper os demais.
  clear-failed                            Limpa a lista local de downloads barrados (_pendentes_manual.md)
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}
FAILED_LOG_NAME = "_pendentes_manual.md"


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "referencia"


def find_ytdlp(root: Path) -> Path:
    candidates = [
        root / ".venv" / "Scripts" / "yt-dlp.exe",
        root / ".venv" / "bin" / "yt-dlp",
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    raise FileNotFoundError(
        "yt-dlp não encontrado na .venv. Rode .\\scripts\\setup.ps1 primeiro."
    )


def summarize_error(stderr_text: str) -> str:
    lines = [ln.strip() for ln in stderr_text.splitlines() if ln.strip()]
    error_lines = [ln for ln in lines if "ERROR:" in ln]
    raw = error_lines[-1] if error_lines else (lines[-1] if lines else "Erro desconhecido no yt-dlp")
    low = raw.lower()
    if any(k in low for k in ("login", "cookies", "rate-limit", "sign in", "authentication", "private")):
        return f"Plataforma bloqueou acesso sem login / rate-limit ({raw})"
    if any(k in low for k in ("unsupported url", "no video formats")):
        return f"URL não suportada ou sem vídeo disponível ({raw})"
    return raw


def record_failed_download(inbox_dir: Path, url: str, suggested_name: str | None, reason: str) -> Path:
    log_path = inbox_dir / FAILED_LOG_NAME
    if not log_path.is_file():
        header = (
            "# Vídeos Barrados no Download Automático (Colocar Manualmente)\n\n"
            "> Arquivo local ignorado pelo Git (`references/inbox/*`).\n"
            "> Quando um link (ex.: Instagram) bloqueia o download automático, o erro fica isolado aqui "
            "para você baixar manualmente e salvar o `.mp4` em `references/inbox/`.\n\n"
        )
        log_path.write_text(header, encoding="utf-8")

    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    filename_hint = f"`references/inbox/{slugify(suggested_name)}.mp4`" if suggested_name else "`references/inbox/<nome-curto>.mp4`"
    entry = (
        f"- **[{stamp}]** {url}\n"
        f"  - **Motivo:** {reason}\n"
        f"  - **Onde salvar manualmente:** {filename_hint}\n"
    )
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(entry)
    return log_path


def cmd_status(root: Path) -> int:
    inbox_dir = root / "references" / "inbox"
    studies_dir = root / "references" / "studies"
    playbook = root / "references" / "motion-playbook.md"
    failed_log = inbox_dir / FAILED_LOG_NAME

    inbox_dir.mkdir(parents=True, exist_ok=True)
    studies_dir.mkdir(parents=True, exist_ok=True)

    videos = sorted(
        p for p in inbox_dir.iterdir()
        if p.is_file() and p.suffix.lower() in VIDEO_EXTS
    )
    studies = sorted(
        p for p in studies_dir.iterdir()
        if p.is_file() and p.suffix.lower() == ".md" and not p.name.startswith("_")
    )
    study_stems = {p.stem.lower() for p in studies}

    pending = []
    studied = []
    for v in videos:
        v_slug = slugify(v.stem)
        if v.stem.lower() in study_stems or v_slug in study_stems:
            studied.append(v)
        else:
            pending.append(v)

    print("=== Biblioteca Viva de Referências (FrameCraft) ===")
    print(f"Playbook: {playbook.relative_to(root)} ({'OK' if playbook.is_file() else 'ausente'})")
    print(f"Vídeos em references/inbox/: {len(videos)} (pendentes: {len(pending)} | já estudados: {len(studied)})")
    print(f"Fichas em references/studies/: {len(studies)}")

    if pending:
        print("\n[Pendentes de estudo]")
        for p in pending:
            size_mb = p.stat().st_size / (1024 * 1024)
            print(f"  - {p.name} ({size_mb:.1f} MB) -> ficha sugerida: references/studies/{slugify(p.stem)}.md")
    else:
        print("\nNenhum vídeo pendente em references/inbox/.")

    if studies:
        print("\n[Fichas já criadas]")
        for s in studies:
            print(f"  - references/studies/{s.name}")

    if failed_log.is_file():
        lines = [ln for ln in failed_log.read_text(encoding="utf-8").splitlines() if ln.startswith("- **[")]
        if lines:
            print(f"\n[Links barrados aguardando upload manual: {len(lines)}]")
            print(f"  Veja detalhes em: references/inbox/{FAILED_LOG_NAME}")
            for ln in lines[-5:]:
                print(f"  {ln}")

    return 0


def cmd_fetch(root: Path, urls: list[str], name: str | None) -> int:
    inbox_dir = root / "references" / "inbox"
    inbox_dir.mkdir(parents=True, exist_ok=True)
    ytdlp = find_ytdlp(root)

    ok_count = 0
    failed_items: list[tuple[str, str]] = []

    for idx, url in enumerate(urls, start=1):
        item_name = None
        if name:
            item_name = slugify(name) if len(urls) == 1 else f"{slugify(name)}-{idx}"
            out_tpl = str(inbox_dir / f"{item_name}.%(ext)s")
        else:
            out_tpl = str(inbox_dir / "%(title).80s.%(ext)s")

        cmd = [
            str(ytdlp),
            "-f",
            "bv*[ext=mp4]+ba[ext=m4a]/b[ext=mp4]/b",
            "--merge-output-format",
            "mp4",
            "--no-playlist",
            "-o",
            out_tpl,
            url,
        ]
        print(f"[{idx}/{len(urls)}] Baixando referência para references/inbox/ : {url}")
        res = subprocess.run(cmd, capture_output=True, text=True)

        if res.returncode == 0:
            ok_count += 1
            print(f"  [OK] Download concluído!")
        else:
            reason = summarize_error(res.stderr or res.stdout)
            log_path = record_failed_download(inbox_dir, url, item_name, reason)
            failed_items.append((url, reason))
            print(f"  [BARRADO] Não foi possível baixar este link automaticamente.")
            print(f"            Motivo: {reason}")
            print(f"            Erro isolado registrado em: {log_path.relative_to(root)}")
            hint = f"references/inbox/{item_name}.mp4" if item_name else "references/inbox/<nome-curto>.mp4"
            print(f"            Ação manual: baixe o vídeo e salve em {hint}")

    print("\n=== Resumo do Download ===")
    print(f"Baixados com sucesso: {ok_count}/{len(urls)} | Barrados (isolados para envio manual): {len(failed_items)}")
    if ok_count > 0:
        print('Próximo passo no chat: "Estuda os vídeos pendentes em references/inbox/ e atualiza meu motion-playbook.md"')

    # Retorna 0 se pelo menos 1 baixou (ou se o erro foi isolado com sucesso), ou 2 se todos falharam
    return 0 if ok_count > 0 else 2


def cmd_clear_failed(root: Path) -> int:
    failed_log = root / "references" / "inbox" / FAILED_LOG_NAME
    if failed_log.is_file():
        failed_log.unlink()
        print(f"[OK] Removido: {failed_log.relative_to(root)}")
    else:
        print("Nenhum registro de download barrado para limpar.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gerencia a Biblioteca Viva de Referências do FrameCraft."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="Mostra vídeos pendentes em inbox/, fichas já criadas e links barrados.")

    p_fetch = sub.add_parser("fetch", help="Baixa 1 ou mais vídeos de referência por URL para references/inbox/.")
    p_fetch.add_argument("urls", nargs="+", help="URL(s) do(s) vídeo(s) (YouTube, Instagram, TikTok, etc.)")
    p_fetch.add_argument("--name", help="Nome curto (slug) opcional para salvar o arquivo (ex.: estilo-apple)")

    sub.add_parser("clear-failed", help="Limpa o registro local de downloads barrados (_pendentes_manual.md).")

    args = parser.parse_args()
    root = repo_root()

    if args.command == "status":
        return cmd_status(root)
    if args.command == "fetch":
        return cmd_fetch(root, args.urls, args.name)
    if args.command == "clear-failed":
        return cmd_clear_failed(root)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
