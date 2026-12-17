# Übergabe: Verlauf, Entscheidungen, Varianten

Stand: 07.12.2026. Hauptdatei: `source/Leasing Plattform 3 - responsive - Kacheldesign.dc.html`.
Live: https://christianlampe-ux.github.io/jobrad-plattform-kacheldesign/

Dieses Dokument hält fest, **was entschieden wurde und warum**, und **welche Varianten ausprobiert und verworfen** wurden,
damit nichts davon verloren geht. Neue Entscheidungen bitte unten ergänzen.

---

## 1. Informationsarchitektur & Navigation
- **Entschieden:** Navigationsvariante A. Desktop: linke Seitenleiste mit Gruppen (Allgemein, Leasing, Shoppen …);
  unter „Dein Leasing“ die vier Bereiche als Unterpunkte (Freigabe, Warenkorb, Zusatzleistungen, Leasingvertrag).
- **Mobil:** Header mit Logo, Warenkorb-Icon, Glocke und **Burger-Menü** (öffnet rechtes Side-Sheet mit denselben Unterpunkten).
  Im Side-Sheet steht ganz oben, auf Höhe des Schließen-Kreuzes, der eingeloggte User (Avatar, Name, E-Mail) – 07.12.2026.
- **Konditionen** sind Referenzinfo, keine Aufgabe → nicht als Kachel, sondern im Menü („Deine Konditionen“).
- **Verworfen – Thumb-Navigation (Tab-Leiste unten):**
  1. Start · Leasing · Fahrräder · Warenkorb · Mehr – entfernt.
  2. Nur im Leasing: Start + vier Bereiche mit kleinen Farbkarten als Icons – gebaut, dann ebenfalls entfernt.
  Code ist noch vorhanden, aber abgeschaltet (`tabBar = false`).
- **Desktop-Seitenleiste** (07.12.2026): bleibt beim Scrollen stehen (sticky) und endet an der Oberkante des Footers – kommt der Footer
  ins Bild, wird die Leiste mit nach oben geschoben. Footer volle Breite.
  **Kompakter** (228 px breit statt 250, Einträge 36 px statt 44 px, kleinere Gruppenabstände) und **einklappbar** über einen kleinen
  Knopf mit Doppelpfeil **unten in der Leiste** (bleibt sichtbar) → schmale Leiste (64 px) nur mit Icons; Zustand bleibt nach Neuladen
  erhalten. Der Umschalter Mobil/Desktop ist ein **kleiner runder Icon-Button (28 px, Tooltip „Mobil-Ansicht“/„Desktop-Ansicht“)** rechts neben der
  Leiste und verdeckt den Knopf nicht. Mobil unverändert.
- **Menüpunkte vorerst ohne Link (08.12.2026):** Bike-Beratung, Händlersuche, Deals, Bike Schutz & Service sind sichtbar, aber nicht klickbar
  (kein Seitenwechsel, kein Hover, normaler Mauszeiger, `aria-disabled`); gilt in Seitenleiste und mobilem Menü. **JobRad-Shop** öffnet
  statt des bisherigen Prototyp-Shops das andere Projekt **https://608412b03a8d.gears.jobrad.dev/ in einem neuen Tab** (nur mit JobRad-Login).
  Der alte Shop-/Deals-Bereich liegt noch im Code, ist aber über das Menü nicht mehr erreichbar.
- Login-Icon im Header entfernt. „Zurück“ steht als Text neben dem Pfeil auf Detailseiten.
- **Navigation:** erledigte Unterpunkte unter „Dein Leasing“ mit JobRad-grünem Kreis und schwarzem Haken (07.12.2026).
- **Runder Pfeil-Button** (07.12.2026): Auf jeder Kachel ein kleiner Pfeil nach rechts (ohne sichtbaren Kreis), 28 px hoch wie das Status-Badge
  (mobil oben rechts neben dem Badge, Desktop unten rechts). Pfeil dunkel, auf der dunklen Zusatzleistungen-Kachel weiß. Auf den
  Detailseiten oben ein Kreis (40 px, heller Ton: 40 % der Kachelfarbe auf Weiß, bei Anthrazit ein helleres Grau, ohne Outline) mit Pfeil nach links vor „Zurück“.
- **Übergänge** (07.12.2026): Kachel öffnen → Kachel hebt sich leicht an, die anderen treten zurück, dann fährt die Detailseite als Karte von
  unten herein. Zurück → Detailseite fährt nach unten weg, die besuchte Kachel „setzt sich“ an ihren Platz, die anderen blenden ein.
- **Desktop:** In der Farbfläche der Detailseiten steht ebenfalls „← Zurück“ statt der Brotkrumen „Dein Leasing / …“ (07.12.2026).
  Weitere Rückweg-Ideen (Pill „← Dein Leasing“, „Wie geht's weiter?“, Mini-Kacheln, feste Leiste, Reiter, aufgeklappte Kachel, ✕, Meldung
  nach dem Erledigen) wurden gezeigt und verworfen.

