#!/usr/bin/env bash
# Installiert die Python-Pakete für die Video-Engine (ffmpeg und Playwright sind in der Umgebung vorhanden).
set -e
pip install -q faster-whisper scipy numpy pillow
