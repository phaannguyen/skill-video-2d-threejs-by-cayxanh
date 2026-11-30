#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTS tiếng Việt cho mỗi project, hỗ trợ model/voice được người dùng chọn.
Model : gemini-3.8-flash-lite-tts mặc định; GEMINI_TTS_MODEL để đổi khi được phép.
Voice : voice_yq3l7g0sydnd mặc định; GEMINI_TTS_VOICE khi người dùng chọn giọng khác.
Mẫu   : GEMINI_VOICE_SAMPLE, <project>/audio/voice_reference.wav hoặc mẫu P/B kèm skill
API   : POST https://generativelanguage.googleapis.com/v1beta/interactions
Env   : GEMINI_API_KEY (bắt buộc khi chạy thật)

Chạy:
  python tts_generate.py projects/ep01 --dry-run    # in payload, không gọi API
  python tts_generate.py projects/ep01              # sinh từng line -> voice.wav + words.json
  python tts_generate.py projects/ep01 --line 1     # chỉ sinh line id=1
  python tts_generate.py projects/ep01 --calibrate  # đo giọng mẫu đối chiếu
"""
import argparse, base64, hashlib, json, os, re, sys, time, urllib.request, urllib.error, wave
from pathlib import Path

MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-lite-tts")
VOICE = os.environ.get("GEMINI_TTS_VOICE", "voice_yq3l7g0sydnd")
ENDPOINT = os.environ.get(
    "GEMINI_TTS_ENDPOINT",
    "https://generativelanguage.googleapis.com/v1beta/interactions",
)
VOICE_SAMPLE = os.environ.get("GEMINI_VOICE_SAMPLE")
REFERENCE_SAMPLE = Path(__file__).resolve().parents[3] / "assets" / "voice" / "pb-fast-story.wav"
DEFAULT_STYLE = (
    "Read the exact Vietnamese text as casual, fast everyday speech to a friend. "
    "Keep a quick, steady cadence and link phrases smoothly, including questions and lists. "
    "Use only very short natural breaths at sentence boundaries. Keep expressive pitch variation "
    "small while preserving Vietnamese lexical tones. Give numbers and keywords the same light "
    "weight as nearby words. No dramatic emphasis, pitch jumps, drawn-out endings, or announcer voice."
)


def effective_style(line):
    style = (line.get("style") or "").strip()
    return style if style.casefold() not in {"", "natural"} else DEFAULT_STYLE


def build_payload(line):
    """Dùng speech metadata trên 3.8; model cũ không hỗ trợ trường này."""
    content = {"type": "text", "text": line["text"]}
    if MODEL.startswith("gemini-3.8"):
        content["annotations"] = [{"type": "speech_metadata", "style": effective_style(line)}]
    return {
        "model": MODEL,
        "input": [
            {
                "type": "user_input",
                "content": [
                    content
                ],
            }
        ],
        "response_format": {"type": "audio"},
        "generation_config": {
            "speech_config": [{"voice": VOICE}]
        },
    }


def call_api(payload, api_key, retries=3):
    data = json.dumps(payload).encode("utf-8")
    for attempt in range(retries):
        req = urllib.request.Request(
            ENDPOINT, data=data, method="POST",
            headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        )
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            if e.code in (500, 503) and attempt < retries - 1:
                time.sleep(2 * (2 ** attempt))
                continue
            raise SystemExit("HTTP %s: %s" % (e.code, body[:600]))
    raise SystemExit("Hết số lần retry.")


def extract_wav(body):
    """Interactions REST: audio base64 nằm ở steps[].content[] (model_output / type=audio).
    Unary mặc định audio/wav (RIFF 24kHz mono 16-bit) — KHÔNG tự thêm header WAV."""
    if body.get("error"):
        raise SystemExit("API trả lỗi: %s" % json.dumps(body["error"], ensure_ascii=False)[:400])
    if "status" in body and body["status"] != "completed":
        raise SystemExit("Interaction chưa completed (status=%s) — không decode audio." % body.get("status"))
    blocks = [
        it
        for st in body.get("steps", [])
        if st.get("type") == "model_output"
        for it in st.get("content", [])
        if it.get("type") == "audio"
    ]
    if not blocks:
        raise SystemExit("Không thấy audio block trong steps[].content[] — kiểm tra response.")
    a = blocks[-1]
    mime = a.get("mime_type", "audio/wav")
    if mime not in ("audio/wav", "audio/x-wav"):
        raise SystemExit("MIME không phải WAV (%s) — xử lý theo MIME thật, đừng đổi đuôi." % mime)
    raw = base64.b64decode(a["data"].strip(), validate=True)
    if raw[:4] != b"RIFF" or raw[8:12] != b"WAVE":
        raise SystemExit("Payload không phải RIFF/WAVE — dừng, không ghi file lỗi.")
    return raw


def wav_duration(path):
    with wave.open(path, "rb") as w:
        return w.getnframes() / float(w.getframerate())


def write_audio_metadata(path, line):
    stem = os.path.splitext(path)[0]
    text_hash = hashlib.sha256(line["text"].encode("utf-8")).hexdigest()
    with open(stem + ".sha256", "w", encoding="ascii") as f:
        f.write(text_hash)
    with open(stem + ".tts.json", "w", encoding="utf-8") as f:
        json.dump({
            "text_sha256": text_hash,
            "model": MODEL,
            "voice": VOICE,
            "style": effective_style(line),
        }, f, ensure_ascii=False, indent=2)


def concat_wavs(paths, out_path):
    """Ghép WAV bằng module wave (đọc frames, bỏ header thừa) — không cần ffmpeg."""
    params, frames = None, []
    for p in paths:
        with wave.open(p, "rb") as w:
            if params is None:
                params = w.getparams()
            elif (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (
                params.nchannels, params.sampwidth, params.framerate):
                raise SystemExit("WAV khác định dạng (%s) — không ghép được, kiểm tra lại." % p)
            frames.append(w.readframes(w.getnframes()))
    with wave.open(out_path, "wb") as out:
        out.setparams(params)
        for f in frames:
            out.writeframes(f)


def clean_tokens(text):
    """Tách âm tiết tiếng Việt để ước lượng timing; bỏ tag <...> và dấu câu."""
    text = re.sub(r"<[^>]+>", " ", text)
    return [t for t in (re.sub(r"[^\wÀ-ỹĐđ]", " ", w).strip() for w in text.split()) if t]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Gemini TTS tiếng Việt với model và voice được chọn")
    ap.add_argument("project", help="thư mục project, vd projects/ep01")
    ap.add_argument("--dry-run", action="store_true", help="in payload, không gọi API")
    ap.add_argument("--line", type=int, default=None, help="chỉ sinh line có id này")
    ap.add_argument("--calibrate", action="store_true", help="đo giọng mẫu đối chiếu")
    args = ap.parse_args()
    p = args.project

    if args.calibrate:
        for cand in (VOICE_SAMPLE, os.path.join(p, "audio", "voice_reference.wav"), REFERENCE_SAMPLE):
            if cand and os.path.exists(cand):
                with wave.open(os.fspath(cand), "rb") as w:
                    d = w.getnframes() / float(w.getframerate())
                    print("Giọng mẫu: %s | %.2fs | %dHz | %d kênh" % (
                        cand, d, w.getframerate(), w.getnchannels()))
                return
        raise SystemExit("Không tìm thấy WAV tham chiếu theo project, môi trường hoặc trong skill.")

    sj = os.path.join(p, "script.json")
    if not os.path.exists(sj):
        raise SystemExit("Thiếu script.json — chạy skill script-doctor trước (bước 2 README).")
    script = json.load(open(sj, encoding="utf-8"))
    lines = script["lines"]
    if args.line is not None:
        lines = [l for l in lines if l["id"] == args.line]
        if not lines:
            raise SystemExit("Không có line id=%s" % args.line)

    if args.dry_run:
        for l in lines:
            print(json.dumps(build_payload(l), ensure_ascii=False, indent=2))
        print("[dry-run] %d line — không gọi API." % len(lines))
        return

    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        raise SystemExit("Thiếu GEMINI_API_KEY. Đặt: set GEMINI_API_KEY=... (Windows CMD)")

    adir = os.path.join(p, "audio")
    os.makedirs(adir, exist_ok=True)
    if args.line is not None:
        l = lines[0]
        out = os.path.join(adir, "vo-s%s-raw.wav" % l["id"])
        raw = extract_wav(call_api(build_payload(l), key))
        with open(out, "wb") as f:
            f.write(raw)
        write_audio_metadata(out, l)
        print("OK line %s: %.2fs -> %s" % (l["id"], wav_duration(out), out))
        print("Chạy lại không có --line để ghép voice.wav và tạo words.json từ mọi line.")
        return
    wjson = {"estimated": True, "lines": [], "words": []}
    t = 0.0
    paths = []
    models_path = os.path.join(adir, "tts-models.json")
    known_data = json.load(open(models_path, encoding="utf-8")) if os.path.exists(models_path) else {}
    if known_data.get("voice") and known_data["voice"] != VOICE:
        raise SystemExit("WAV hiện có thuộc voice khác; dùng project riêng hoặc tạo lại audio.")
    known_models = known_data.get("lines", {})
    line_models = {}
    for l in lines:
        out = os.path.join(adir, "vo-s%s-raw.wav" % l["id"])
        sidecar = os.path.splitext(out)[0] + ".sha256"
        metadata_path = os.path.splitext(out)[0] + ".tts.json"
        expected = hashlib.sha256(l["text"].encode("utf-8")).hexdigest()
        if os.path.exists(out) and (not os.path.exists(sidecar) or open(sidecar, encoding="ascii").read().strip() != expected):
            raise SystemExit("WAV đã có nhưng không khớp lời thoại hiện tại: %s" % out)
        recorded_model = known_models.get(str(l["id"]), "unknown")
        if os.path.exists(out) and os.path.exists(metadata_path):
            metadata = json.load(open(metadata_path, encoding="utf-8"))
            if (metadata.get("voice") != VOICE or metadata.get("text_sha256") != expected
                    or metadata.get("style") != effective_style(l)):
                raise SystemExit("WAV đã có nhưng khác voice, style hoặc lời thoại: %s" % out)
            recorded_model = metadata.get("model", "unknown")
        if not os.path.exists(out):
            body = call_api(build_payload(l), key)
            with open(out, "wb") as f:
                f.write(extract_wav(body))
            write_audio_metadata(out, l)
            recorded_model = MODEL
        line_models[str(l["id"])] = recorded_model
        dur = wav_duration(out)
        paths.append(out)
        wjson["lines"].append({"id": l["id"], "start": round(t, 3), "end": round(t + dur, 3)})
        toks = clean_tokens(l["text"])
        if toks:
            per = dur / len(toks)
            for i, tok in enumerate(toks):
                wjson["words"].append({
                    "word": tok, "line_id": l["id"],
                    "start": round(t + i * per, 3), "end": round(t + (i + 1) * per, 3),
                })
        t += dur
        print("OK line %s: %.2fs -> %s" % (l["id"], dur, out))

    voice = os.path.join(adir, "voice.wav")
    concat_wavs(paths, voice)
    with open(models_path, "w", encoding="utf-8") as f:
        json.dump({"voice": VOICE, "lines": line_models}, f, ensure_ascii=False, indent=2)
    json.dump(wjson, open(os.path.join(p, "words.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print("Tổng: %.2fs | voice.wav + words.json (timing từ = ƯỚC LƯỢNG, phải align/chỉnh tay)." % t)


if __name__ == "__main__":
    main()
