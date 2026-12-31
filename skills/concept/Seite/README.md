# Vergleichsseite

`python bauen.py <Arbeitsordner>` füllt `vorlage.html` und schreibt nach `<Arbeitsordner>/Seite`. Braucht Pillow.

## seite.json im Arbeitsordner

```json
{
  "titel": "Werkbank auswählen",
  "frage": "Welche Werkbank soll es werden?",
  "motive": [
    {"id": "werkbank", "titel": "Werkbank", "text": "Steht in der Basis.", "format": "3:2",
     "punkte": [[412, 530]], "punkteMass": [1536, 1024]}
  ]
}
```

`format` gilt für alle Bilder des Motivs, Standard ist 3:2. `punkte` ist freiwillig: Bildpunkte einer Vorlage, die man auf der Seite einblenden kann, bezogen auf `punkteMass`. Mit `"empfehlung": "<Kennung>"` markiert ein Motiv einen Entwurf.

## angaben.json im Ordner jedes Künstlers

`Runde-<n>/<Künstler>/angaben.json`:

```json
[
  {"id": "werkbank-neon-1", "motiv": "werkbank", "datei": "werkbank-A.png", "name": "Klappaltar",
   "modell": "Neon mit Nano Banana 3", "idee": "Ein Satz zum Entwurf.", "schwaeche": "Ein Satz, was nicht passt."}
]
```

Alle Felder sind Pflicht. `id` ist überall eindeutig, besteht aus Kleinbuchstaben, Ziffern und Bindestrichen und ändert sich nicht mehr, sobald die Seite veröffentlicht ist. `"weglassen": "Grund"` hält ein Bild von der Seite fern.

## Auswahl

Die Seite speichert je Motiv ein Dokument `auswahl/<Motiv>` mit `wahl` (Liste der Kennungen), `keine` (true oder false), `wunsch` und `zeit`.
