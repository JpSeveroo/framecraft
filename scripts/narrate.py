#!/usr/bin/env python3
"""Geração de narração por IA em Português (BR) com Gemini 3.1 Flash TTS e fallback edge-tts.

Lê automaticamente o arquivo `.env` na raiz do repositório (sem depender de python-dotenv).

Exemplos:
  .\\.venv\\Scripts\\python.exe scripts/narrate.py --text "Bem-vindos!" --out voz.wav --engine gemini --style "tom entusiasmado e claro"
  .\\.venv\\Scripts\\python.exe scripts/narrate.py --text "Bem-vindos!" --out voz.mp3 --engine edge --srt voz.srt
  .\\.venv\\Scripts\\python.exe scripts/narrate.py --text-file roteiro.txt --out voz.mp3 --engine auto
"""

from __future__ import annotations

import argparse
import asyncio
import base64
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

DEFAULT_GEMINI_MODEL = "gemini-3.8-flash-tts"
DEFAULT_GEMINI_VOICE = "Kore"
DEFAULT_EDGE_VOICE = "pt-BR-AntonioNeural"
DEFAULT_STYLE = "Fale em português brasileiro natural, claro, expressivo e com ritmo fluido de apresentador."


def load_dotenv_file(env_path: Path) -> dict[str, str]:
    """Faz parse simples de um arquivo .env (KEY=VALUE), ignorando comentários e linhas vazias."""
    values: dict[str, str] = {}
    if not env_path.is_file():
        return values
    try:
        content = env_path.read_text(encoding="utf-8-sig")
    except OSError:
        return values

    for raw_line in content.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].strip()
        if "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        if key:
            values[key] = val
    return values


def resolve_gemini_api_key(repo_root: Path) -> str:
    """Resolve GEMINI_API_KEY a partir do .env da raiz (prioritário) ou variável de ambiente."""
    dotenv_vals = load_dotenv_file(repo_root / ".env")
    key = dotenv_vals.get("GEMINI_API_KEY", "").strip()
    if key:
        return key
    return os.environ.get("GEMINI_API_KEY", "").strip()


def convert_audio_with_ffmpeg(src_path: Path, dst_path: Path) -> None:
    """Converte áudio entre formatos (ex.: WAV -> MP3 ou MP3 -> WAV) via FFmpeg."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError(
            f"FFmpeg não encontrado no PATH para converter {src_path.suffix} para {dst_path.suffix}."
        )
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-i", str(src_path)]
    ext = dst_path.suffix.lower()
    if ext == ".mp3":
        cmd += ["-c:a", "libmp3lame", "-q:a", "2"]
    elif ext == ".wav":
        cmd += ["-c:a", "pcm_s16le", "-ar", "48000"]
    elif ext in {".m4a", ".aac"}:
        cmd += ["-c:a", "aac", "-b:a", "192k"]
    cmd.append(str(dst_path))
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg falhou ao converter áudio: {proc.stderr.strip()}")


def write_pcm_wav(pcm_bytes: bytes, wav_path: Path, sample_rate: int = 24000, channels: int = 1) -> None:
    """Escreve PCM linear 16-bit em arquivo WAV."""
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm_bytes)


def save_audio_payload(audio_bytes: bytes, mime_type: str, out_path: Path) -> None:
    """Salva payload de áudio (WAV, MP3 ou PCM L16) respeitando a extensão de out_path."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    mime = (mime_type or "").lower()
    is_wav = audio_bytes[:4] == b"RIFF" or "wav" in mime
    is_mp3 = "mpeg" in mime or "mp3" in mime
    out_ext = out_path.suffix.lower() or ".wav"

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_dir_p = Path(tmpdir)
        if is_wav:
            src = tmp_dir_p / "gemini.wav"
            src.write_bytes(audio_bytes)
        elif is_mp3:
            src = tmp_dir_p / "gemini.mp3"
            src.write_bytes(audio_bytes)
        else:
            # PCM raw (padrão Gemini TTS: audio/L16;rate=24000)
            rate = 24000
            for part in mime.split(";"):
                part = part.strip()
                if part.startswith("rate="):
                    try:
                        rate = int(part.split("=", 1)[1])
                    except ValueError:
                        pass
            src = tmp_dir_p / "gemini.wav"
            write_pcm_wav(audio_bytes, src, sample_rate=rate, channels=1)

        if src.suffix.lower() == out_ext:
            shutil.copyfile(src, out_path)
        else:
            convert_audio_with_ffmpeg(src, out_path)


