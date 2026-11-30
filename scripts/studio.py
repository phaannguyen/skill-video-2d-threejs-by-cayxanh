"""Initialize, prepare and render a portable Toon Shorts project."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import wave

SKILL = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def prepare(root, regenerate=True):
    script = read(root / "script.json")
    lines = script["lines"]
    ids = [line["id"] for line in lines]
    if not ids or any(type(line_id) is not int for line_id in ids) or len(set(ids)) != len(ids):
        raise ValueError("script.json needs unique integer line IDs.")
    verbatim = " ".join((root / "script.txt").read_text(encoding="utf-8-sig").split())
    if verbatim != " ".join(" ".join(line["text"].split()) for line in lines):
        raise ValueError("script.json does not match script.txt.")
    if regenerate:
        for name in ("prepare_timeline.py", "make_cues.py"):
            subprocess.run([sys.executable, str(SKILL / "scripts" / name), str(root)], check=True)
    timeline = read(root / "timeline.json")
    captions = read(root / "captions.json")
    cursor = 0
    for caption in captions:
        if caption["from"] != cursor or caption["to"] <= cursor:
            raise ValueError("Caption gap, overlap or zero-length caption.")
        cursor = caption["to"]
    if cursor != timeline["durationInFrames"] or [c["text"] for c in captions] != verbatim.split():
        raise ValueError("Captions do not cover the full script and timeline.")
    return timeline


def render(root, command, jobs, frame):
    timeline = prepare(root, regenerate=False)
    out = root / "out"
    out.mkdir(exist_ok=True)
    cli = root / "node_modules/@remotion/cli/remotion-cli.js"
    if not cli.is_file():
        raise ValueError("Run npm ci in the new project first.")
    if command == "final":
        lines = {line["id"]: line["text"] for line in read(root / "script.json")["lines"]}
        for line in timeline["lines"]:
            if not line["voiced"]:
                raise ValueError(f"Narration WAV missing for line {line['id']}. Use preview.")
            path = root / "audio" / f"vo-s{line['id']}-raw.wav"
            if path.with_suffix(".sha256").read_text(encoding="ascii").strip() != hashlib.sha256(
                lines[line["id"]].encode("utf-8")
            ).hexdigest():
                raise ValueError(f"Narration text changed for line {line['id']}.")
            with wave.open(str(path), "rb") as wav:
                data = wav.readframes(wav.getnframes())
                quiet_byte = 128 if wav.getsampwidth() == 1 else 0
                if not data or all(byte == quiet_byte for byte in data):
                    raise ValueError(f"Narration WAV is silent for line {line['id']}.")
    if command != "still" and not shutil.which("ffprobe"):
        raise ValueError("ffprobe is required to verify the video file.")
    temp = root / ".render-temp"
    temp.mkdir(exist_ok=True)
    env = {**os.environ, "TEMP": str(temp), "TMP": str(temp), "TMPDIR": str(temp)}
    base = ["node", str(cli)]
    with tempfile.TemporaryDirectory(prefix="render-", dir=out) as staging:
        if command == "still":
            if not 0 <= frame < timeline["durationInFrames"]:
                raise ValueError("Frame outside timeline.")
            output = f"still-{frame}.png"
            pending = Path(staging) / output
            args = ["still", "src/index.jsx", "Main", str(pending), f"--frame={frame}", "--scale=0.5"]
        else:
            output = f"{command}.mp4"
            pending = Path(staging) / output
            args = ["render", "src/index.jsx", "Main", str(pending), "--codec=h264",
                    f"--concurrency={jobs}"]
            if command == "preview":
                args += ["--scale=0.5"]
        result = subprocess.run(base + args, cwd=root, env=env)
        # On Windows the CLI can exit during cleanup after writing a complete file.
        cleanup_failure = os.name == "nt" and result.returncode & 0xFFFFFFFF == 0xC0000409
        if result.returncode and (not cleanup_failure or not pending.is_file()):
            result.check_returncode()
        if command == "still":
            data = pending.read_bytes()
            if not (data.startswith(b"\x89PNG\r\n\x1a\n") and data.endswith(b"IEND\xaeB\x60\x82")):
                raise ValueError("Render did not write a complete PNG.")
        else:
            verify_video(pending, timeline, command)
        pending.replace(out / output)
        print(f"Verified out/{output}. Complete visual and listening review per README.")


def verify_video(path, timeline, command):
    report = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], text=True))
    video = next((s for s in report["streams"] if s["codec_type"] == "video"), {})
    audio = next((s for s in report["streams"] if s["codec_type"] == "audio"), {})
    target = timeline["durationInFrames"] / timeline["fps"]
    width, height = (1080, 1920) if command == "final" else (540, 960)
    if (video.get("width"), video.get("height"), video.get("r_frame_rate")) != (width, height, "30/1"):
        raise ValueError("Unexpected video dimensions or frame rate.")
    tolerance = 1 / timeline["fps"] + 0.025  # one frame plus AAC padding
    if any(abs(float(s.get("duration", 0)) - target) > tolerance for s in (audio, video)):
        raise ValueError("Audio or video stream duration does not match the timeline.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["init", "prepare", "still", "preview", "final"])
    parser.add_argument("project", type=Path)
    parser.add_argument("--frame", type=int, default=0)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    root = args.project.resolve()
    try:
        if args.command == "init":
            shutil.copytree(SKILL / "assets" / "starter", root)
        elif args.command == "prepare":
            prepare(root)
        else:
            render(root, args.command, args.jobs, args.frame)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Studio: {error}\n")


if __name__ == "__main__":
    main()
