#!/usr/bin/env bash
# 3D-Videos im Stil "Handy auf Holztisch" (Standard ab 12/2026).
# Usage: ./make3d.sh <NAME> <OUTPUT.mp4>   – erwartet video3d/<NAME>/spec.json (Vorlage: specs/werkstatt.json)
set -euo pipefail
cd "$(dirname "$0")"
V=$1; OUT=$2
cp ../video/reuse_d1.wav ../video/reuse_d2.wav .
node screens.js "$V"                 # Handy-Bildschirme (HTML -> PNG)
python3 ../video/gen.py "$V"         # Stimme (ElevenLabs) + Whisper-Pruefung
python3 ../video/prep.py "$V"        # Schnitt, Klang, Zeitplan (tempo/tighten aus spec)
python3 words3d.py "$V"              # Wort-Zeitstempel fuer Karaoke-Untertitel
python3 build3d.py "$V"              # Buehne bauen
node render3d.js "$V" preview "2,6,10,14,18,22,26,30,34,38"
python3 ../video/sheet.py "$V/sheet.jpg" "$V"/prev/*.jpg
node render3d.js "$V" full           # ca. 1 s pro Bild
python3 ../video/audio.py "$V"
ffmpeg -y -loglevel error -i "$V/mix_raw.wav" -af loudnorm=I=-14:TP=-1:LRA=11 -ar 48000 "$V/mix.wav"
mkdir -p "$(dirname "$OUT")"
ffmpeg -y -loglevel error -i "$V/video_noaudio.mp4" -i "$V/mix.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT"
echo "FERTIG $OUT"
