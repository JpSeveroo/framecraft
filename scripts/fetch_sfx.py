#!/usr/bin/env python3
"""Busca e baixa efeitos sonoros reais gratuitos (CC0) via Openverse API (Freesound) e Kenney.nl.

Usa apenas a biblioteca padrão do Python (sem dependências externas).
Mantém o catálogo em sfx/catalog.json usando as chaves "items" e "local_path"
para compatibilidade limpa com o build_index.py da skill real-sfx.

Exemplos:
  .\\.venv\\Scripts\\python.exe scripts/fetch_sfx.py --query "whoosh" --limit 2
  .\\.venv\\Scripts\\python.exe scripts/fetch_sfx.py --query "button click" --limit 3 --category ui
  .\\.venv\\Scripts\\python.exe scripts/fetch_sfx.py --pack starter
"""

from __future__ import annotations

import argparse
import datetime as dt
import http.cookiejar
import io
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

OPENVERSE_AUDIO_API = "https://api.openverse.org/v1/audio/"
USER_AGENT = (
    "AntigravityVideoEditor-SFXFetcher/1.1 "
    "(+https://github.com/guilhermelaz/antigravity-video-editor; CC0 local SFX helper)"
)
ALLOWED_AUDIO_EXTS = {".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac", ".opus", ".aif", ".aiff"}
WINDOWS_RESERVED_NAMES = {
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
}

# 10 categorias do pacote starter (categoria -> termo de busca na Openverse)
STARTER_OPENVERSE_CATEGORIES: list[tuple[str, str]] = [
    ("whoosh", "whoosh"),
    ("impact", "impact hit"),
    ("riser", "riser swell"),
    ("transition", "transition swoosh"),
    ("camera-shutter", "camera shutter"),
    ("typing", "keyboard typing"),
    ("paper", "paper rustle"),
    ("glitch", "digital glitch"),
    ("pop-click", "pop click"),
    ("chime", "notification chime"),
]
STARTER_PER_CATEGORY = 4

# Pacotes CC0 oficiais gratuitos do Kenney.nl
KENNEY_PACKS: list[dict[str, str]] = [
    {
        "slug": "impact-sounds",
        "name": "Impact Sounds",
        "page_url": "https://kenney.nl/assets/impact-sounds",
    },
    {
        "slug": "interface-sounds",
        "name": "Interface Sounds",
        "page_url": "https://kenney.nl/assets/interface-sounds",
    },
]


def sanitize_slug(text: str, max_len: int = 60, fallback: str = "sfx") -> str:
    """Converte um texto em slug seguro para nomes de arquivo/pasta no Windows."""
    normalized = unicodedata.normalize("NFKD", text or "")
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", ascii_text).strip("_").lower()
    if not cleaned:
        cleaned = fallback
    cleaned = cleaned[:max_len].strip("_") or fallback
    if cleaned in WINDOWS_RESERVED_NAMES:
        cleaned = f"{cleaned}_sfx"
    return cleaned


def sanitize_category(category: str | None) -> str:
    """Sanitiza a categoria opcional para subpasta segura dentro de sfx/."""
    if not category:
        return ""
    parts = [sanitize_slug(p, max_len=40, fallback="") for p in re.split(r"[/\\]+", category.strip())]
    parts = [p for p in parts if p and p not in {".", ".."}]
    return "/".join(parts)


def infer_extension(item: dict) -> str:
    """Determina a extensão de áudio a partir de filetype ou URL."""
    ft = (item.get("filetype") or "").strip().lower().lstrip(".")
    if ft and f".{ft}" in ALLOWED_AUDIO_EXTS:
        return f".{ft}"
    audio_url = item.get("url") or ""
    path_ext = Path(urllib.parse.urlparse(audio_url).path).suffix.lower()
    if path_ext in ALLOWED_AUDIO_EXTS:
        return path_ext
    return ".mp3"


def extract_tags(raw_tags: object) -> list[str]:
    """Extrai lista limpa e deduplicada de tags."""
    if not isinstance(raw_tags, list):
        return []
    seen: set[str] = set()
    tags: list[str] = []
    for entry in raw_tags:
        name = entry.get("name") if isinstance(entry, dict) else entry
        if isinstance(name, str):
            val = name.strip()
            low = val.lower()
            if val and low not in seen:
                seen.add(low)
                tags.append(val)
    return tags


