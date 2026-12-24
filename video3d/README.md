# video3d – Videos im 3D-Stil

Handy (Three.js) schwebt über einem Holztisch, Kundengeschichte, Karaoke-Untertitel, 3D-Objekte, Endkarte.

    ./make3d.sh <NAME> /home/user/out/<woche>/video.mp4     # erwartet <NAME>/spec.json

Kette: screens.js (Bildschirme) → ../video/gen.py (Stimme) → ../video/prep.py → words3d.py (Wort-Zeiten)
→ build3d.py → render3d.js (Playwright, lokaler Server, WebGL) → ../video/audio.py → loudnorm → mux.
Testen ohne Stimme: `python3 build3d.py <NAME> --fake && node render3d.js <NAME> preview "2,10,20"`.

Assets: Holz-Textur und HDRI von Poly Haven (CC0), three.js 0.188 (MIT), opentype.js (MIT).
