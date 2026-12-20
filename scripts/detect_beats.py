#!/usr/bin/env python3
"""
Detector de BPM, batidas (beats) e picos rítmicos (onsets) usando librosa.

Converte qualquer áudio/vídeo via FFmpeg para WAV mono temporário e gera um JSON
pronto para travar cortes, zooms, transições e entradas de texto no HyperFrames (60fps).

Exemplo:
  .\\.venv\\Scripts\\python.exe scripts/detect_beats.py projects/meu-video/assets/trilha.mp3 -o projects/meu-video/work/beats.json --fps 60
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def extract_mono_wav(src: Path, dst: Path, sr: int = 22050, start: float | None = None, duration: float | None = None) -> None:
    cmd = ["ffmpeg", "-y", "-v", "error"]
    if start is not None and start > 0:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(src)]
    if duration is not None and duration > 0:
        cmd += ["-t", f"{duration:.3f}"]
    cmd += ["-vn", "-ac", "1", "-ar", str(sr), "-f", "wav", str(dst)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg falhou ao extrair áudio de {src}: {res.stderr.strip()}")


def analyze_beats(
    audio_path: Path,
    fps: int = 60,
    beats_per_bar: int = 4,
    start: float | None = None,
    duration: float | None = None,
) -> dict:
    try:
        import librosa
        import numpy as np
    except ImportError as exc:
        raise SystemExit(
            "librosa não encontrado na .venv. Rode .\\scripts\\setup.ps1 ou "
            "'uv pip install --python .venv\\Scripts\\python.exe librosa'."
        ) from exc

    sr = 22050
    with tempfile.TemporaryDirectory(prefix="fc_beats_") as tmpdir:
        wav_path = Path(tmpdir) / "mono.wav"
        extract_mono_wav(audio_path, wav_path, sr=sr, start=start, duration=duration)
        y, sr = librosa.load(str(wav_path), sr=sr, mono=True)

    total_duration = float(len(y) / sr) if len(y) else 0.0
    if total_duration <= 0.1:
        return {
            "source": str(audio_path),
            "duration_s": round(total_duration, 3),
            "fps": fps,
            "bpm": 0.0,
            "beats_per_bar": beats_per_bar,
            "beats_s": [],
            "beat_frames": [],
            "downbeats_s": [],
            "downbeat_frames": [],
            "strong_onsets_s": [],
        }

    onset_env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo, beat_frames_idx = librosa.beat.beat_track(onset_envelope=onset_env, sr=sr)
    bpm_val = float(np.asarray(tempo).reshape(-1)[0]) if np.size(tempo) else 0.0
    beat_times = librosa.frames_to_time(beat_frames_idx, sr=sr).tolist()
    beats_s = [round(float(t), 3) for t in beat_times]
    beat_frames = [int(round(t * fps)) for t in beat_times]

    step = max(1, int(beats_per_bar))
    downbeats_s = [beats_s[i] for i in range(0, len(beats_s), step)]
    downbeat_frames = [beat_frames[i] for i in range(0, len(beat_frames), step)]

    # Picos fortes (drops, impactos, ataques marcantes)
    onset_frames = librosa.onset.onset_detect(
        onset_envelope=onset_env,
        sr=sr,
        backtrack=False,
        pre_max=6,
        post_max=6,
        pre_avg=10,
        post_avg=10,
        delta=0.25,
        wait=10,
    )
    if len(onset_frames):
        strengths = onset_env[onset_frames]
        threshold = float(np.percentile(strengths, 65)) if len(strengths) >= 4 else 0.0
        strong_frames = [int(f) for f, s in zip(onset_frames, strengths) if float(s) >= threshold]
        strong_onsets_s = [round(float(t), 3) for t in librosa.frames_to_time(strong_frames, sr=sr)]
    else:
        strong_onsets_s = []

    return {
        "source": str(audio_path),
        "duration_s": round(total_duration, 3),
        "fps": fps,
        "bpm": round(bpm_val, 2),
        "beats_per_bar": step,
        "beat_count": len(beats_s),
        "beats_s": beats_s,
        "beat_frames": beat_frames,
        "downbeats_s": downbeats_s,
        "downbeat_frames": downbeat_frames,
        "strong_onsets_s": strong_onsets_s,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Detecta BPM, batidas e picos musicais com librosa para sincronizar cortes e motions no HyperFrames."
    )
    parser.add_argument("input", type=Path, help="Arquivo de áudio ou vídeo (.mp3, .wav, .m4a, .mp4)")
    parser.add_argument("-o", "--out", type=Path, help="Caminho do JSON de saída (ex.: projects/<nome>/work/beats.json)")
    parser.add_argument("--fps", type=int, default=60, help="FPS da composição HyperFrames (padrão: 60)")
    parser.add_argument("--beats-per-bar", type=int, default=4, help="Batidas por compasso para marcar downbeats (padrão: 4)")
    parser.add_argument("--start", type=float, default=None, help="Segundo inicial opcional para analisar apenas um trecho")
    parser.add_argument("--duration", type=float, default=None, help="Duração máxima em segundos para analisar")

    args = parser.parse_args()
    if not args.input.is_file():
        print(f"Arquivo não encontrado: {args.input}", file=sys.stderr)
        return 1

    data = analyze_beats(
        args.input,
        fps=args.fps,
        beats_per_bar=args.beats_per_bar,
        start=args.start,
        duration=args.duration,
    )

    payload = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(payload, encoding="utf-8")
        print(f"[OK] Beats salvos em: {args.out}")

    print(
        f"BPM estimado: {data['bpm']} | Duração: {data['duration_s']}s | "
        f"Batidas: {data['beat_count']} | Compassos (downbeats): {len(data['downbeats_s'])} | "
        f"Picos fortes: {len(data['strong_onsets_s'])}"
    )
    if data["downbeats_s"]:
        preview = ", ".join(f"{t:.2f}s" for t in data["downbeats_s"][:8])
        print(f"Primeiros compassos: {preview}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
