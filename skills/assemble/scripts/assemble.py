#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghép short hoàn chỉnh: normalize -> xfade chain -> mix audio -> burn caption.
Chạy: python assemble.py <thư_mục_project>   (cần ffmpeg trong PATH)
shots.json: [{"file":"assets/s01.mp4","dur":6.0,"transition":"zoomin","tdur":0.4}, ...]
Tuyến A: 1 entry = bản render liền mạch -> chỉ mux. Tuyến B: N entry -> xfade chain.
ffmpeg cũ (<4.3) không có xfade -> tự fallback ghép cắt cứng + cảnh báo nâng cấp."""
import json, os, re, subprocess, sys

def sh(cmd, cwd):
    print(">>", " ".join(cmd[:5]), "...")
    subprocess.run(cmd, cwd=cwd, check=True)

def ffmpeg_txt(*args):
    return subprocess.run(["ffmpeg", "-hide_banner", *args],
                          capture_output=True, text=True).stdout

def main(p):
    shots = json.load(open(os.path.join(p, "shots.json"), encoding="utf-8"))
    os.makedirs(os.path.join(p, "out"), exist_ok=True)
    os.makedirs(os.path.join(p, "assets"), exist_ok=True)
    # 1) chuẩn hoá mọi clip về 1080x1920@30, bỏ audio gốc
    for i, s in enumerate(shots):
        sh(["ffmpeg", "-y", "-i", s["file"],
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,"
                   "crop=1080:1920,fps=30",
            "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
            "assets/n%02d.mp4" % i], p)
    # 2) ghép: xfade chain nếu có; ffmpeg cũ -> concat cắt cứng (kèm cảnh báo)
    if len(shots) == 1:
        sh(["ffmpeg", "-y", "-i", "assets/n00.mp4", "-c", "copy", "out/picture.mp4"], p)
    elif re.search(r"\bxfade\b", ffmpeg_txt("-filters")):
        help_txt = ffmpeg_txt("-h", "filter=xfade")
        inputs, fc, prev, acc = [], [], "[0:v]", shots[0]["dur"]
        for i in range(len(shots)):
            inputs += ["-i", "assets/n%02d.mp4" % i]
        for k in range(1, len(shots)):
            tr = shots[k].get("transition", "zoomin")
            if not re.search(r"\b%s\b" % tr, help_txt):
                print("CANH BAO: transition '%s' khong co trong ffmpeg nay -> dung 'fade'." % tr)
                tr = "fade"
            td = shots[k].get("tdur", 0.4)
            fc.append("%s[%d:v]xfade=transition=%s:duration=%s:offset=%.3f[v%d]"
                      % (prev, k, tr, td, acc - td, k))
            prev = "[v%d]" % k
            acc += shots[k]["dur"] - td
        fc.append("%sformat=yuv420p[vout]" % prev)
        sh(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(fc),
            "-map", "[vout]", "-c:v", "libx264", "-crf", "16", "out/picture.mp4"], p)
    else:
        print("CANH BAO: ffmpeg qua cu, khong co xfade -> ghep cat cung. "
              "Nang ffmpeg >= 5.1 de co chuyen canh bay (zoomin).")
        with open(os.path.join(p, "assets", "_concat.txt"), "w") as f:
            for i in range(len(shots)):
                f.write("file 'n%02d.mp4'\n" % i)
        sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0",
            "-i", "assets/_concat.txt", "-c", "copy", "out/picture.mp4"], p)
    # 3) mix: voice + nhạc duck 18% + loudnorm -14 LUFS (không có nhạc thì chỉ loudnorm voice)
    voice = "audio/voice.wav"
    if os.path.exists(os.path.join(p, "audio", "music.mp3")):
        af = ("[1:a]volume=0.18[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,"
              "loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        cmd = ["ffmpeg", "-y", "-i", voice, "-i", "audio/music.mp3",
               "-filter_complex", af, "-map", "[a]", "-ar", "48000", "audio/mix.wav"]
    else:
        cmd = ["ffmpeg", "-y", "-i", voice,
               "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "audio/mix.wav"]
    sh(cmd, p)
    # 4) mux hình + tiếng, burn caption nếu có (cwd=p để path ASS khỏi lỗi ổ đĩa Windows)
    cmd = ["ffmpeg", "-y", "-i", "out/picture.mp4", "-i", "audio/mix.wav"]
    if os.path.exists(os.path.join(p, "captions.ass")):
        cmd += ["-vf", "ass=captions.ass"]
    cmd += ["-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-crf", "16",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "out/final.mp4"]
    sh(cmd, p)
    print("OK ->", os.path.join(p, "out", "final.mp4"))

if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    main(sys.argv[1])
