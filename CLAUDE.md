# JobRad Leasing-Plattform – Prototyp (Kacheldesign)

Klickbarer UX/UI-Prototyp der JobRad-Leasingstrecke für Mitarbeitende, mobil und Desktop.
Entstanden im Claude-Projekt „fast-lane_extended“. Verlauf und Entscheidungen: siehe `HANDOFF.md`.

## Arbeitsweise (bitte einhalten)
- **Zu Beginn jeder Sitzung:** `git pull`, dann `HANDOFF.md` lesen (vor allem die letzten Abschnitte) – dort steht der aktuelle Stand und alle Entscheidungen.
- **„stopp“** vom Nutzer heißt: sofort aufhören, nichts weiter ändern.
- Keine Großbuchstaben-Texte (kein uppercase). Keine Hinweis-Banner/Notifications auf Detailseiten.
- Vorschläge erst als Bild/Mockup zeigen, wenn der Nutzer Varianten sehen will; umsetzen erst nach Freigabe.
- **Antworten auf Deutsch, kurz.** Immer sagen, ob eine Änderung visuell geprüft wurde (Screenshot) oder nicht.
- **Bei Unklarheiten fragen, nicht raten.** Lieber eine kurze Rückfrage mit Optionen als eine falsche Interpretation.
- Kleine, gezielte Änderungen. Nach jeder Änderung: Logik-Check, Build, Screenshot, Commit, Push.
- Das Repo ist der gültige Stand. Vor dem Arbeiten `git pull`.

## Dateien
- `source/Leasing Plattform 3 - responsive - Kacheldesign.dc.html` – **aktive Hauptdatei**. Hier wird gearbeitet.
- `source/Leasing Plattform v3.dc.html` – Original v3. **Nicht verändern** (Referenz).
- Weitere Varianten in `source/` (nur Referenz): v1, v2, v3 – responsive, v3 – Flow kompakt, standalone-Quellen,
  Arbeitgeber-Übersicht, State-Matrix, Tracking & Feedback Konzept, Warenkorb Extras Vorschlag.
  `*.html` ohne `.dc` sind gebündelte Exporte (nicht bearbeiten).
- `index.html` im Root – **generiert** aus der Hauptdatei via `tools/build.py`. Nie direkt bearbeiten.
- `support.js` (DC-Runtime), `image-slot.js`, `.image-slots.state.json`, `vendor/` (React, ReactDOM, Leaflet), `assets/`.
- `source/assets/fonts/` fehlt absichtlich: **Calmetta ist lizenzpflichtig und darf nicht ins (öffentliche) Repo.**
  Die öffentliche Seite nutzt Fira Sans (OFL), per `@font-face` als „Calmetta“ aliasiert.

## DC-Format (.dc.html)
- Markup oben mit Template-Löchern `{{ name }}`, `<sc-if value="{{ flag }}">`, `<sc-for list="{{ arr }}" as="x">`.
- Logik in `<script type="text/x-dc">`: `class Component extends DCLogic` mit `state` und `renderVals()`.
  Jedes Loch im Markup braucht einen Wert im Rückgabeobjekt von `renderVals()`.
- Inline-Styles sind React-Style-Objekte: **keine CSS-Attributselektoren, keine Media-Queries auf Inline-Styles.**
  Responsivität über Werte aus `renderVals()` (`isMobile`, `isTablet`, Fensterbreite `winW`).
- Hover/Focus über `style-hover="..."` / `style-focus="..."`.
- In `sc-if` bei `display:inline-flex` gehen Leerzeichen vor Löchern verloren → `&nbsp;` verwenden.
- Bearbeiten am sichersten per Python-String-Replace mit `assert s.count(old) == 1`.

