---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its chapters, pages, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

Explainer "Reformation und Glaubenskriege" (Geschichte, Strang `geschichte/fruehe-neuzeit`), Deutsch und Englisch, Anrede „du“ / "you".

## Curriculum

Geschichte, Sekundarstufe I, Richtstufe 7-8, jede Seite ohne Klassenangabe im Text. Orientierung: Lernlandkarte Geschichte (lernapps.net/apps/map/geschichte/) und Lehrpläne HE, BY, NW; kein Lehrbuch wird gefolgt.

## Competencies

Alle ids stehen auf der Lernlandkarte, Strang `geschichte/fruehe-neuzeit`.

- Kapitel `luther`: Seiten `kritik` (kritik-an-der-kirche), `luther` (luther-und-reformation), `ausbreitung` (ausbreitung-der-reformation). Recap `start` (glaube-im-mittelalter, buchdruck).
- Kapitel `bauern-fuersten`: `bauernkrieg` (bauernkrieg), `religionsfriede` (augsburger-religionsfriede). Recap `start` (grundherrschaft, fuerstenmacht).
- Kapitel `krieg-angst`: `ursachen` (dreissigjaehriger-krieg), `folgen` (folgen-des-dreissigjaehrigen-krieges), `friede` (westfaelischer-friede), `hexen` (hexenverfolgung). Recap `start` (pest).

## Content structure

Jede Seite: Abschnitte `einstieg` (Leitfrage, Material), `erklaerung`, `quelle` (Quelle als `quote` oder `figure` mit Quellenkärtchen als `table`), `uebung` (mindestens vier Übungen von verschiedener Art). Eine Übung zielt nur auf Fehler, die die Seite im sichtbaren Text erklärt hat (`scope` zählt nicht). Kapitelanfang: `ZeitstrahlAnzeige`. Karten: `KarteAnzeige`. Letzte Seite jedes Kapitels endet mit einem Urteil (Leitfrage, begründete Antwort). Letzte Seite des Explainers: Gegenwartsbezug. Wiederholungsseiten (`start`) sind kurz, ohne neue Inhalte.

## Terminology

Konfession, Flugblatt, Ablass, Landesherr, Reichstag, Religionsfriede. Figuren: **Martin Luther** (echt, spricht nur mit Worten aus Quellen), **Hans** (erfunden, Bauer aus Thüringen, gestützt auf Quellen). Fachwörter beim ersten Vorkommen auf jeder Seite erklären; ein Glossarbegriff (`definition`) nur einmal in der App. Jahre: „1517“, „16. Jahrhundert“; Englisch „1517“, "16th century".

## Exercise patterns

`single-choice`, `multiple-choice`, `true-false`, `number`, `ordering` (keine Zahl in den Optionen), `matching` (Perspektiven: Bauern/Luther; Flugblatt-Mittel). Beispiel: `src/luther/luther.yaml`.

## Figures

`ZeitstrahlAnzeige` und `KarteAnzeige` (Kopien aus der Vorlage des Orchestrators, nur Anzeige). Grundkarte Europa `src/data/europa-grundkarte.yaml`, Gebiete in `src/data/konfessionen-gebiete.yaml` (grob, eigene Zeichnung). Bilder in `src/images/`, nur gemeinfrei oder frei lizenziert mit Nachweis.

## Wiederkehrende Komponenten

Eingeführt wird mit kleiner Szene (was man sieht, was man bedienen kann); spätere Seiten nennen nur die Aufgabe. Gezeigt wird nur, was die Seite braucht und erklärt.

| Name | Einführung | Bedienung | Begriffe | Beschriftungen |
|---|---|---|---|---|
| Zeitstrahl (`ZeitstrahlAnzeige`) | `luther/start` | nur ablesen | Zeitstrahl, Epoche, Urgeschichte, Antike, Mittelalter, Neuzeit, ≈ | „Der ganze Zeitstrahl“; keine `frueher`-Marken |
| Karte (`KarteAnzeige`) | `luther/ausbreitung` | Knöpfe wählen den Stand, Start beim frühesten; Karten mit nur einem Stand ohne Knöpfe | Stand, Konfession, gemischt, neu | `neuLegende` „neu“ / "new"; „Konfessionskarte des Reiches.“; Gebiete „Name (Konfession)“, kurz; Muster 1 katholisch, 2 lutherisch, 3 reformiert, 4 gemischt. Muster 5 und 6: Schweden und Frankreich, in der Kriegskarte Heereszug und Verluste. Nur Orte, die die Seite nennt. Stände nur für Vergleiche über die Zeit, sonst zwei Karten (sonst erscheint „neu“ zu Unrecht) |
| Quellenkärtchen (`table`) | `luther/kritik` | nur lesen | Was? Wer? Wann? Für wen? Warum?, Überrest, Tradition (je Seite kurz erklärt) | „Quellenkärtchen zu …“ |

## Sources

Fachliteratur, Wikimedia Commons (Bilder), Zwölf Artikel (1525), Luthers Thesen (1517), Junius-Brief (1628) in eigener Übersetzung oder Nacherzählung, als solche gekennzeichnet.

## Adding a chapter or round

1. Seite als YAML in `src/<kapitel>/<seite>.yaml`, Ids wie oben.
2. In `pages` der `chapter.yaml` und `chapters` der `src/app.yaml` eintragen.
3. Kompetenz-id der Lernlandkarte in `competencies`.
4. `npx vp check --fix`, `npx vp build`, `npx --no -- lernapps check`.

## Rules learned from mistakes

- Eine Quelle ist nie ohne Quellenkärtchen (`table`, Zeilen Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?).
- `ordering`: keine Zahl in den Optionen, auch kein Jahr.
- Glossarbegriffe (`definition`) nur einmal in der App; auf anderen Seiten im Text kurz erklären.
- Alte Quellen nur in eigener Übersetzung oder Nacherzählung, als solche benannt.
- Daten in `src/data/` müssen alle von einem Block benutzt werden.
