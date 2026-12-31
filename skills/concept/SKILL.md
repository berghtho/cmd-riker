---
name: concept
description: Concept-Art zu einem Thema von drei Künstlern parallel entwerfen lassen (Neon mit Nano Banana 3, Opus 5.6 mit Higgsfield, Astra 6.3 mit dem Bildwerkzeug von Codex) und die Ergebnisse auf einer Vergleichsseite mit Mehrfachauswahl zeigen. Bei /concept <Thema> anwenden oder wenn der Nutzer neue Konzeptbilder, Entwürfe oder Varianten zu Fahrzeugen, Gegnern, Ausrüstung, Bauteilen oder Orten möchte.
---

# Konzepte entwerfen

Lies zuerst die Projektwerte in `.agents/skills/concept/references.yaml` im Projekt, sonst in `.claude/skills/concept/references.yaml`. Dort stehen Arbeitsordner, übliche Vorlagen, Künstler, Ablage der Auswahl und Abweichungen; diese Werte gehen dieser Anleitung vor. Die Regeln in der `AGENTS.md` des Repos gelten zusätzlich. Fehlt die Datei, leite die Werte aus dem Repo ab, nenne deine Annahmen und biete an, sie nach [references.example.yaml](references.example.yaml) anzulegen. In den lokalen Ordner gehört keine `SKILL.md`.

Argument ist das Thema, etwa „vier Fahrzeuge“ oder „Werkbank“. Optional nennt der Nutzer Anzahl der Entwürfe, Künstler, Format, Vorlagen oder ein Budget. Fehlt das Thema auch im Gespräch, frage einmal danach.

Nenne am Anfang das Ziel in einer Zeile. Ohne andere Angabe: je Motiv zwei Entwürfe pro Künstler, eine Vergleichsseite, danach wählt der Nutzer. Die Auswahl gilt für das Bild. Sie legt weder Regeln noch Umfang des Projekts fest.

## 1. Auftrag klären

- Zerlege das Thema in Motive. Jedes Motiv bekommt eine eigene Auswahl auf der Seite.
- Lies, was der Nutzer dazu schon gesagt hat, und die passenden Dokumente. Trenne im Auftrag Vorgaben des Nutzers, feste Punkte aus dem Projekt und deine eigenen Ideen.
- Frage in einer Runde nach dem, was sich nicht nachlesen lässt und das Bild wesentlich ändert, etwa: Was muss gleich bleiben? Welche Geschichte steckt dahinter? Was gefällt am Bisherigen nicht? Sonst triff eine Annahme und nenne sie.
- Gibt es ein Modell, zu dem das Bild passen muss, erzeuge pro Motiv eine Vorlage, die nur zeigt, was bleiben muss: Gelenke, Räder, Sitz, Maßraster, Kamera. Gib nicht das alte Modell als Vorlage mit, sonst kleben die Entwürfe erfahrungsgemäß zu nah daran.
- Wähle eine Kamera und ein Format für alle Entwürfe eines Motivs, sonst lassen sie sich nicht vergleichen. Für Objekte: schräg von vorne, 3:2, ruhiger neutraler Hintergrund, nur das Motiv.

## 2. Ordner und gemeinsamer Auftrag

Arbeitsordner ist `workspace` aus der `references.yaml`. Ohne Angabe nimm `Konzepte/<Thema>-<JJJJ-MM-TT>` im aktuellen Projektordner und nenne den Pfad. Darin:

- `auftrag.md`: der Text, den alle drei Künstler gleich bekommen. Er enthält Motive, feste Punkte, Geschichte, Gestaltungssprache, bisherige Wünsche, Kamera, Format und absolute Pfade der Vorlagen. Dazu gehören die Vorlagen aus der `references.yaml` und bereits gewählte Entwürfe, die dazu passen müssen.
- `seite.json`: Titel, Einleitung und Motive der Vergleichsseite, siehe [Seite/README.md](Seite/README.md).
- `Runde-1/Neon`, `Runde-1/Higgsfield`, `Runde-1/Codex`: je ein Ordner pro Künstler. Weitere Runden bekommen eigene Ordner.

Schreibe in den Auftrag außerdem:

- Je Motiv deutlich verschiedene Entwürfe: andere Silhouette und andere Idee, keine Umfärbung.
- Glaubwürdige Geometrie: Symmetrisches liegt auf der Mittelebene, nichts schwebt, jedes Teil ist befestigt, bewegliche Teile haben Platz.
- Keine Texte, Logos, realen politischen Symbole, Hilfslinien oder Zusatzansichten im Bild.
- Jedes Bild in voller Größe öffnen und gegen Vorlage und Auftrag prüfen. Höchstens drei Versuche je Bild.
- Selbst arbeiten, keine Subagenten starten, nur in den eigenen Ordner schreiben, nichts committen, keinen Prozess laufen lassen.
- Die Ordner der anderen Künstler nicht öffnen. Ihre Entwürfe sollen unabhängig sein.
- Im eigenen Ordner abgeben: die Bilder, `prompts.txt` mit den verwendeten Prompts und `angaben.json` nach [Seite/README.md](Seite/README.md). Gib den Künstlern den absoluten Pfad dieser Datei mit. In `angaben.json` stehen je Bild Name, Idee, bekannte Schwäche und das tatsächlich benutzte Bildmodell.
- Fehlt das vorgesehene Bildwerkzeug, melden und aufhören. Keinen Ersatz mit Code zeichnen und kein anderes Werkzeug nehmen.