## 2. Startseite (Home)
- Gestaltung im Stil von jobrad.org: vollflächige Farbbänder, leichte große Headlines; Inhalt unverändert, nur für Mitarbeitende.
- Logos von Partnern entfernt. Hintergrund überall `#F2F1EE`.

## 3. Kachelseite „Dein Leasing“
- **Hero auf der Kachelseite (Vorschlag C, 08.12.2026):** Statt Begrüßung und Headline in Schwarz auf Grau steht oben eine **anthrazite Fläche** (eckig, volle
  Breite mobil, max. 620 px auf dem Desktop) mit rosa Label-Pille „Guten Tag, Lena“ und weißer fetter Headline („Noch 4 Dinge bis zu deinem Rad“, mit
  Umbruchausgleich). **Der grüne Button im Hero wurde am 09.12.2026 wieder entfernt** (kein Button unter der Headline). Demo-Buttons „freigeben/ablehnen“ sitzen
  weiß oben rechts im Hero. **Nicht gebaut:** Karussell-Punkte, Bild rechts, Neugestaltung der öffentlichen Startseite (Home) – Vorschläge A, B, D, E, F wurden gezeigt, nicht gewählt.
- **Kacheln werden zur Aufgabenliste (Vorschlag A, 09.12.2026):** Statt der vier bunten Kacheln (Grün/Gelb/Anthrazit/Pink) stehen **vier Zeilen untereinander** (eckig,
  max. 620 px): links ein Kreis, fette **Verb-Headline** (offen: „Freigabe anfragen“, „Wunschrad auswählen“, „Service und Versicherung wählen“, „Vertrag abschließen“;
  erledigt: „Freigabe erhalten“, „Wunschrad ausgewählt“, „Service und Versicherung gewählt“, „Vertrag abgeschlossen“), Untertext, **Pfeil rechts bei jeder Zeile**
  (auch erledigte bleiben anwählbar). **Offen = gedämpftes Rosa `#F7DBE8`** (42 % JobRad-Pink), Kreis leer mit anthrazitem Rand; **erledigt = gedämpftes Maigrün `#D9ECBF`**,
  Kreis in vollem Maigrün mit schwarzem Haken, Untertext „Erledigt · …“; In Prüfung: rosa mit Uhr im Kreis (Zeiger füllen den Kreis fast aus, damit man sie erkennt – 09.12.2026); abgelehnt: roter Kreis mit Kreuz. Die Status-Badges entfallen auf der Übersicht.
  **Die Detailseiten übernehmen die Farbe des Stands** (Farbfläche, Kompaktbalken und Browserleiste): offen Rosa, erledigt Grün (vorher feste Bereichsfarben).
  Die Mini-Einträge im Menü blieben unverändert. Gezeigt und nicht gewählt: Einfarbige Kacheln (5–20 % dunkler als Hintergrund), gedämpftes Grün/Rosa/Anthrazit, weiß mit Farbstreifen,
  Farbe nach Stand, nächster Schritt in Anthrazit; Aufgaben-Kacheln mit Button, Zeitangabe, „Als Nächstes“; Listen-Varianten B (durchgestrichen), C (grüner Balken), D (gruppiert), E (Zeitleiste), F (kräftig Grün).
- Vier Kacheln (eckig): Freigabe (Maigrün), Warenkorb (Gelb), Zusatzleistungen (Anthrazit), Leasingvertrag (Pink).
  **Desktop kompakter** (07.12.2026): immer 2×2, max. 620 px breit, 176 px hoch, Titel 20 px. Verworfen: vier Kacheln in einer Reihe.
- Status-Badges nach **Vorschlag A „Kräftige Status-Farben“** (07.12.2026): Offen weiß mit Rahmen, In Prüfung anthrazit mit Uhr, Erledigt helles
  Maigrün `#C8ED9C` (70 % von `#B0E572`) mit Haken, Abgelehnt rot mit Kreuz. Gilt für Kacheln, Farbfläche der Detailseiten und Mini-Kacheln. Verworfen: B Statusband, C Status-Kreis, D Stempel.
  **Feinschliff (08.12.2026):** Rahmen **1 px**, Schrift **Regular (400)**; „Offen“ ist weiß **ohne Rahmen**; Kreis-Symbol im Badge mit 1,5 px Linie.
  Mehrere Alternativen wurden gezeigt und nicht gewählt (Vorschläge A–R: ohne Kasten, Fortschrittsring, Tag-Ecke, Punkt-Reihe, Statuszeile …).
  Vorschlag M (runde Pille mit Symbol-Kreis, gleiche Breite 122 px, größere Uhr) wurde gebaut und **auf Wunsch wieder zurückgenommen**.
  Das Badge **„Aktiv“** (Vertragskarte, Vertragsdetails, Angebotsliste) sieht aus wie „Erledigt“ (`#C8ED9C`, Haken, Regular) und erscheint
  **erst, wenn der B-Bot geprüft hat und der Übernahmecode da ist**; davor fehlt es, beim gewählten Angebot steht „Gewählt“ (grau).