def fetch_openverse_results(query: str, page_size: int, timeout: int = 25, retries: int = 3) -> dict:
    """Consulta a Openverse Audio API filtrando SEMPRE por source=freesound e license=cc0."""
    params = urllib.parse.urlencode(
        {
            "q": query,
            "source": "freesound",
            "license": "cc0",
            "page_size": max(1, min(page_size, 50)),
        }
    )
    url = f"{OPENVERSE_AUDIO_API}?{params}"
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/json",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code == 429 and attempt < retries:
                retry_hdr = exc.headers.get("Retry-After") if exc.headers else None
                try:
                    raw_wait = float(retry_hdr) if retry_hdr else (3.0 * attempt)
                except ValueError:
                    raw_wait = 3.0 * attempt
                if raw_wait > 15.0:
                    print(
                        f"  [AVISO] Openverse rate-limit ativo (Retry-After={raw_wait:.0f}s). "
                        f"Pulando esta categoria por agora (re-execute --pack starter depois para completar).",
                        file=sys.stderr,
                    )
                    raise
                wait_s = max(2.0, raw_wait)
                print(f"  [AVISO] Openverse rate-limit (429). Aguardando {wait_s:.0f}s...", file=sys.stderr)
                time.sleep(wait_s)
                continue
            raise
        except urllib.error.URLError as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.5 * attempt)
                continue
            raise
    if last_err:
        raise last_err
    return {"results": []}