def synthesize_gemini(
    text: str,
    out_path: Path,
    api_key: str,
    voice: str,
    style: str,
    model: str,
) -> None:
    """Gera áudio usando Gemini TTS via API oficial Interactions (google-genai SDK)."""
    try:
        from google import genai
    except ImportError as exc:
        raise RuntimeError(
            "Pacote 'google-genai' não está instalado na .venv. "
            "Instale com: uv pip install --python .\\.venv\\Scripts\\python.exe google-genai"
        ) from exc

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
    style_clean = (style or "").strip()

    def _call_interactions(use_model: str, use_annotations: bool):
        content_item: dict = {"type": "text", "text": text.strip()}
        if use_annotations and style_clean:
            content_item["annotations"] = [
                {"type": "speech_metadata", "style": style_clean}
            ]
        elif (not use_annotations) and style_clean:
            content_item["text"] = f"{style_clean}\n\n{text.strip()}"

        return client.interactions.create(
            model=use_model,
            input=[{"type": "user_input", "content": [content_item]}],
            response_format={"type": "audio"},
            generation_config={"speech_config": [{"voice": voice}]},
        )

    # Modelos Gemini 3.8 TTS suportam speech_metadata; modelos 3.1/2.5 preview usam texto direto
    supports_metadata = "3.8" in model
    try:
        interaction = _call_interactions(model, use_annotations=supports_metadata)
    except Exception as err:
        if "speech metadata" in str(err).lower() or "speech annotations" in str(err).lower():
            interaction = _call_interactions(model, use_annotations=False)
        else:
            raise

    out_audio = getattr(interaction, "output_audio", None)
    if not out_audio or not getattr(out_audio, "data", None):
        raise RuntimeError(f"A API do Gemini ({model}) não retornou dados de áudio na resposta.")

    raw_data = out_audio.data
    audio_bytes = base64.b64decode(raw_data) if isinstance(raw_data, str) else bytes(raw_data)
    mime_type = getattr(out_audio, "mime_type", None) or "audio/wav"
    save_audio_payload(audio_bytes, mime_type, out_path)


async def _run_edge_tts(text: str, mp3_path: Path, voice: str, srt_path: Path | None) -> None:
    import edge_tts

    communicate = edge_tts.Communicate(text=text.strip(), voice=voice)
    submaker = edge_tts.SubMaker() if srt_path else None
    mp3_path.parent.mkdir(parents=True, exist_ok=True)

    with mp3_path.open("wb") as audio_file:
        async for chunk in communicate.stream():
            ctype = chunk.get("type")
            if ctype == "audio":
                audio_file.write(chunk["data"])
            elif submaker is not None and ctype in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)

    if srt_path and submaker is not None:
        srt_path.parent.mkdir(parents=True, exist_ok=True)
        srt_path.write_text(submaker.get_srt(), encoding="utf-8")