- Header mit Glocke und Logo auch auf der mobilen Kachelseite; Abstand „Guten Tag, Lena“ zum Header halbiert.
- **Keine Banner** „Freigabe erhalten“ / „Freigabe abgelehnt“ auf der Kachelseite mehr – das **Modal reicht** (07.12.2026).
  Kachel-Flip-Animation erst nach Schließen des Modals.
- Schwarzer **Berechnen-Balken** (Bruttorate + „Berechnen“) bleibt unten auf der Kachelseite und im Warenkorb-Bereich.
  Netto-Wert erscheint erst, wenn der Rechner benutzt wurde oder ein Rad im Warenkorb liegt.

## 4. Detailseiten (allgemein)
- Oben eine **Farbfläche** in der Kachelfarbe mit „← Zurück“, Titel und Status-Badge. **Sticky** (bleibt als Header oben).
- **Keine Kurzbeschreibung** in der Farbfläche. **Keine Notifications/Banner** auf Detailseiten – Status steckt im Seitentext.
- Tab-Leisten (Warenkorb: Leasing/Shop; Zusatzleistungen: Service/Versicherung) kleben **unter** der Farbfläche.
- Mobil: keine Thumb-Navigation, kein Berechnen-Balken auf Detailseiten.
- Desktop: Berechnen-Balken **bleibt** auf den Detailseiten (entschieden 07.12.2026).
- **Verworfen:** Farbfläche, die sich beim Scrollen zu einem schmalen Balken mit Badge zusammenschiebt (Kompakt-Balken).
- **Seiten neben der Seitenleiste sind linksbündig** (Inhalt beginnt auf Desktop überall bei 278 px, 28 px neben der Leiste), nicht zentriert.
  Gilt für Leasing, Fahrräder, Konditionen, Rechner, Bike-Beratung, Händlersuche, Schutz, Warenkorb u. a. (07.12.2026).
- Primäre Buttons stehen **unter dem Text**, nicht in der Farbfläche.
- **Klick auf die gesamte Farbfläche** (Desktop und Mobil) führt zurück zu „Dein Leasing“. Buttons in der Fläche (Zurück,
  freigeben/ablehnen, Aktion) behalten ihre eigene Funktion (entschieden 07.12.2026).

## 5. Freigabe
- **Freigabe-Formular (08.12.2026):** Die Überschriften **„Noch 5 Angaben“** (über den offenen Feldern) und **„Für die Gehaltsabrechnung“** wurden entfernt.
  Fortschrittsbalken und „4 von 9 Angaben haben wir schon“ bleiben. (In Vertrags-Zusammenfassung und Angabenliste steht „Für die Gehaltsabrechnung“ weiter.)
- Text und Headline je Status:
  - Nicht angefragt: „Freigabe anfragen“ + Button.
  - In Prüfung: „Deine Anfrage wird geprüft“ (Datum, meist 2–3 Werktage, du musst nichts tun).
  - Abgelehnt: Headline „Deine Freigabe wurde abgelehnt“ (ohne Icon darüber; schwarzer Kreis mit Kreuz am 07.12.2026 entfernt), Bitte um Klärung,
    Button „Freigabe erneut anfragen“. (Verworfen: roter Hinweisblock – zu laut.)
  - Erteilt: „Deine Freigabe ist aktiv 🎉“, Hinweis: bis zum Datum, bis zu 2 Räder gleichzeitig, keine neue Freigabe nötig.
- **Fragen nur auf der Freigabe-Seite, unten unter dem Text** (08.12.2026; Stand wie zuvor): dezente aufklappbare Fragen ohne Überschrift:
  „Kann ich mir mein Rad schon aussuchen?“ (nach Freigabe „Kann ich ein zweites Rad leasen?“), „Was darf ich mir holen und was übernimmt mein Arbeitgeber?“ – jeweils mit Link.
  Bei Ablehnung ausgeblendet. „Was kostet mich das im Monat?“ entfernt.
  - **Verworfen (08.12.2026):** Fragen auf Warenkorb und Zusatzleistungen sowie die Karte „Häufige Fragen“ rechts neben dem Inhalt; weitere gezeigte
    Platzierungen (in der Farbfläche, neben dem Umschalter, schwebendes Panel, im Inhalt, in der Seitenleiste).
  - Verworfen: Variante 1 „Gut zu wissen“-Karten mit farbigen Icons; Überschrift „Gut zu wissen“.
  - Verworfen: Block „Deine Konditionen“ mit Button.
