#!/usr/bin/env python3
"""Build a one-word caption timeline from exact script WAVs (or a marked preview)."""
import argparse
import hashlib
import json
import math
import wave
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("project", type=Path)
parser.add_argument("--fps", type=int, default=30)
args = parser.parse_args()
root = args.project.resolve()
fps = args.fps
lines = json.loads((root / "script.json").read_text(encoding="utf-8"))["lines"]
audio = root / "audio"
audio.mkdir(exist_ok=True)
public = root / "public"
public.mkdir(exist_ok=True)

timeline, captions, words, line_times, pcm_parts = [], [], [], [], []
frame = 0
format_signature = None
missing = []
for line in lines:
    text = line["text"]
    tokens = text.split()
    if not tokens:
        raise ValueError(f"Empty speech line: {line['id']}")
    path = audio / f"vo-s{line['id']}-raw.wav"
    voiced = path.exists()
    if voiced:
        expected = hashlib.sha256(text.encode("utf-8")).hexdigest()
        sidecar = path.with_suffix(".sha256")
        if not sidecar.exists() or sidecar.read_text(encoding="ascii").strip() != expected:
            raise ValueError(f"WAV text hash mismatch: {path}")
        with wave.open(str(path), "rb") as wav:
            signature = (wav.getnchannels(), wav.getsampwidth(), wav.getframerate())
            if format_signature is None:
                format_signature = signature
            elif signature != format_signature:
                raise ValueError(f"WAV format mismatch: {path}")
            pcm = wav.readframes(wav.getnframes())
            duration = wav.getnframes() / wav.getframerate()
    else:
        missing.append(line["id"])
        pcm = None
        duration = max(3.0, len(tokens) / 3.6)
    count = max(len(tokens), math.ceil(duration * fps))
    start = frame
    end = frame + count
    timeline.append({"id": line["id"], "from": start, "to": end, "voiced": voiced})
    line_times.append({"id": line["id"], "start": start / fps, "end": end / fps, "voiced": voiced})
    pcm_parts.append(pcm)
    for i, token in enumerate(tokens):
        word_start = start + round(i * count / len(tokens))
        word_end = start + round((i + 1) * count / len(tokens))
        word_end = max(word_start + 1, word_end)
        captions.append({"from": word_start, "to": word_end, "text": token})
        words.append({
            "word": token, "line_id": line["id"],
            "start": word_start / fps, "end": word_end / fps,
        })
    frame = end

if format_signature is None:
    format_signature = (1, 2, 24000)
with wave.open(str(audio / "voice.wav"), "wb") as out:
    out.setnchannels(format_signature[0])
    out.setsampwidth(format_signature[1])
    out.setframerate(format_signature[2])
    bytes_per_sample_frame = format_signature[0] * format_signature[1]
    for item, pcm in zip(timeline, pcm_parts):
        # Pad to the same frame boundary the captions use, so rounding never
        # accumulates into caption/voice drift over many narration segments.
        samples = round(item["to"] * format_signature[2] / fps) - round(item["from"] * format_signature[2] / fps)
        pcm = pcm or b""
        silence = (b"\x80" if format_signature[1] == 1 else bytes(format_signature[1])) * format_signature[0]
        out.writeframes(pcm + silence * (samples - len(pcm) // bytes_per_sample_frame))
(public / "voice.wav").write_bytes((audio / "voice.wav").read_bytes())
(root / "timeline.json").write_text(json.dumps({
    "fps": fps, "durationInFrames": frame, "lines": timeline,
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(root / "timing.json").write_text(json.dumps({
    "timing_status": "measured" if not missing else "provisional",
    "duration_ms": round(frame * 1000 / fps),
    "lines": [{
        "id": item["id"],
        "start_ms": round(item["start"] * 1000),
        "end_ms": round(item["end"] * 1000),
        "voiced": item["voiced"],
    } for item in line_times],
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(root / "captions.json").write_text(json.dumps(captions, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(root / "words.json").write_text(json.dumps({
    "estimated": True, "lines": line_times, "words": words,
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"frames={frame} seconds={frame/fps:.2f} captions={len(captions)} missing_wav={missing}")
