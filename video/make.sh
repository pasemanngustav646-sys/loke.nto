#!/usr/bin/env bash
# Usage: ./make.sh <NAME> <OUTPUT.mp4>
# Erwartet <NAME>/spec.json im Ordner video/. Erzeugt Stimme (ElevenLabs), Bild, Ton und das fertige Video.
set -euo pipefail
cd "$(dirname "$0")"
V=$1; OUT=$2
python3 gen.py "$V"            # Stimme holen + per Whisper pruefen (3 Versuche pro Satz)
python3 prep.py "$V"           # Schneiden, Klang, Zeitplan
python3 build.py "$V"          # Buehne bauen
node render.js "$V" preview "1,3,6,9,12,15,18,21,24,27"   # Vorschaubilder in $V/prev
python3 sheet.py "$V/sheet.jpg" "$V"/prev/*.jpg
node render.js "$V" full       # Bilder rendern
python3 audio.py "$V"          # Musik, Effekte, Mischung
ffmpeg -y -loglevel error -i "$V/mix_raw.wav" -af loudnorm=I=-14:TP=-1:LRA=11 -ar 48000 "$V/mix.wav"
mkdir -p "$(dirname "$OUT")"
ffmpeg -y -loglevel error -i "$V/video_noaudio.mp4" -i "$V/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT"
echo "FERTIG $OUT"