- **Anfrage-Formular (Sheet):** kompakter weißer Kasten „Aus deinem Konto“ (Anrede, Name, E-Mail, Unternehmen) mit Stift-Icon
  zum Korrigieren (44 × 44 px, Icon 24 px); fehlt die **Anrede** im Konto, wird sie als Auswahl (Frau/Herr/Divers) **im Kasten, über dem Namen,** abgefragt
  (07.12.2026), nicht darunter; Felder Personalnummer, Wohnadresse; „Für die Gehaltsabrechnung“: **Vorsteuerabzug** (hierher verschoben),
  Abrechnungsnummer, Zuschuss (optional); Checkbox **Schloss-Nachweis** („im Schadensfall Kaufbeleg des Schlosses
  gegenüber der Versicherung nachweisen“). Im Prototyp werden leere Felder beim Absenden mit Demo-Werten gefüllt.
- **Formular nach Vorschlag B „Fast geschafft“** (07.12.2026): Titel „Fast geschafft, Lena!“, Satz „x von 9 Angaben haben wir schon“, Fortschrittsbalken (gefüllte Striche in JobRad-Grün `#B0E572`).
  Block „Haben wir schon“ auf **grauer Fläche** (deutlich getrennt), als Liste mit grünen Haken (Anrede, Name, E-Mail, Unternehmen …) und „Ändern“-Link; darunter – getrennt durch eine dunkle Linie – „Noch x Angaben“ mit den
  offenen Feldern. „Ändern“ schaltet in den Bearbeiten-Modus (Titel „Deine Angaben für die Freigabe“, Anrede über Name).
  Verworfene Alternativen (A: eine Frage pro Bildschirm, C: Antippen statt Eintippen, D: Ziel im Blick) – Entwurfsbild nur lokal, nicht im Repo.
- **„Anfrage ansehen“** (Secondary-Button) auf der Freigabe-Seite nach dem Absenden (In Prüfung und Freigabe aktiv): öffnet ein Sheet mit allen
  abgeschickten Angaben (07.12.2026). Dort auch **„Angaben ändern“**: öffnet das Formular im Bearbeiten-Modus. Wird etwas geändert, startet die
  Freigabe neu (Status „In Prüfung“, Hinweis „Du hast deine Angaben geändert …“, Toast). Ohne Änderung bleibt der Status, mit Hinweis-Toast.
- **„Freigabe erneut anfragen“** nach Ablehnung öffnet das Formular im Bearbeiten-Modus („Angaben korrigieren“): roter Hinweis oben mit dem Grund,
  betroffene Felder rot markiert mit „Passt nicht zu unseren Unterlagen“. Die Markierung verschwindet, sobald der Wert geändert wurde.
  Im Prototyp sind Personalnummer und Abrechnungsnummer als Demo-Grund hinterlegt (07.12.2026).
- Offene Frage: Soll die Schloss-Checkbox Pflicht sein (Absenden blockieren)?

- **Neuer Antrag mit gültiger Freigabe** (07.12.2026): Die Freigabe aus dem letzten Antrag (8 Wochen) wird übernommen. „Freigabe anfragen“ entfällt;
  stattdessen „Du hast schon eine Freigabe“ mit Gültigkeit und **allen Angaben aus dem Formular** (Anrede, Name, E-Mail, Unternehmen, Personalnr.,
  Adresse, Vorsteuer, Abrechnungsnr., Zuschuss, Schloss-Nachweis). Buttons „Weiter zum Warenkorb“ und „Angaben ändern“.
  Ändert der User etwas, wird die Freigabe **neu angefragt** (Status „In Prüfung“, Hinweis im Sheet und auf der Seite, Toast). Ohne Änderung bleibt sie gültig.
  Ist die Freigabe abgelaufen, erscheint wie gewohnt „Freigabe anfragen“.

## 6. Warenkorb
- Satz: „Wähle dein Wunschangebot aus – das reicht schon.“ (Annehmen ist nicht nötig, Auswählen reicht.)
- Drei Angebote: Cube Kathmandu (lokaler Fachhändler), Cityflow C3 (JobRad Shop, online), Riverline Trail 7 (fiktiv, online).
- Badges in den Karten: **Lokaler Fachhändler** (Laden-Icon) / **Onlinehändler** (Globus-Icon) – **weiß mit feiner grauer Outline**
  (entschieden 07.12.2026). Verworfen: farbige Badges (Maigrün / Pink).
- **Tabs als Umschalter (Segmented Control, 07.12.2026):** kompakte weiße Pill (36 px hohe Segmente), aktives Segment schwarz.
  Warenkorb mit Zähler (Leasing-Zahl gelb, Shop-Zahl rosa), Zusatzleistungen mit Status (hellgrüner Haken = erledigt, leerer Kreis = offen).
  Inhalt aller Detailseiten auf dem Desktop einheitlich 620 px breit (wie die 2 Kacheln).
- **Shop-Tab im Warenkorb:** statt „Zur Kasse“, „PayPal · Jetzt kaufen“ und Zahlarten nur ein prominenter pinker Button **„Zum Shop →“** (07.12.2026).
- **Angebotsnummer nur in der Angebotsansicht** („Angebot ansehen“), nicht in den Karten.

