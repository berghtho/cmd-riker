---
name: ansichten
description: Sechs Ansichten eines Themas festlegen, mit freigegebenen Konzepten und passenden realen Vorbildern vergleichen, Schwächen verbessern und jede Änderung aus mindestens drei Blickwinkeln bei Tag und Abend vor und nach dem Umbau prüfen. Bei /ansichten <Thema> anwenden oder wenn der Nutzer einen Ort, eine Figur, ein Fahrzeug, ein Gebäude oder eine Anlage in einem Spiel oder einer 3D-Szene detailreicher, fehlerfreier und glaubwürdiger sehen will. Opus 5.6, Fable 5.2, Neon und Astra 6.3 bewerten bis 8/10.
---

# Ansichten verbessern

Lies zuerst die Projektwerte in `.agents/skills/ansichten/references.yaml` im Projekt, sonst in `.claude/skills/ansichten/references.yaml`. Dort stehen Vorlagen, Aufnahmewerkzeug, Ablageort, Prüfungen, Council und Abweichungen; diese Werte gehen dieser Anleitung vor. Die Regeln in der `AGENTS.md` des Repos gelten zusätzlich. Fehlt die Datei, leite die Werte aus dem Repo ab, nenne deine Annahmen und biete an, sie nach [references.example.yaml](references.example.yaml) anzulegen. In den lokalen Ordner gehört keine `SKILL.md`.

Argument ist das Thema, etwa Spielfigur, Bahnhof oder Geländemotorrad. Optional legt der Nutzer Anzahl der Ansichten, Zielnote oder Mitglieder des Council fest. Fehlt das Thema auch im Gespräch, frage einmal danach.

Nenne am Anfang das Ziel in einer Zeile. Ohne andere Angabe: sechs Situationen, je Situation mindestens drei vergleichbare Blickrichtungen bei Tag und Abend, eine Vergleichsgalerie, bestandene Prüfungen des Repos und vier Bewertungen von mindestens 8/10 in derselben Runde. Die persönliche Abnahme bleibt beim Nutzer.

## 1. Thema eingrenzen

- Lies den zugehörigen Code, die Szenen, Modelle, Werkzeuge, bisherigen Prüfungen und Konzepte. Halte den Zustand vor dem Umbau als lokalen Commit fest. Fremde ungesicherte Änderungen nicht mit einchecken.
- Bei Orten verschiedene Standpunkte wählen, bei Objekten verschiedene Situationen: nah, fern, innen, außen, in Bewegung, bei Nacht, im Zusammenspiel mit der Umgebung. Die Ansichten decken verschiedene Bauteile ab und liegen dort, wo Spieler wirklich hinkommen. Bei Figuren auch die Gelenke prüfen und die Ausrüstung, soweit sie zum Auftrag gehört.
- Notiere für jedes Bild Ort, Blickrichtung, Licht, Wetter, Bewegung und Zeitpunkt. Spielbare Zustände verwenden. Zusätzliche Detailkameras und künstliches Prüflicht kennzeichnen.

## 2. Vorlagen auswählen

- Je Ansicht ein bis drei Vorlagen mit Quelle verlinken. Eine vom Nutzer benannte Referenz hat Vorrang. Verworfene Varianten nicht stillschweigend zurückholen.
- Wo es reale Vorbilder gibt, passende Fotos ergänzen. Externe Bilder nur als verlinkte Vergleichsgrundlage verwenden, keine fremden Assets ins Projekt übernehmen.
- Benenne prüfbare Merkmale wie Maße, Proportionen, Materialien, Oberflächen, Silhouette, Kontaktpunkte, Übergänge, Dichte und Licht.

## 3. Ausgangslage aufnehmen

