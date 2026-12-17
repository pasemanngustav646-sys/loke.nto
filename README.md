# loke.nto – Lokento Content-Werkstatt

Erstellt TikToks/Reels und Instagram-Beiträge für [lokento.de](https://lokento.de).
Die Arbeitsanweisung steht in [CLAUDE.md](CLAUDE.md).

- `video/` – Video-Engine: `./video/make.sh <NAME> <ausgabe.mp4>` (braucht `<NAME>/spec.json`)
- `posts/` – Instagram-Beiträge im Editorial-Stil: `python3 posts/editorial.py <inhalt.json> <ordner>`
- `weekly/` – Wochenpläne und Verlauf; die fertigen Dateien hängen als GitHub-Release an
- `setup.sh` – installiert die Python-Pakete

Voraussetzungen: ffmpeg, Node mit Playwright/Chromium, Python 3 und ElevenLabs-Zugang (über den Proxy).