## 7. Zusatzleistungen
- Tabs: **Service** und **Versicherung** (Tab „Angaben“ entfernt; Vorsteuer ins Freigabe-Formular, Upload-Bereich gestrichen).
- Pro Tab ein kurzer erklärender Text unter „Kurz erklärt im Video“.
- „Optional dazubuchen“: je **nur ein Angebot** (Service: Rundum-sorglos; Versicherung: Vollkasko Plus).
  **Entschieden (07.12.2026):** Versicherung zeigt **Diebstahlschutz Basis+** (4,90 €/Monat, Texte aus v3).
  Verworfen: Vollkasko Plus – wirkte doppelt zur inkludierten Vollkasko.
- Kachel zählt „x von 2“ (Service, Versicherung).

## 8. Leasingvertrag
- Weiße Kästen statt Farbflächen. Vertragsvorschau erscheint erst, wenn alle drei Bereiche erledigt sind.
- **Umgesetzt (07.12.2026):** Vertrag füllt sich Schritt für Schritt. Abschnitte Fahrrad, Leasing (Freigabe),
  Für die Gehaltsabrechnung, Zusatzleistungen, Monatliche Kosten. Fehlende Teile als gestrichelter Kasten mit kurzem Text
  und schwarzem Pill-Button „Jetzt erledigen“ (springt zur Detailseite; bei Freigabe „In Prüfung“ und bei Gehaltsdaten
  kein Button). Bereich zum Zustimmen (Checkbox + „Vertrag zustimmen“) ist **ausgeblendet**, bis alles vollständig ist.
  - Verworfen: Kasten „Noch offen, bevor der Vertrag erstellt werden kann“ mit Mini-Kacheln (ersetzt durch die Platzhalter).
  - Verworfen: Unterschrift sichtbar, aber ausgegraut.

- **Freigabe „In Prüfung“ im Vertrag** auffällig: grüner Kasten (Maigrün) mit Uhr-Icon, Badge „In Prüfung“, Headline und Datum der Anfrage
  statt des grauen gestrichelten Platzhalters (07.12.2026).

## 8a. Deine Fahrräder
- **Erfolgskarte als Abholschein (Variante D2, 07.12.2026), überarbeitet nach Vorschlag D (08.12.2026):** grüner Kopf mit Badge, kurzer
  Zeile, **Radname als Überschrift** und Rate; darunter Zeilen mit Symbol (Kalender, Pin) für Datum und Ort, dann Abrisskante und
  **Abholcode**. Kein Rad-Emoji mehr. **Vor dem B-Bot-Check:** Badge „Wird geprüft“ (anthrazit, Uhr), Zeile „Wir prüfen noch kurz, ob alles
  passt“, Code verschwommen, Hinweis „Nach der Prüfung bestellen wir dein Rad. Danach bekommst du deinen Übernahmecode.“ **Nach dem
  Check (Schalter „B-Bot“ oben rechts):** Badge „Rad bestellt“ (grün, Haken), Zeile „Alles passt – wir haben dein Rad bestellt“, Code
  sichtbar. Das Rad wird immer nach dem Check bestellt. **Je nach Händlertyp:** Fachhändler = „Abholbereit voraussichtlich ab“ /
  „Abholung bei“ <Händler> / „Zeig den Code bei <Händler> bei der Übergabe vor.“; Online-/Versandhändler = „Lieferung voraussichtlich ab“ /
  „Lieferung an“ deine Wunschadresse / „Hebe den Code gut auf. Nach Erhalt deines Rades bestätigst du damit online die Übernahme.“
  Verworfen: A Radfoto, B Countdown, C Konfetti-Feier, D1 QR-Code, D3 Foto-Ticket, D4 Checkliste; Karten-Vorschläge A, B, C, E, F.
- **Schalter „Eingelöst“** (08.12.2026) unter dem Übernahmecode (auf „Dein Leasing“ und „Deine Fahrräder“, gemeinsamer Zustand, erst nach dem
  B-Bot-Check sichtbar). An: Code grau und durchgestrichen. Danach verschwindet auf **„Dein Leasing“ die ganze Card samt Button „Zu deinen
  Fahrrädern“** (Begrüßung bleibt), auf **„Deine Fahrräder“ nur der Code-Kasten** (Vertragskarte, „Aktiv“ bleiben). Der B-Bot-Schalter setzt
  „Eingelöst“ zurück; nach dem Einlösen gibt es im Prototyp keinen Rück-Schalter außer Neuladen (Demo-Schalter offen).