def synthesize_edge(text: str, out_path: Path, voice: str, srt_path: Path | None) -> None:
    """Gera áudio (e SRT opcional) usando edge-tts sem necessidade de API key."""
    try:
        import edge_tts  # noqa: F401
    except ImportError as exc:
        raise RuntimeError(
            "Pacote 'edge-tts' não está instalado na .venv. "
            "Instale com: uv pip install --python .\\.venv\\Scripts\\python.exe edge-tts"
        ) from exc

    out_ext = out_path.suffix.lower() or ".mp3"
    if out_ext == ".mp3":
        asyncio.run(_run_edge_tts(text, out_path, voice, srt_path))
    else:
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_mp3 = Path(tmpdir) / "edge_out.mp3"
            asyncio.run(_run_edge_tts(text, tmp_mp3, voice, srt_path))
            convert_audio_with_ffmpeg(tmp_mp3, out_path)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gera narração PT-BR com Gemini 3.1 Flash TTS (padrão) e fallback edge-tts."
    )
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="Texto direto da narração.")
    src.add_argument("--text-file", help="Caminho para arquivo .txt/.md com o texto da narração.")
    parser.add_argument("--out", required=True, help="Caminho do arquivo de áudio de saída (ex.: voz.mp3 ou voz.wav).")
    parser.add_argument(
        "--engine",
        choices=["gemini", "edge", "auto"],
        default="gemini",
        help="Engine de síntese: gemini (padrão), edge (sem API key) ou auto (Gemini com fallback automático para edge).",
    )
    parser.add_argument(
        "--voice",
        default="",
        help=(
            f"Voz desejada. Padrão: '{DEFAULT_GEMINI_VOICE}' (gemini) ou '{DEFAULT_EDGE_VOICE}' (edge; "
            "outras PT-BR: pt-BR-FranciscaNeural, pt-BR-ThalitaMultilingualNeural)."
        ),
    )
    parser.add_argument(
        "--style",
        default=DEFAULT_STYLE,
        help="Instrução de tom/emoção/ritmo usada pelo Gemini 3.1 Flash TTS.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_GEMINI_MODEL,
        help=f"Código do modelo Gemini TTS (padrão: {DEFAULT_GEMINI_MODEL}).",
    )
    parser.add_argument(
        "--srt",
        default="",
        help="Caminho opcional para salvar legendas .srt sincronizadas (suportado no edge-tts).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent

    if args.text_file:
        tf = Path(args.text_file)
        if not tf.is_file():
            print(f"[ERRO] Arquivo de texto não encontrado: {tf}", file=sys.stderr)
            return 2
        text = tf.read_text(encoding="utf-8-sig").strip()
    else:
        text = (args.text or "").strip()

    if not text:
        print("[ERRO] O texto da narração está vazio.", file=sys.stderr)
        return 2

    out_path = Path(args.out)
    srt_path = Path(args.srt) if args.srt else None
    api_key = resolve_gemini_api_key(repo_root)

    gemini_voice = args.voice.strip() or DEFAULT_GEMINI_VOICE
    edge_voice = args.voice.strip() or DEFAULT_EDGE_VOICE
    # Se o usuário passou uma voz padrão do Gemini mas caiu no fallback edge, usa voz PT-BR do edge
    if args.engine == "auto" and args.voice.strip() and not args.voice.strip().lower().startswith("pt-"):
        edge_voice = DEFAULT_EDGE_VOICE

    if args.engine == "gemini":
        if not api_key:
            print(
                "[ACTION_REQUIRED] GEMINI_API_KEY não configurada no .env. "
                "Peça ao usuário para colar sua chave gratuita do Google AI Studio "
                "(https://aistudio.google.com/) no arquivo .env ou rode novamente com "
                "--engine edge como fallback.",
                file=sys.stderr,
            )
            return 3
        try:
            print(f"[narrate] Engine: gemini ({args.model}, voz={gemini_voice})...")
            synthesize_gemini(text, out_path, api_key, gemini_voice, args.style, args.model)
            if srt_path:
                print(
                    "[AVISO] --srt direto só é gerado no edge-tts; para legendas do áudio Gemini, "
                    "use scripts/transcribe.py após gerar a narração.",
                    file=sys.stderr,
                )
            print(f"[OK] Narração gerada (engine=gemini): {out_path} ({out_path.stat().st_size} bytes)")
            return 0
        except Exception as exc:
            print(
                f"[ERRO] Falha no Gemini TTS ({exc}). "
                "Verifique sua GEMINI_API_KEY/cota ou rode com --engine edge como fallback.",
                file=sys.stderr,
            )
            return 1

    if args.engine == "auto":
        if api_key:
            try:
                print(f"[narrate] Engine: auto -> tentando gemini ({args.model}, voz={gemini_voice})...")
                synthesize_gemini(text, out_path, api_key, gemini_voice, args.style, args.model)
                print(f"[OK] Narração gerada (engine=gemini): {out_path} ({out_path.stat().st_size} bytes)")
                return 0
            except Exception as exc:
                print(
                    f"[AVISO] Gemini TTS falhou ({exc}). Acionando fallback automático para edge-tts...",
                    file=sys.stderr,
                )
        else:
            print(
                "[AVISO] GEMINI_API_KEY vazia/ausente no .env. Acionando fallback automático para edge-tts...",
                file=sys.stderr,
            )

        try:
            print(f"[narrate] Engine: edge (fallback automático, voz={edge_voice})...")
            synthesize_edge(text, out_path, edge_voice, srt_path)
            msg = f"[OK] Narração gerada (engine=edge-fallback): {out_path} ({out_path.stat().st_size} bytes)"
            if srt_path and srt_path.is_file():
                msg += f" | SRT: {srt_path}"
            print(msg)
            return 0
        except Exception as exc:
            print(f"[ERRO] Fallback edge-tts também falhou: {exc}", file=sys.stderr)
            return 1

    # Modo --engine edge
    try:
        print(f"[narrate] Engine: edge (voz={edge_voice})...")
        synthesize_edge(text, out_path, edge_voice, srt_path)
        msg = f"[OK] Narração gerada (engine=edge): {out_path} ({out_path.stat().st_size} bytes)"
        if srt_path and srt_path.is_file():
            msg += f" | SRT: {srt_path}"
        print(msg)
        return 0
    except Exception as exc:
        print(f"[ERRO] Falha no edge-tts: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