- Nutze den Aufnahmeablauf des Repos oder lege einen getrennten an. Die Diagnose gehört weder in den normalen Build noch in die normale Testreihe. Kein Eingriff in Maus, Tastatur, Desktop, persönliche Notizen oder Spielstände des Nutzers.
- Je Situation mindestens drei feste Blickrichtungen bei Tag und Abend aufnehmen. Startzustand, Seed, Simulationsschritte, Objekt- und Kameratransformation, Brennweite und Licht bleiben zwischen den Serien gleich. Hat das Projekt keine Uhr, genügen zwei reproduzierbare Lichtstellungen.
- Speichere pro Motiv, Blick und Licht je ein Bild für vorher und nachher. Bewahre die Ausgangsserie.

## 4. Schwächen analysieren

- Je Ansicht getrennt festhalten:
  - **Fehler**: durchstoßende oder schwebende Teile, Lücken, Flimmern, falsche Höhen, Maße oder Schichtung, störende Verdeckungen, Sprünge in Sichtweiten.
  - **Detailmangel**: was die Vorlagen zeigen und das Projekt nicht.
  - **Glaubwürdigkeit**: Licht, Material, Abnutzung, Belebung. Ton nur anhand vorliegender Belege beurteilen.
- Reproduziere Fehler vor der Korrektur. Benenne Bild oder Messung als Beleg. Vermutete Ursachen kennzeichnen.

## 5. Verbessern

- Behebe Fehler vor Detailarbeit. Ändere nur das angefragte Thema. Schone Bildrate und Speicher durch geteilte Ressourcen, klare Sichtbarkeitsregeln und wenige Zeichenaufrufe. Miss im Zweifel.
- Prüfe betroffene Aktionen mit der Spielsimulation, etwa Gehen, Klettern, Lenken und Einsteigen, nicht nur das Bild. Neue Logik möglichst unabhängig von der Szene testen.

## 6. Vergleichen

- Öffne die Bilder tatsächlich, untersuche Auffälligkeiten in voller Größe und beschreibe beabsichtigte und unbeabsichtigte Unterschiede. Je Änderung mindestens drei Perspektiven direkt vergleichen.
- Miss, was sich messen lässt, etwa Bodenabstand, Handkontakt, Begehbarkeit oder Zahl sichtbarer Teile, und nenne die Zahlen.
- Erstelle eine lokal nutzbare HTML-Galerie mit allen Vorher-Nachher-Paaren, Vorlagen samt Quellen und Ergebnissen.
- Führe die Prüfungen des Repos aus und prüfe die Galerie. Keine bezahlten Dienste in automatisierten Tests.

## 7. Council

- Nutze den Skill `council` mit vier Mitgliedern, parallel, nur lesend und mit hohem Denkaufwand, soweit einstellbar: Claude Opus 5.6, Claude Fable 5.2, Gemini Neon und Codex Astra 6.3 (`gpt-6.3-astra`). Fehlende Mitglieder melden und nicht ersetzen.
- Gib jedem Mitglied Thema, Situationen, Galerie und Bildpfade, Vorlagen, Änderungsliste und die Frage nach einer Note von 1 bis 10 für Detailreichtum, Fehlerfreiheit und Immersion mit konkreten priorisierten Vorschlägen. Bildzugriff bestätigen lassen.
- Prüfe jeden Befund an den Bildern. Erst nach Ende der Runde ändern. Überzeugende Hinweise umsetzen, abgelehnte mit Grund festhalten. Nach Korrekturen die Bilder erneuern und alle erneut prüfen lassen, bis in derselben Runde alle die Zielnote erreichen. Nach drei Runden ohne Fortschritt beim Nutzer nachfragen.

## 8. Bericht

- Je Situation in einem Satz die Änderung erklären. Galerie, Noten jeder Runde, offene Vorschläge und Einschränkungen nennen. Bei einem offenen PR die vier Zeilen der Council-Tabelle dort ergänzen.
- Automatische Tests, eigenes Spielen und Nutzerurteil auseinanderhalten. Sage, was du nicht hören oder von Hand spielen konntest.
- Dauerhafte projektspezifische Erkenntnisse gehören in die `references.yaml` oder die Dokumentation des Projekts, nicht in diesen Skill. Mit letzter Prüfung und Ergebnis abschließen.