- **Kein Konfetti-Regen** mehr unter „Alles erledigt – gute Fahrt!“ (07.12.2026); die kurze Farb-Animation der Karte bleibt.
- **Nach dem Unterschreiben** landet man auf **„Dein Leasing“ mit der Erfolgsmeldung** („Alles erledigt – gute Fahrt!“), nicht auf „Deine Fahrräder“
  (geändert 07.12.2026). „Deine Fahrräder“ zeigt Vertrag, Karte „Neuer Antrag“ und die **Historie** der Anträge. „Dein Leasing“ zeigt weiterhin die Abschluss-Karte; „Neuen Antrag stellen“ dort ist dieselbe Plus-Karte wie in „Deine Fahrräder“
  (gestrichelt, ausgegrautes Plus, 520 px breit wie die grüne Karte), darunter die Historie.
- Unter dem Vertrag: Karte „Neuer Antrag“ (gestrichelter Rahmen, großes ausgegrautes Plus in der Mitte, Text „Noch ein Rad
  gewünscht? Bis zu 2 Verträge möglich.“), **gleiche Breite** wie die Vertragskarte (max. 560 px), ganze Karte klickbar,
  beim Drüberfahren dunkler (07.12.2026). Verworfen: breiter Kasten mit Plus-Kreis links und Button „Neuer Antrag“.

- **Abholschein-Card auch auf „Deine Fahrräder“ (08.12.2026):** Über der weißen Vertragskarte (neuester Vertrag) steht **dieselbe grüne Abholschein-Card**
  wie auf „Dein Leasing“ (Badge „Wird geprüft“/„Rad bestellt“, Radname, Rate, Datum, Ort, Übernahmecode, Schalter „Eingelöst“, B-Bot-Demo-Schalter,
  Texte je nach Fachhändler/Online-Händler). Beide Seiten nutzen dieselbe Logik (`kCardOf`) und denselben Zustand. Der **graue Code-Kasten in der
  Vertragskarte entfällt**. Nach „Eingelöst“ verschwindet die Card hier komplett (Vertragskarte mit „Aktiv“ bleibt). Ein Demo-Schalter zum Zurücksetzen von
  „Eingelöst“ ist **nicht nötig** (entschieden). Früher: grauer Kasten „Wird kurz geprüft – Dein Übernahmecode kommt gleich“ (07.12.2026, ersetzt).
  Auf beiden Seiten heißt es einheitlich **Übernahmecode** (statt Abholcode).
- **Verfügbare Aktionen** in den Vertrags-Details als **Akkordeon (Vorschlag E, 08.12.2026)**: vier Zeilen (Schaden · Vertragsende · Vorzeitig beenden ·
  Jobwechsel, je 52 px hoch) mit Pfeil; immer nur eine aufgeklappt (anfangs „Schaden“, nochmal tippen schließt). Aufgeklappt: erklärender Text und kleiner
  **primärer** Button (Absprung ins Hilfe-Center). Mobil und Desktop gleich, kein seitliches Scrollen. Vorher: Umschalter (Segmented Control).
  Verworfen: Symbol-Kacheln, Liste mit Pfeil, vier Karten, unterstrichene Reiter, Chips, Auswahlfeld; früher grüne Textlinks, Secondary-Buttons 2×2.
- Angebots-Badge in „Deine Angebote“: **„Aktiv“** statt „Gewählt“ (wie in „Deine Fahrräder“).
- **Historie** auf „Deine Fahrräder“ so klein und unauffällig wie möglich: graue 12-px-Zeilen (Datum · Titel · Status), ohne Trennlinien (07.12.2026).
  Seit 08.12.2026 hat **„Dein Leasing“ dieselbe kompakte Historie** (gleiches Markup, ohne große Überschrift und ohne Nummer). Sechs Vorschläge für eine
  andere Lösung wurden gezeigt (zweizeilig, Etikett, zugeklappt, Zeitleiste, nur letzter Eintrag); keiner wurde gewählt, die Frage betraf eigentlich die „Verfügbaren Aktionen“.
- **Details eines Vertrags ohne Icons** (07.12.2026): keine Abschnitts-Icons, keine Pfeile vor den Aktionen, keine Download-/Beleg-Icons.
  Nur der Zurück-Pfeil und der Pfeil am Button „Details ansehen/schließen“ bleiben.

## 8b. Anmelden
- **Anmelden ist ein Bottom Sheet** (mobil von unten, Desktop als Fenster in der Mitte), keine eigene Seite mehr (07.12.2026).
  Die Seite dahinter bleibt stehen; Schließen per X, Klick daneben oder Herunterziehen.
- **Ziel nach dem Anmelden** (07.12.2026): Klick in der **Navigation** auf „Dein Leasing“, „Deine Fahrräder“ oder „Deine Konditionen“ → nach dem
  Login **genau dort**. Klick auf einen **Button der Startseite** („Anmelden & Konditionen sehen“, „Deine Konditionen“) oder Header-Login →
  **Startseite bleibt**. „Leasing starten“ führt direkt in den Antrag.

