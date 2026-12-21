#!/usr/bin/env python3
"""
Gerenciador da Biblioteca Viva de Referências (Palácio Mental) do FrameCraft.

Estrutura simples: 1 pasta por estilo dentro de references/ (ex.: references/musicas/).
Cada pasta guarda os vídeos de referência (.mp4, fora do Git) e o playbook.md com o
aprendizado consolidado daquele estilo (versionado no Git).

Subcomandos:
  status [--style <nome>]                        Lista estilos, vídeos e links barrados
  fetch <URL> [URL2 ...] --style <nome>          Baixa 1 ou mais vídeos para references/<estilo>/ via yt-dlp.
                                                 Se algum link for barrado, isola o erro em _pendentes_manual.md.
  clear-failed [--style <nome>]                  Limpa o log local de links barrados (_pendentes_manual.md)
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


def extract_shortcode(url: str) -> str | None:
    m = re.search(r"instagram\.com/(?:reel|p|tv)/([A-Za-z0-9_-]+)", url)
    return m.group(1) if m else None


def summarize_error(stderr_text: str) -> str:
    lines = [ln.strip() for ln in stderr_text.splitlines() if ln.strip()]
    error_lines = [ln for ln in lines if "ERROR:" in ln]
    raw = error_lines[-1] if error_lines else (lines[-1] if lines else "Erro desconhecido no yt-dlp")
    low = raw.lower()
    if any(k in low for k in ("login", "cookies", "rate-limit", "sign in", "authentication", "private", "empty media")):
        return f"Plataforma bloqueou acesso sem login / rate-limit ({raw})"
    if any(k in low for k in ("unsupported url", "no video formats")):
        return f"URL não suportada ou sem vídeo disponível ({raw})"
    return raw


def style_dir(root: Path, style: str | None) -> Path:
    refs = root / "references"
    return refs / slugify(style) if style else refs


def record_failed_download(target_dir: Path, url: str, suggested_name: str | None, reason: str, root: Path) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    log_path = target_dir / FAILED_LOG_NAME
    rel_dir = target_dir.relative_to(root).as_posix()
    if not log_path.is_file():
        header = (
            "# Vídeos Barrados no Download Automático (Colocar Manualmente)\n\n"
            "> Arquivo local ignorado pelo Git.\n"
            f"> Quando um link bloqueia o download automático, o erro fica isolado aqui "
            f"para você baixar manualmente e salvar o `.mp4` em `{rel_dir}/`.\n\n"
        )
        log_path.write_text(header, encoding="utf-8")

    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    filename_hint = f"`{rel_dir}/{slugify(suggested_name)}.mp4`" if suggested_name else f"`{rel_dir}/<nome-curto>.mp4`"
    entry = (
        f"- **[{stamp}]** {url}\n"
        f"  - **Motivo:** {reason}\n"
        f"  - **Onde salvar manualmente:** {filename_hint}\n"
    )
    with log_path.open("a", encoding="utf-8") as fh:
        fh.write(entry)
    return log_path


def print_folder_status(root: Path, label: str, folder: Path, playbook: Path) -> None:
    videos = sorted(
        p for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() in VIDEO_EXTS
    ) if folder.is_dir() else []
    failed_log = folder / FAILED_LOG_NAME
    failed_lines = (
        [ln for ln in failed_log.read_text(encoding="utf-8").splitlines() if ln.startswith("- **[")]
        if failed_log.is_file()
        else []
    )
    pb_text = playbook.read_text(encoding="utf-8") if playbook.is_file() else ""
    studied = [v for v in videos if v.stem in pb_text or v.name in pb_text]
    pending = [v for v in videos if v not in studied]

    print(f"\n--- Estilo: {label} ({folder.relative_to(root)}) ---")
    print(f"  Playbook: {playbook.relative_to(root)} ({'OK' if playbook.is_file() else 'ainda não criado'})")
    print(f"  Vídeos: {len(videos)} (pendentes: {len(pending)} | já estudados no playbook: {len(studied)})")
    if pending:
        for p in pending:
            size_mb = p.stat().st_size / (1024 * 1024)
            print(f"    - [pendente] {p.name} ({size_mb:.1f} MB)")
    if failed_lines:
        print(f"  [Barrados aguardando envio manual: {len(failed_lines)}] -> {failed_log.relative_to(root)}")


def cmd_status(root: Path, style: str | None) -> int:
    print("=== Biblioteca Viva de Referências (FrameCraft) ===")
    refs = root / "references"
    if style:
        folder = style_dir(root, style)
        print_folder_status(root, slugify(style), folder, folder / "playbook.md")
        return 0

    print_folder_status(root, "geral", refs, refs / "motion-playbook.md")
    style_folders = sorted(
        d for d in refs.iterdir()
        if d.is_dir() and not d.name.startswith(".")
    )
    for d in style_folders:
        print_folder_status(root, d.name, d, d / "playbook.md")
    return 0


def cmd_fetch(root: Path, urls: list[str], style: str | None, name: str | None) -> int:
    target_dir = style_dir(root, style)
    target_dir.mkdir(parents=True, exist_ok=True)
    ytdlp = find_ytdlp(root)

    ok_files: list[str] = []
    failed_items: list[tuple[str, str]] = []

    for idx, url in enumerate(urls, start=1):
        shortcode = extract_shortcode(url)
        if name:
            item_name = slugify(name) if len(urls) == 1 else f"{slugify(name)}-{idx}"
        elif shortcode:
            item_name = f"ig-{shortcode}"
        else:
            item_name = None

        out_tpl = str(target_dir / (f"{item_name}.%(ext)s" if item_name else "%(title).80s.%(ext)s"))
        before = {p.name for p in target_dir.iterdir() if p.is_file()}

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
        print(f"[{idx}/{len(urls)}] Baixando para {target_dir.relative_to(root)}: {url}")
        res = subprocess.run(cmd, capture_output=True, text=True)

        if res.returncode == 0:
            after = {p.name for p in target_dir.iterdir() if p.is_file()}
            added = sorted(after - before)
            saved_label = ", ".join(added) if added else (f"{item_name}.mp4" if item_name else "arquivo salvo")
            ok_files.append(saved_label)
            print(f"  [OK] Salvo: {saved_label}")
        else:
            reason = summarize_error(res.stderr or res.stdout)
            log_path = record_failed_download(target_dir, url, item_name, reason, root)
            failed_items.append((url, reason))
            rel_dir = target_dir.relative_to(root).as_posix()
            hint = f"{rel_dir}/{item_name}.mp4" if item_name else f"{rel_dir}/<nome-curto>.mp4"
            print("  [BARRADO] Não foi possível baixar este link automaticamente.")
            print(f"            Motivo: {reason}")
            print(f"            Erro isolado em: {log_path.relative_to(root)}")
            print(f"            Onde salvar manualmente: {hint}")

    print("\n=== Resumo do Download ===")
    print(f"Destino: {target_dir.relative_to(root)}")
    print(f"Baixados com sucesso: {len(ok_files)}/{len(urls)} | Barrados (isolados): {len(failed_items)}")
    return 0 if ok_files else 2


def cmd_clear_failed(root: Path, style: str | None) -> int:
    target_dir = style_dir(root, style)
    failed_log = target_dir / FAILED_LOG_NAME
    if failed_log.is_file():
        failed_log.unlink()
        print(f"[OK] Removido: {failed_log.relative_to(root)}")
    else:
        print("Nenhum registro de download barrado para limpar.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Gerencia a Biblioteca Viva de Referências do FrameCraft (1 pasta por estilo)."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_status = sub.add_parser("status", help="Mostra estilos, vídeos pendentes e links barrados.")
    p_status.add_argument("--style", "-s", help="Filtrar por estilo (ex.: musicas)")

    p_fetch = sub.add_parser("fetch", help="Baixa 1 ou mais vídeos de referência por URL para references/<estilo>/.")
    p_fetch.add_argument("urls", nargs="+", help="URL(s) do(s) vídeo(s) (YouTube, Instagram, TikTok, etc.)")
    p_fetch.add_argument("--style", "-s", help="Pasta do estilo de destino (ex.: musicas, explicativos, anuncios)")
    p_fetch.add_argument("--name", help="Nome curto (slug) opcional para salvar o arquivo")

    p_clear = sub.add_parser("clear-failed", help="Limpa o registro local de downloads barrados (_pendentes_manual.md).")
    p_clear.add_argument("--style", "-s", help="Pasta do estilo opcional (padrão: raiz references/)")

    args = parser.parse_args()
    root = repo_root()

    if args.command == "status":
        return cmd_status(root, args.style)
    if args.command == "fetch":
        return cmd_fetch(root, args.urls, args.style, args.name)
    if args.command == "clear-failed":
        return cmd_clear_failed(root, args.style)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
