#!/usr/bin/env bash
# يطلع صوراً من الفيديو كل 3 ثوانٍ ويحوّل الكلام إلى نص.
# الاستخدام: video_to_text.sh <ملف الفيديو> <مجلد الإخراج>
set -euo pipefail
IN="$1"; OUT="$2"
mkdir -p "$OUT/frames"

echo "== معلومات الملف"
ffprobe -v error -show_entries format=duration -of default=nw=1 "$IN" || true

echo "== استخراج الصور"
ffmpeg -v error -y -i "$IN" -vf "fps=1/3,scale=720:-2" "$OUT/frames/f_%03d.jpg"
ls "$OUT/frames" | wc -l

echo "== استخراج الصوت"
if ffmpeg -v error -y -i "$IN" -vn -ac 1 -ar 16000 "$OUT/audio.wav" 2>/dev/null; then
  python3 -c "import faster_whisper" 2>/dev/null || pip install -q faster-whisper >/dev/null 2>&1 || true
  python3 -I - "$OUT/audio.wav" "$OUT/transcript.txt" 2>"$OUT/whisper_error.log" <<'PY' || echo "تعذّر تحويل الكلام لنص (غالباً Hugging Face مقفل) - استخدم الصور فقط"
import sys, wave
import numpy as np
from faster_whisper import WhisperModel
# نقرأ ملف wav (16kHz أحادي) مباشرة بدل مكتبة av لتجنب تعارض الإصدارات
with wave.open(sys.argv[1], "rb") as w:
    audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, info = m.transcribe(audio, vad_filter=True)
with open(sys.argv[2], "w", encoding="utf-8") as f:
    f.write(f"# اللغة: {info.language}\n")
    for s in segs:
        f.write(f"[{s.start:6.1f}s] {s.text.strip()}\n")
print("تم: " + sys.argv[2])
PY
else
  echo "لا يوجد صوت في الملف"
fi