## 9. JobRad®-Rechner (nach Vorbild businessbike.de)
- Rechner-Seite + mobiles Berechnungs-Sheet. **Berechnen-Balken und „Rate berechnen“-Links öffnen auf Desktop die Rechner-Seite, mobil das Sheet** (07.12.2026). Module: Arbeitsverhältnis (Angestellt/Beamtet), Fahrrad-Typ-Kacheln,
  Basis-Angaben (Kaufpreis, Brutto mit Slider), „Erweiterte Einstellungen“ (UVP, Zuschuss, Service + Zahler,
  Versicherung + Zahler, KV gesetzlich/privat, Zusatzbeitrag, Steuerklasse, Bundesland, Kinderfreibeträge,
  Kirchensteuer, Rentenversicherung), „Ersparnisrechnung anzeigen“ (Tabelle Privatkauf vs. JobRad + 36-Monats-Vergleich).
- **Fahrrad-Typ-Kacheln:** eigene Icons je Typ (E-Bike, E-MTB mit Stollenreifen, Fahrrad, Mountainbike, Lastenrad mit Ladebox).
  Die Illustrationen von E-Bike und Fahrrad wurden auf Wunsch getauscht (07.12.2026).
- **„Aus deinem Warenkorb“** im Rechner zeigt dieselbe Karte wie im Warenkorb (Händler-Badge, Titel, Anbieter · Lieferung,
  gelbe Preis-Pille, Zubehör, grüner Rahmen), nur mit „Im Warenkorb ändern“ statt „Angebot ansehen“.
- Gelber Button in der Ergebniskarte: **„Leasing starten“**, solange nichts begonnen ist; **„Leasing fortsetzen“**, sobald ein Schritt
  begonnen/erledigt ist (springt zum nächsten offenen Schritt). Abgemeldet öffnet er das Anmelde-Sheet (07.12.2026).
- Ergebniskarte Anthrazit: Ersparnis in Maigrün, pinkes Prozent-Badge, Nettobelastung, gelber CTA „Leasing starten“.
- **Vereinfachtes Modell** (Rate ≈ Preis × 0,0286, §32a-Tarif vereinfacht, SV-Sätze mit BBG, Übernahme 17,5 %).
  Größenordnung stimmt mit businessbike überein, keine exakten Werte.

## 10. Konditionen
- Einheitlich: bis zu 2 Räder, Preisrahmen 749–4.500 €, 36 Monate, Kategorien Fahrrad/Pedelec/S-Pedelec.

## 11. Ideen für „Angaben“ (nicht umgesetzt)
Was der Arbeitgeber bei der Freigabe nicht braucht, aber Vertrag/Übergabe: Lieferadresse (online), Telefon für Händler,
Wunschtermin, Stellplatz (Versicherung), bei S-Pedelec Führerschein + Kennzeichen, Zustimmungen zur Datenweitergabe.
Bankverbindung nicht nötig (Gehaltsumwandlung).

## 12. Technik & Veröffentlichung
- **Browserleiste in Kachelfarbe (mobil, 07.12.2026):** Auf den Detailseiten wird `theme-color` auf die Kachelfarbe gesetzt (Grün/Gelb/Pink/
  Anthrazit), sonst Weiß. Färbt Statusleiste/URL-Feld im mobilen Browser. **Getestet: funktioniert in Safari auf dem iPhone** (07.12.2026).
  Edge und Firefox übernehmen die Farbe nicht (Browser-Entscheidung, nicht steuerbar). Zum Vorführen: Safari (iPhone) oder Chrome (Android).
  Homescreen-Start ist kein Thema (wird nicht genutzt).
- GitHub Pages aus diesem Repo (öffentlich). PWA-Meta-Tags für Standalone-Modus.
- Calmetta nicht öffentlich → Fira Sans. React/Leaflet lokal in `vendor/`.
- Ursprünglich zusätzlich als Claude-Artifact „fast-lane_extended“ veröffentlicht (privat).
- **Gears (intern, 07.12.2026):** `pnpm build` lädt den Prototyp zusätzlich auf Gears hoch (nur mit JobRad-Login).
  Feste Adresse (leitet immer auf den neuesten Upload): https://3594ea1d4986.gears.jobrad.dev/storage/christian.lampe/jobrad-plattform-kacheldesign/kacheldesign/main/index.html
  Namespace `christianlampe-ux` und `jobrad-gmbh/christians-sandbox` lehnt Gears ab („namespace not allowed“) → persönlicher Namespace.
- Gears verbietet per CSP `eval`/`new Function`. Deshalb bettet `tools/build.py` die Logik zusätzlich als normales Skript
  (`window.__dcLogicFactory`) ein, und `support.js` nutzt diese statt `new Function`, wenn vorhanden.

## 13. Leasing-Assistent statt FAQs (17.12.)
- Desktop (ab 992 px): auf allen vier Detailseiten rechts ein dauerhaft offenes Seitenpanel „Leasing-Assistent“
  mit Begrüßung je Seite und 4 typischen Fragen + „Mit Mensch sprechen“. Der runde Hilfe-Button entfällt dort.
