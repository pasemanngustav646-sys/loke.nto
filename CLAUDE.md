# Lokento Social – Arbeitsanweisung für Claude

Dieses Repository ist die Content-Werkstatt von **Lokento** (lokento.de). Lokento baut Webseiten für
Betriebe vor Ort und richtet ihr Google-Unternehmensprofil ein. Hier entstehen TikToks/Reels
und Instagram-Beiträge. Jede Woche läuft eine geplante Aufgabe, die neue Inhalte erstellt.

## Wochenablauf (geplante Aufgabe)

1. **Planen:** Lies `weekly/verlauf.md` und wiederhole kein Thema der letzten 6 Wochen.
   Plane **mindestens 3 Videos** im 3D-Stil (Montag, Mittwoch, Freitag, je 13:00 Uhr; TikTok + Instagram Reels
   in einem Taisly-Post) und **2 Instagram-Beiträge** zum Durchwischen (Dienstag und Donnerstag). Abwechseln: Szenentypen, Aufhänger, Branchen (Bäckerei, Werkstatt,
   Friseur, Praxis, Café, Handwerk …).
2. **Erstellen:**
   - Videos (**Standard seit 24.12.2026: 3D-Stil**, Gustavs Vorgabe „alle Videos nur noch so“):
     `video3d/<NAME>/spec.json` anlegen (Vorlage `video3d/specs/werkstatt.json`), dann
     `./video3d/make3d.sh <NAME> /home/user/out/<woche>/video-<tag>.mp4` (Rendern ca. 25 Min. pro Video).
     Danach `video3d/<NAME>/sheet.jpg` ansehen und Fehler beheben. Der alte 2D-Stil (`video/make.sh`) nur noch auf Wunsch.
   - Beiträge: JSON wie `posts/beispiel.json` schreiben, dann
     `python3 posts/editorial.py <json> /home/user/out/<woche>/beitrag-<n>/`. Bilder ansehen.
3. **Hochladen der Dateien:** GitHub-Releases sind aus Claude-Sitzungen gesperrt. Deshalb fertige MP4/PNG
   (und die Beitrags-JSONs) nach `media/JJJJ-WW/` kopieren und committen. Öffentliche Adresse für Taisly/Markifact:
   `https://raw.githubusercontent.com/pasemanngustav646-sys/loke.nto/main/media/JJJJ-WW/<datei>` (nach dem Push mit curl prüfen).
   Außerdem `weekly/JJJJ-WW.md` (Plan mit Datum, Uhrzeit, Thema, Bildunterschrift, Hashtags, Links) anlegen und
   `weekly/verlauf.md` ergänzen. Push direkt auf `main`. Klappt der Push nicht (Sitzung ohne GitHub-Zugang),
   Gustav die Dateien per SendUserFile schicken und ihm sagen, dass er das Repo `loke.nto` in den
   Einstellungen der Routine als Quelle hinzufügen muss.
4. **Videos selbstständig einplanen** (Gustavs Entscheidung vom 24.12.2026: „lad die eigenständig auf TikTok hoch“):
   Jedes Video vorher selbst prüfen (Kontaktbogen, Ton, Fakten aus diesem Dokument, keine erfundenen Kunden).
   Dann ohne Rückfrage über Taisly einplanen (Schritt 5) mit Beschreibung und höchstens 5 Hashtags.
   Danach Gustav Videos + Plan schicken und sagen, dass er einzelne Posts in der Taisly-App abbrechen kann.
   **Instagram-Beiträge (Markifact) weiterhin nur nach Gustavs ausdrücklicher Freigabe.**
5. **Nach Freigabe planen:** Videos über das **Taisly**-Plugin auf TikTok und Instagram Reels einplanen,
   Beiträge über das **Instagram (Markifact)**-Plugin. Lies vorher jeweils die Skill-Anleitung des Plugins.
   Standardzeit: Videos 13:00 Uhr, Beiträge 18:00 Uhr (Europe/Berlin). Bei TikTok immer das Label „KI-generierte Inhalte“ setzen.
   Ist ein Plugin nicht angemeldet, sag Gustav, dass er es in den Konnektor-Einstellungen von claude.ai
   anmelden muss. Nichts auf anderem Weg posten.
   - **Taisly (Videos):** Konten TikTok `lokento.de` (ID `6b2450a126b6792a9254cd0b`) und Instagram `loke.nto`
     (ID `6b2450b826b6792a9254cd2f`); IDs vorher mit `taisly_platforms_list` prüfen. Taisly liest keine lokalen
     Dateien: als `videoUrl` die raw.githubusercontent-Adresse aus `media/JJJJ-WW/` nehmen (Repository ist öffentlich, vorher mit curl auf 200 prüfen).
     Zeit über `scheduled` (ISO mit `+01:00`/`+02:00`) setzen, vorher `taisly_posts_validate`.
     TikTok-Einstellungen: `settings.TikTok.is_aigc: true`, `brand_organic_toggle: true`, `status: PUBLIC_TO_EVERYONE`.
     Kostenloser Taisly-Tarif erlaubt nur 5 Posts – reicht das Kontingent nicht, Gustav Bescheid geben statt teilweise zu posten.
   - **Markifact (Beiträge):** Instagram-Konto `loke.nto` (ID `17841464420220197`), Operation `instagram_publish_post`
     (Karussell, Bilder als **JPEG** – PNG nimmt Instagram nicht; mit `ffmpeg -i x.png -q:v 2 x.jpg` umwandeln und mit committen). Markifact veröffentlicht **sofort** und kann nicht vorplanen. Deshalb für jeden Beitrag mit
     `send_later` einen Wecker auf 18:00 Uhr (Europe/Berlin) am Posting-Tag setzen und erst dann veröffentlichen.