## 3. Drei Künstler starten

Alle drei gleichzeitig, mit frischem Kontext und hohem Denkaufwand. Prüfe vorher mit `orchestrator_capabilities`, ob die Modelle verfügbar sind.

| Künstler | Modell | Ziel in `delegate_task` | Bildwerkzeug |
|---|---|---|---|
| Neon | Gemini 4 Neon | `antigravity`, `gemini-4-neon`, `thought_level: high` | eingebautes Nano Banana 3 |
| Higgsfield | Claude Opus 5.6 | `claudeAgent`, `claude-opus-5-6`, `effort: high` | Higgsfield-CLI, Skill `higgsfield-generate` |
| Codex | Astra 6.3 | `codex`, `gpt-6.3-astra`, `reasoningEffort: high` | eingebauter Skill `imagegen` |

Läuft der Hauptagent selbst in Claude Code, startet er Opus mit dem eigenen Agent-Werkzeug und `effort: high`. Fehlt ein Künstler, nenne ihn und mache mit den anderen weiter. Ersetze ihn nicht stillschweigend.

Nur für Higgsfield:

- Der erste Entwurf je Motiv kommt aus `flux_3_1_image`, der zweite aus `muse_image_2_0`. Nano Banana und GPT Image decken die anderen beiden Künstler ab. Am 24. Dezember 2026 kostete ein Bild mit FLUX 1 Credit und mit Muse 0,25 Credits. Kling Image und Seedream 5.0 Pro lehnte der damalige Tarif ab.
- Einen Auftrag nach dem anderen senden, mit `--wait --json`. Das Bild aus der Ergebnisadresse sofort herunterladen.
- Stand der Credits vorher und nachher melden. Vor dem Start `higgsfield generate cost` für alle geplanten Bilder samt Wiederholungen zusammenrechnen. Reicht das Guthaben nicht oder überschreitet es ein genanntes Budget, vor dem Start melden. Nie Credits kaufen oder den Tarif ändern.
- Kontodaten wie die E-Mail-Adresse nicht in Dateien oder Berichte schreiben.

## 4. Bilder prüfen

- Öffne jedes Bild selbst in voller Größe. Vergleiche es mit dem Auftrag und, falls vorhanden, mit der Vorlage. Ergänze in `angaben.json` unter `schwaeche`, was der Künstler übersehen oder beschönigt hat.
- Zeige auch Entwürfe mit Schwächen. Lass nur weg, was den Auftrag klar verfehlt oder kaputt ist: `weglassen` mit Grund eintragen und dem Nutzer nennen.
- Halte Beobachtung und Geschmack auseinander. Empfiehl höchstens einen Entwurf je Motiv und sage, warum.

## 5. Vergleichsseite

- `python <Ordner dieses Skills>/Seite/bauen.py <Arbeitsordner>`, beide Pfade absolut, erzeugt `Seite/index.html`, die Bilder und `Seite/dateien.json` mit der Liste zum Veröffentlichen.
- Veröffentliche die Seite privat als Artefakt mit `publish_files`. Danach `declare_capabilities` mit `{"db":{"rules":[{"path":"","read":"view","write":"owner"}]}}`. So kann der Nutzer auswählen und du kannst es lesen. Notiere die Kennung in `seite.json` unter `artefakt`.
- Lies mit `db_list` die Sammlung `auswahl`, um den Zugriff zu prüfen. Fehlt das Artefakt-Werkzeug, gib den Pfad der lokalen Seite an. Dort überträgt der Knopf „Auswahl als Text kopieren“ das Ergebnis.
- Gib dem Nutzer Link, Zahl der Entwürfe, verbrauchte Credits, fehlende Künstler und weggelassene Bilder. Nenne die Annahmen, die du für den Auftrag getroffen hast.

## 6. Auswahl und nächste Runde

- Der Nutzer kann je Motiv mehrere Entwürfe wählen, „Keiner davon“ anklicken und Wünsche dazuschreiben. Lies die Auswahl, sobald er sich meldet, und gib sie zur Bestätigung in einem Satz wieder.
- Mehrere gewählte Entwürfe bedeuten: engere Wahl oder Mischung. Der Wunschtext entscheidet. Ist er leer, frage nach.
- Eine weitere Runde bekommt die gewählten Bilder als Vorlage und die Wünsche als Text. Soll ein Entwurf erhalten bleiben und nur eine Änderung oder weitere Ansicht bekommen, nimm das Werkzeug, aus dem er stammt. Ein Wechsel hat bei einem früheren Entwurf die Qualität sichtbar gesenkt.
- Die neue Runde kommt auf dieselbe Seite. Kennungen alter Entwürfe bleiben gleich, damit die Auswahl erhalten bleibt.
- Ist die Wahl getroffen, lege die gewählten Bilder als JPG unter `selected` aus der `references.yaml` ab und beschreibe sie daneben: Vorgabe des Nutzers, Vorschläge des Agenten, Herkunft, bekannte Abweichungen, Datum und ob der Nutzer die Wahl ausdrücklich als endgültig bezeichnet hat.
- Für ein 3D-Modell braucht Tripo Ansichten von vorne, links, hinten und rechts. Biete sie an, erzeuge sie erst auf Wunsch.

## 7. Abschluss

- Behalte Originale, Prompts und die Seite, solange eine Auswahl offen ist. Danach dürfen misslungene Versuche und Zwischenbilder weg.
- Berichte, welche Prüfung zuletzt lief, und prüfe in einem Git-Repo `git status --short`.
