#!/usr/bin/env python3
"""
Gerenciador da Biblioteca Viva de Referências do FrameCraft.

Subcomandos:
  status                         Lista vídeos em references/inbox/ e fichas em references/studies/
  fetch <URL> [--name <slug>]    Baixa vídeo de referência para references/inbox/ via yt-dlp local
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v"}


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


def cmd_status(root: Path) -> int:
    inbox_dir = root / "references" / "inbox"
    studies_dir = root / "references" / "studies"
    playbook = root / "references" / "motion-playbook.md"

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

    return 0


def cmd_fetch(root: Path, url: str, name: str | None) -> int:
    inbox_dir = root / "references" / "inbox"
    inbox_dir.mkdir(parents=True, exist_ok=True)

    ytdlp = find_ytdlp(root)
    if name:
        out_tpl = str(inbox_dir / f"{slugify(name)}.%(ext)s")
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
    print("Baixando vídeo de referência para references/inbox/ ...")
    res = subprocess.run(cmd)
    if res.returncode != 0:
        print("Falha ao baixar referência com yt-dlp.", file=sys.stderr)
        return res.returncode

    print("\nDownload concluído! Agora peça no chat do Antigravity:")
    print('  "Estuda os vídeos pendentes em references/inbox/ e atualiza meu motion-playbook.md"')
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gerencia a Biblioteca Viva de Referências do FrameCraft."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="Mostra vídeos pendentes em inbox/ e fichas já criadas.")

    p_fetch = sub.add_parser("fetch", help="Baixa um vídeo de referência por URL para references/inbox/.")
    p_fetch.add_argument("url", help="URL do vídeo (YouTube, Instagram, TikTok, etc.)")
    p_fetch.add_argument("--name", help="Nome curto (slug) para salvar o arquivo (ex.: estilo-apple)")

    args = parser.parse_args()
    root = repo_root()

    if args.command == "status":
        return cmd_status(root)
    if args.command == "fetch":
        return cmd_fetch(root, args.url, args.name)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