## Feste Fakten (nur diese verwenden, nichts erfinden)

- Pakete (Endpreise, keine USt. nach §19 UStG):
  - **Visitenkarte 690 € einmalig:** Onepager mit bis zu 5 Abschnitten, Kontakt, Karte, Öffnungszeiten, Rechtstexte, 1 Korrekturrunde
  - **Betrieb 1.290 € einmalig:** bis 6 Unterseiten, Texte schreiben wir, Termin-/Anfrageformular, Google-Profil eingerichtet, 2 Korrekturrunden, „am häufigsten gewählt“
  - **Pflege 69 €/Monat**, monatlich kündbar: Hosting, Domain, SSL, Updates, tägliche Backups, Änderungen bis 1 Std./Monat, Google-Profil aktuell halten
- Ablauf: 20-Minuten-Gespräch (Telefon oder vor Ort) → kostenloser Entwurf, auf dem Handy testbar, verbindlich erst bei Zufriedenheit → online ca. 14 Tage nach dem Gespräch.
- Nach Bezahlung gehört die Seite dem Kunden; Domain auf seinen Namen, alle Zugänge bei ihm.
- Keine Fotos nötig (lizenzierte Bilder oder Fototermin). Alte Seite: Inhalte und Domain werden übernommen.
- Antwort innerhalb eines Werktags.
- Immer inklusive: schnell (kein Baukasten), fürs Handy gebaut, lokal auffindbar, datenschutzfreundlich, komplett übergeben.
- **Nicht behaupten:** „Entwurf nach einer Woche“, Gründungsjahr, Kundenzahlen, Bewertungen, Telefonnummer, E-Mail-Adresse, erfundene Kunden.
  Beispielseiten immer als „Beispielentwurf“ kennzeichnen.

## Sprache und Stimme

- Alles auf **Deutsch**. Videos duzen („du“), Instagram-Beiträge siezen („Sie“, wie die Website).
- Aussprache: „Lokento“ = „Lo-KEN-to“. Immer „Webseite“, nie „Website“ im gesprochenen Text.
  „vor Ort“ im Sprechtext vermeiden. Zahlen in Wörtern schreiben, wenn die Stimme sie sprechen soll.
- Stimme: ElevenLabs, Modell `eleven_turbo_v2_5`, `language_code: de`, Sprecher Bill (Erzähler, `spr`),
  Sarah (Kundin, `kun`). Der API-Schlüssel wird vom Proxy eingesetzt (`xi-api-key: proxy-injected`) –
  **niemals einen echten Schlüssel in Dateien schreiben.**
- Jedes Video endet mit den freigegebenen Aufnahmen `reuse_d1.wav` („Lokento.“) und `reuse_d2.wav`
  („Sichere dir deinen kostenlosen Entwurf: auf lokento.de.“) und einer `end`-Szene.
- ElevenLabs-Zeichen sparen: pro Video höchstens ca. 550 Zeichen Sprechtext.

## Gestaltung

- Videos (3D, `video3d/engine3d.html`): fotorealistisches Handy über einem Holztisch, warmes Licht, Unschärfe,
  3D-Objekte (star, pin, warn, magnifier, check, zero = „0 €“), Untertitel Wort für Wort mit farbigen *Schlüsselwörtern*.
  Aufbau immer als **Kundengeschichte in „du“**: Kunde hat ein Problem → sucht am Handy → findet dich in der Kartenliste →
  deine alte Webseite (winzige Schrift, alte Fotos, keine Nummer) → zurück → Konkurrenz mit moderner Seite → Anfrage/Anruf →
  „nicht besser, nur online besser“ → deine Webseite kann das auch → kostenloser Entwurf → Ende (d1/d2).
  Branche jede Woche wechseln. Betriebsnamen frei erfunden, keine Google-Logos.
  Bildschirme: `screens.html` (kind: lock, maps, oldsite, newsite, call); Einstellungen: table, lift, float
  (cam: push, tiltLeft, tiltRight, orbit), split (Du vs Konkurrenz), end. `tempo: 1.08`, `tighten: true`. 1080×1920, 35–45 s.
  Keine Texte oder Slogans fremder Firmen übernehmen (das Vorbild-Video stammt von einer anderen Agentur).
- Alter 2D-Stil (`video/engine.html`), nur auf Wunsch:
  Szenentypen und Beispiele: phone (A), list (A, E, J), big (A, C), title (B, …), steps (B), ticker (C, J),
  chat (E), myth (F), ba = vorher/nachher (G), quiz (H), cards (I), end (alle).
- Instagram: nur Editorial-Stil aus `posts/editorial.py` (Beige #EAE3D6, Schwarz, Serif; Blau nur im Logo).
  Folientypen stehen oben in der Datei.

## Bildunterschriften

Kurz, deutsch, mit **höchstens 5 Hashtags** (Gustavs Vorgabe, Instagram erlaubt nicht mehr), z. B.
`#webdesign #webseite #kleinunternehmen #lokalesbusiness #lokento`. Immer „Link in der Bio“.