## Bauen, prüfen, veröffentlichen
```bash
node tools/check_logic.js "source/Leasing Plattform 3 - responsive - Kacheldesign.dc.html"   # Logik + fehlende Werte
python3 tools/build.py                                                                       # index.html erzeugen
python3 -m http.server 8765 &                                                                # lokal ansehen
python3 tools/screenshot.py                                                                  # Screenshots nach shots/
git add -A && git commit -m "…" && git push                                                  # GitHub Pages aktualisiert sich
pnpm build                                                                                   # baut index.html + Upload nach Gears (intern)
```
Gears (nur mit JobRad-Login): `pnpm build` lädt index.html, support.js, image-slot.js, .image-slots.state.json (Fotos), vendor/ und assets/ hoch
(Konfiguration in `rsbuild.config.ts`). Gears lässt nur den persönlichen Namespace `christian.lampe` zu.
Feste Adresse (immer neuester Upload): https://3594ea1d4986.gears.jobrad.dev/storage/christian.lampe/jobrad-plattform-kacheldesign/kacheldesign/main/index.html
Ansicht in Chrome: immer die **lokale Version** (`http://127.0.0.1:8765/index.html`) öffnen bzw. nach jeder Änderung neu laden – nicht Gears.

Demo-Ablauf im Prototyp: Startseite → „Leasing starten“ → Demo-Login „Lena Berger“ → Kachelseite.
Oben rechts „State“ bzw. kleine Demo-Buttons („freigeben“, „ablehnen“) schalten Zustände.

## Marke & Gestaltung
- Farben: Anthrazit `#2B373D`, Pink `#FFBCDF`, Maigrün `#B0E572`, Gelb `#FFFA65`.
  JobRad-Schwarz für Buttons/Icons `#1f2a2f`. Seitenhintergrund überall `#F2F1EE`. Die Desktop-Seitenleiste bleibt **weiß**; nur der aktive Unterpunkt unter „Dein Leasing“ hat `#F2F1EE`. Fehler/Abgelehnt `#db0a0a`.
- Kacheln/Heros der Detailseiten: einheitlich Pink-Fläche `#F7DBE8` (die vier Kachelfarben gibt es nicht mehr); erledigt = helles Maigrün.
- **Buttons:** schwarze Pills (`#1f2a2f`, weiße Schrift, `border-radius:999px`). Gelb `#FFFA65` nur für CTAs auf dunklem Grund.
  **Keine grünen Buttons. Buttons nie volle Breite.**
- **Badges** eckig (`border-radius:2px`), damit sie sich klar von Buttons unterscheiden.
  Status-Badges (Vorschlag A, 07.12.2026): Offen = weiß mit dunklem Rahmen + leerer Kreis; In Prüfung = anthrazit + Uhr;
  Erledigt = helles Maigrün `#C8ED9C` (70 % von `#B0E572`) + Haken, ohne Rahmen (auch auf der maigrünen Kachel); Abgelehnt = rot + Kreuz. Schrift 13 px, fett.
- Kacheln, Karten, Boxen, Sheets und Icon-Flächen **ohne Eckenrundung** (`border-radius:0`). Rund bleiben nur Pills/Buttons, Kreise und Eingabefelder.
- Kacheln und Karten mit eckigen Ecken. Flache, ruhige Gestaltung im Stil von jobrad.org (Farbflächen, leichte Headlines).
- **Keine Versalien** (kein `text-transform:uppercase`), **kein Wizard, keine Schritt-Nummerierung.**
- Detailseiten: **keine Notifications/Banner**; Statusinfos stehen im Seitentext (Headline + Text ändern sich je Status).
- Keine Kurzbeschreibungen in den Farbflächen der Detailseiten.
- Ansprache: du, freundlich, klar.

## Breakpoints (Peloton DS)
S 320–767 (Mobil-Set) · M 768–991 · L 992–1439 · XL ≥1440. Hauptumschaltung 767→768 (`isMobile`).
Tablet wird nicht separat optimiert, darf aber nicht brechen. Kein horizontales Scrollen bei 320 px.
Touch-Targets ≥ 44 × 44 px. Testen bei 320, 375, 767, 991, 1439.