- Mobil/Tablet: kein Fragekasten auf den Seiten (verworfen: am Seitenende bei langen Seiten sinnlos, nur auf
  Freigabe uneinheitlich). Der Bot-Button öffnet auf den Detailseiten direkt den Assistenten als Sheet mit
  Begrüßung und den Fragen des jeweiligen Bereichs; Antwort mit Link zum nächsten Schritt.
- Bei jedem Wechsel zwischen den Bereichen startet der Assistent leer mit den Fragen des neuen Bereichs.
- Antworten sind kuratiert (`botKB()`), je Seite und Freigabe-Status (offen, in Prüfung, erteilt, abgelehnt).
  Freie Fragen laufen über die alte Stichwort-Logik, sonst Verweis aufs Service-Team.
- Verworfen/zur Wahl gestanden: festes Eingabefeld unten (mobil, kostet ~110 px), beschrifteter Button mit Hinweis-Blase.
- Freigabe-Formular („Fast geschafft, Lena!“): Desktop lässt das Formular das Assistenten-Panel frei, der Assistent
  wechselt in den Kontext „Freigabe-Anfrage“ (Personalnummer, Abrechnungsnummer, Vorsteuerabzug, Zuschuss,
  Schloss-Nachweis, Daten; nach Ablehnung zusätzlich „Was muss ich bei der erneuten Anfrage beachten?“).
  Mobil: Bot-Symbol im Kopf des Formulars öffnet den Assistenten darüber, Eingaben bleiben erhalten.
  Tooltips haben „Mehr dazu fragen“ → öffnet den Assistenten mit der passenden Frage.
- Status „In Prüfung“: Badge in der Seitenleiste schwarz mit weißer Schrift (ohne Uhr), auf der Übersicht neben „Freigabe wird geprüft“ noch gelb (Variante D). Badge-Farbsystem 2
  (weiß + farbiges Symbol) wurde gebaut, aber auf Wunsch nicht übernommen.

## 14. Weitere Änderungen (17.12., nachmittags)
- **Angebote:** Wählt man ein Angebot, solange die Freigabe fehlt, erscheint unten in der Card ein rosa Hinweis
  „Du brauchst noch deine Freigabe“ + schwarzer Button „Freigabe anfragen“ (→ Freigabe-Seite). Text je Händlertyp
  (Fachhändler: mitnehmen / Online: bestellen). Abgelehnt: „Freigabe erneut anfragen“. In Prüfung: nur Text, kein Button.
  Erteilt: kein Hinweis. Offene Frage: auch in der Detailansicht „Angebot ansehen“?
- **Startseite (öffentlich):** Hero-Foto niedriger (Desktop max. 340 px, mobil 190 px). Neues Foto (Radfahrerin
  im Vordergrund mittig zugeschnitten) im eigenen Slot `hero-photo-kd` – der alte Slot `hero-photo` bleibt für v3 unverändert.
- **Leasing-Assistent am Desktop einklappbar:** Button »» im Kopf; eingeklappt erscheint der runde Bot-Button
  unten rechts (klappt wieder auf). Bleibt beim Seitenwechsel eingeklappt. „Mehr dazu fragen“ in Tooltips und das
  Bot-Symbol im Formular klappen ihn automatisch auf. Zustand `botCollapsed`.
- **Freigabe-Formular:** Fortschrittsbalken (Segmente) entfernt.
- **„Zurück“** im Hero ohne Kreis, nur Pfeil + Wort.
- **Rate (Variante E):** Die dunkle Raten-Leiste unter dem Hero ist weg. Stattdessen eine ruhige Textzeile im Hero
  (alle vier Detailseiten und dunkler Hero auf „Dein Leasing“, Desktop + mobil), Werte aus `rl` in `renderVals()`:
  - nichts berechnet: „Deine Rate ist noch nicht berechnet. Wähle ein Angebot oder rechne mit dem JobRad®-Rechner“
  - aus dem Rechner: „Deine Rate: ca. X € netto bzw. Y € brutto im Monat“ / „Aus deinem Rechner, Beispiel mit … € Radpreis · Angaben ändern“
  - Angebot gewählt: dito / „Berechnet mit deinem Angebot „…“ · So setzt sich die Rate zusammen“
  Mobile Raten-Leiste über der Tab-Bar gibt es im Leasing nicht mehr (nur noch im Warenkorb).
- **Verworfen:** Vorschläge „Detailseiten vereinfachen“ (flacher Hero, weniger Inhalte) – nicht umsetzen.
- **Prozessdarstellung (in Arbeit):** Bilder zu User-Flow, Zustandsdiagramm, Swimlanes, Sequenzdiagramm,
  Service Blueprint und Zustandstabelle wurden gezeigt. Offen: welche Darstellung ausarbeiten, und ob als
  draw.io/Gliffy/Whiteboard in Confluence (Atlassian-Verbindung besteht im Claude-Chat).