def download_file(url: str, dest: Path, timeout: int = 45) -> int:
    """Baixa um arquivo de forma atômica (.part -> destino final)."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_dest = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
        if not data:
            raise ValueError("Arquivo de áudio vazio retornado pelo servidor.")
        tmp_dest.write_bytes(data)
        tmp_dest.replace(dest)
        return len(data)
    except Exception:
        if tmp_dest.exists():
            tmp_dest.unlink(missing_ok=True)
        raise


def load_catalog(catalog_path: Path) -> dict:
    """Carrega sfx/catalog.json existente ou inicializa estrutura vazia."""
    if catalog_path.is_file():
        try:
            data = json.loads(catalog_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("items"), list):
                return data
        except (OSError, ValueError) as exc:
            print(f"[AVISO] Não foi possível ler {catalog_path}: {exc}. Criando novo catálogo.", file=sys.stderr)
    return {
        "schema_version": 1,
        "updated_at": "",
        "items": [],
    }


def save_catalog(catalog_path: Path, catalog: dict) -> None:
    """Grava sfx/catalog.json em UTF-8 formatado."""
    catalog["updated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    catalog_path.parent.mkdir(parents=True, exist_ok=True)
    catalog_path.write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def upsert_catalog_item(catalog: dict, record: dict) -> None:
    """Insere ou atualiza um registro no catálogo pelo ID ou local_path."""
    items: list[dict] = catalog.setdefault("items", [])
    for idx, existing in enumerate(items):
        if (record.get("id") and existing.get("id") == record.get("id")) or (
            existing.get("local_path") == record.get("local_path")
        ):
            items[idx] = record
            return
    items.append(record)


def build_existing_maps(catalog: dict, repo_root: Path) -> tuple[set[str], set[str]]:
    """Retorna conjuntos de IDs e local_paths já baixados (e existentes em disco)."""
    existing_ids: set[str] = set()
    existing_paths: set[str] = set()
    for it in catalog.get("items", []):
        if not isinstance(it, dict):
            continue
        lp = it.get("local_path")
        if lp:
            full = (repo_root / lp) if not Path(lp).is_absolute() else Path(lp)
            if full.is_file():
                existing_paths.add(str(lp).replace("\\", "/").lower())
                if it.get("id"):
                    existing_ids.add(str(it["id"]))
    return existing_ids, existing_paths


def count_existing_in_category(catalog: dict, repo_root: Path, category_rel: str) -> int:
    """Conta quantos itens válidos já existem no catálogo e no disco para uma categoria."""
    target = category_rel.strip("/").lower()
    count = 0
    for it in catalog.get("items", []):
        if not isinstance(it, dict):
            continue
        cat = str(it.get("category") or "").strip("/").lower()
        lp = it.get("local_path") or ""
        if cat == target and lp:
            full = (repo_root / lp) if not Path(lp).is_absolute() else Path(lp)
            if full.is_file():
                count += 1
    return count


def fetch_openverse_batch(
    query: str,
    limit: int,
    category_rel: str,
    sfx_root: Path,
    repo_root: Path,
    catalog: dict,
    skip_existing: bool = False,
) -> tuple[int, int]:
    """Baixa até `limit` áudios CC0 da Openverse para uma categoria. Retorna (novos, pulados)."""
    target_dir = sfx_root / Path(*category_rel.split("/")) if category_rel else sfx_root
    target_dir.mkdir(parents=True, exist_ok=True)

    existing_ids, existing_paths = build_existing_maps(catalog, repo_root)

    if skip_existing and category_rel:
        already_in_cat = count_existing_in_category(catalog, repo_root, category_rel)
        if already_in_cat >= limit:
            print(f"  [SKIP] sfx/{category_rel}/ já possui {already_in_cat} arquivo(s) no catálogo.")
            return 0, already_in_cat

    print(
        f"[Openverse] Buscando query={query!r} "
        f"(source=freesound, license=cc0, limit={limit}, cat={category_rel or 'raiz'})..."
    )
    try:
        payload = fetch_openverse_results(query, page_size=min(max(limit * 4, 15), 50))
    except urllib.error.HTTPError as exc:
        print(f"  [AVISO] HTTP {exc.code} ao consultar Openverse ({query!r}): {exc.reason}", file=sys.stderr)
        return 0, 0
    except urllib.error.URLError as exc:
        print(f"  [AVISO] Falha de rede ao consultar Openverse ({query!r}): {exc.reason}", file=sys.stderr)
        return 0, 0

    results = payload.get("results") or []
    total_found = payload.get("result_count", len(results))
    print(f"  Encontrados {total_found} resultados CC0 no Freesound.")

    downloaded = 0
    skipped = 0
    needed = limit - (count_existing_in_category(catalog, repo_root, category_rel) if (skip_existing and category_rel) else 0)
    if needed <= 0:
        return 0, limit

    for item in results:
        if downloaded >= needed:
            break

        lic = str(item.get("license") or "").lower()
        src = str(item.get("source") or "").lower()
        audio_url = item.get("url") or ""
        if lic != "cc0" or src != "freesound" or not audio_url:
            continue

        item_id = str(item.get("id") or "")
        short_id = sanitize_slug(item_id[:8] if item_id else "audio", max_len=12, fallback="audio")
        title = str(item.get("title") or query).strip()
        slug = sanitize_slug(title, max_len=56, fallback=sanitize_slug(query))
        ext = infer_extension(item)
        filename = f"{slug}_{short_id}{ext}"
        dest_file = target_dir / filename

        try:
            local_path_str = dest_file.relative_to(repo_root).as_posix()
        except ValueError:
            local_path_str = dest_file.as_posix()

        if skip_existing and (
            (item_id and item_id in existing_ids)
            or local_path_str.lower() in existing_paths
        ):
            skipped += 1
            continue

        try:
            size_bytes = download_file(audio_url, dest_file)
        except Exception as exc:
            print(f"  [AVISO] Falha ao baixar '{title}' ({audio_url}): {exc}", file=sys.stderr)
            continue

        duration_ms = item.get("duration")
        duration_s = round(duration_ms / 1000.0, 3) if isinstance(duration_ms, (int, float)) else None

        record = {
            "id": item_id,
            "title": title,
            "tags": extract_tags(item.get("tags")),
            "duration_s": duration_s,
            "duration_ms": duration_ms,
            "license": "cc0",
            "source": "freesound",
            "creator": item.get("creator") or "",
            "category": category_rel,
            "query": query,
            "url": item.get("foreign_landing_url") or audio_url,
            "audio_url": audio_url,
            "local_path": local_path_str,
            "size_bytes": size_bytes,
            "downloaded_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
        upsert_catalog_item(catalog, record)
        if item_id:
            existing_ids.add(item_id)
        existing_paths.add(local_path_str.lower())
        downloaded += 1
        dur_label = f"{duration_s:.2f}s" if duration_s is not None else "?s"
        print(f"  [{downloaded}/{needed}] OK: {local_path_str} ({dur_label}, {size_bytes // 1024} KB) - {title}")

    return downloaded, skipped


def fetch_kenney_pack(
    pack: dict[str, str],
    sfx_root: Path,
    repo_root: Path,
    catalog: dict,
) -> tuple[int, int]:
    """Baixa e extrai um pacote CC0 oficial gratuito do Kenney.nl para sfx/kenney/<slug>/."""
    slug = pack["slug"]
    page_url = pack["page_url"]
    pack_name = pack["name"]
    category_rel = f"kenney/{slug}"
    target_dir = sfx_root / "kenney" / slug

    already = count_existing_in_category(catalog, repo_root, category_rel)
    if already > 0:
        print(f"[Kenney] SKIP: {pack_name} já instalado em sfx/{category_rel}/ ({already} áudios no catálogo).")
        return 0, already

    print(f"[Kenney] Obtendo link CC0 oficial de '{pack_name}' ({page_url})...")
    cj = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

    try:
        page_req = urllib.request.Request(page_url, headers={"User-Agent": USER_AGENT})
        with opener.open(page_req, timeout=25) as resp:
            html = resp.read().decode("utf-8", "replace")

        m = re.search(r"data-download-id=['\"]([a-f0-9]+)['\"]", html, re.I)
        if not m:
            print(f"  [AVISO] Não foi encontrado data-download-id em {page_url}. Pulando pacote Kenney.", file=sys.stderr)
            return 0, 0
        dl_id = m.group(1)

        link_req = urllib.request.Request(
            f"https://kenney.nl/download-link/{dl_id}",
            headers={
                "User-Agent": USER_AGENT,
                "Referer": page_url,
                "Accept": "application/json",
            },
        )
        with opener.open(link_req, timeout=25) as resp:
            link_data = json.loads(resp.read().decode("utf-8"))
        zip_url = link_data.get("url")
        if not zip_url:
            print(f"  [AVISO] Kenney não retornou URL de download para '{pack_name}'. Pulando.", file=sys.stderr)
            return 0, 0

        zip_req = urllib.request.Request(zip_url, headers={"User-Agent": USER_AGENT, "Referer": page_url})
        with opener.open(zip_req, timeout=90) as resp:
            zip_bytes = resp.read()
    except Exception as exc:
        print(f"  [AVISO] Falha/bloqueio ao baixar '{pack_name}' do Kenney.nl ({exc}). Continuando.", file=sys.stderr)
        return 0, 0

    existing_ids, existing_paths = build_existing_maps(catalog, repo_root)
    extracted = 0
    skipped = 0

    try:
        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
            members = [info for info in zf.infolist() if not info.is_dir()]
            target_dir.mkdir(parents=True, exist_ok=True)
            for info in members:
                member_name = info.filename.replace("\\", "/")
                if "/__macosx/" in f"/{member_name.lower()}/" or Path(member_name).name.startswith("._"):
                    continue
                ext = Path(member_name).suffix.lower()
                if ext not in ALLOWED_AUDIO_EXTS:
                    continue

                stem_raw = Path(member_name).stem
                clean_stem = sanitize_slug(stem_raw, max_len=64, fallback="kenney_sfx")
                dest_file = target_dir / f"{clean_stem}{ext}"
                try:
                    local_path_str = dest_file.relative_to(repo_root).as_posix()
                except ValueError:
                    local_path_str = dest_file.as_posix()

                item_id = f"kenney:{slug}:{clean_stem}{ext}"
                if item_id in existing_ids or local_path_str.lower() in existing_paths:
                    skipped += 1
                    continue

                data = zf.read(info)
                if not data:
                    continue
                dest_file.write_bytes(data)

                pretty_title = re.sub(r"[_-]+", " ", stem_raw).strip()
                tag_tokens = [tok for tok in re.split(r"[^a-zA-Z0-9]+", f"{slug} {stem_raw}".lower()) if len(tok) > 1]
                dedup_tags = list(dict.fromkeys(["kenney", "cc0", *tag_tokens]))

                record = {
                    "id": item_id,
                    "title": pretty_title,
                    "tags": dedup_tags,
                    "duration_s": None,
                    "duration_ms": None,
                    "license": "cc0",
                    "source": "kenney",
                    "creator": "Kenney.nl",
                    "category": category_rel,
                    "query": pack_name,
                    "url": page_url,
                    "audio_url": page_url,
                    "local_path": local_path_str,
                    "size_bytes": len(data),
                    "downloaded_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                }
                upsert_catalog_item(catalog, record)
                existing_ids.add(item_id)
                existing_paths.add(local_path_str.lower())
                extracted += 1
    except Exception as exc:
        print(f"  [AVISO] Erro ao extrair ZIP do Kenney '{pack_name}': {exc}. Continuando.", file=sys.stderr)
        return extracted, skipped

    print(f"  [OK] Kenney '{pack_name}': {extracted} áudio(s) extraído(s) em sfx/{category_rel}/.")
    return extracted, skipped


def run_starter_pack(sfx_root: Path, repo_root: Path, catalog: dict, catalog_path: Path) -> int:
    """Executa o download idempotente do pacote starter (Openverse 10 categorias + Kenney CC0)."""
    total_new = 0
    total_skipped = 0

    print("=== PACOTE STARTER SFX CC0 (Openverse Freesound + Kenney.nl) ===")
    for cat_slug, query in STARTER_OPENVERSE_CATEGORIES:
        cat_clean = sanitize_category(cat_slug)
        new_n, skip_n = fetch_openverse_batch(
            query=query,
            limit=STARTER_PER_CATEGORY,
            category_rel=cat_clean,
            sfx_root=sfx_root,
            repo_root=repo_root,
            catalog=catalog,
            skip_existing=True,
        )
        total_new += new_n
        total_skipped += skip_n
        save_catalog(catalog_path, catalog)
        if new_n > 0:
            time.sleep(1.5)

    for pack in KENNEY_PACKS:
        new_n, skip_n = fetch_kenney_pack(pack, sfx_root, repo_root, catalog)
        total_new += new_n
        total_skipped += skip_n
        save_catalog(catalog_path, catalog)

    print(
        f"[Starter concluído] Novos: {total_new} | Pulados (já existentes): {total_skipped} | "
        f"Total no catálogo: {len(catalog.get('items', []))} itens."
    )
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Busca e baixa efeitos sonoros reais gratuitos (CC0) via Openverse API e Kenney.nl."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--query", "-q", help="Termo de busca na Openverse (ex.: 'whoosh', 'ui click', 'impact').")
    group.add_argument(
        "--pack",
        choices=["starter"],
        help="Baixa um pacote curado CC0 idempotente (starter = 10 categorias Openverse + packs Kenney.nl).",
    )
    parser.add_argument("--limit", "-n", type=int, default=3, help="Quantidade máxima de áudios para --query (padrão: 3).")
    parser.add_argument(
        "--category",
        "-c",
        default="",
        help="Subpasta opcional dentro de sfx/ para organizar os arquivos (ex.: 'whoosh', 'ui', 'foley').",
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Diretório base de saída (padrão: pasta sfx/ na raiz do repositório).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent
    sfx_root = Path(args.out_dir).resolve() if args.out_dir else (repo_root / "sfx")
    sfx_root.mkdir(parents=True, exist_ok=True)
    catalog_path = sfx_root / "catalog.json"
    catalog = load_catalog(catalog_path)

    if args.pack == "starter":
        return run_starter_pack(sfx_root, repo_root, catalog, catalog_path)

    if args.limit < 1:
        print("[ERRO] --limit deve ser >= 1.", file=sys.stderr)
        return 2

    category_rel = sanitize_category(args.category)
    downloaded, _ = fetch_openverse_batch(
        query=args.query,
        limit=args.limit,
        category_rel=category_rel,
        sfx_root=sfx_root,
        repo_root=repo_root,
        catalog=catalog,
        skip_existing=False,
    )
    save_catalog(catalog_path, catalog)
    print(
        f"[Concluído] {downloaded} áudio(s) salvo(s). Catálogo atualizado em "
        f"{catalog_path.relative_to(repo_root).as_posix()} (total: {len(catalog['items'])} itens)."
    )
    return 0 if downloaded > 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
