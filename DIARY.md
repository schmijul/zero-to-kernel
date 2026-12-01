# DIARY — Arbeitsnotizen (Julian + Claude)

Notizen für uns selbst, Grundlage für spätere Doku. Neueste Einträge oben.

## 2026-12-01 — Vor Lektion H0: Setup und Secret-Schutz

**Entschieden**
- Secret-Schutz in drei Schichten: `.gitignore` (`.env`, Schlüsseldateien …), Pre-commit-Hook `tools/githooks/pre-commit` → `tools/check_secrets.py`, derselbe Scan in CI (`--all`).
- Setup-Abschnitt im README: `python3 -m venv .venv`, `pip install -e "compiler[dev]"`, `git config core.hooksPath tools/githooks`.

**Versucht / was funktioniert hat**
- Scanner gegen Wegwerf-Repo in /tmp getestet: `.env`, `API_KEY = "…"` und `ghp_…`-Token werden erkannt; echtes Repo und gesamte History sauber.
- H0-Lab headless geprüft (Desktop 1280 px, Mobil 390 px): keine Konsolenfehler. H0-Aufgabe auf Python 3.12.3 nachgeprüft: `LOAD_CONST 5`, `2 + x + 3` bleibt ungefaltet.

**Was nicht funktioniert hat und warum**
- Commit `efd2a27` hatte die 223-zeilige GitHub-`.gitignore` durch 6 Zeilen ersetzt → `.env` & Co. waren ungeschützt. Neu geschrieben.
- `python` existiert auf Julians Rechner nicht (nur `python3`), kein venv → `check.py`-Befehle liefen ins Leere. Mit aktiviertem `.venv` geht `python` wieder.

**Offen**
- H0-Animation (`media/h0-pipeline.mp4`) weiterhin Platzhalter; Lektion funktioniert ohne.
- UIR-Spec nach `docs/spec/uir.md` vor B1.

## 2026-11-23 — Werkzeuge für Visuals

**Entschieden**
- Hardware-Module (H2, H4–H7) mit dem *teardown*-Skill (MIT, three.js, interaktive 3D-Seite + Video) in Claude Code bauen; ein kleines Simulationsmodell (Eingang z. B. Taktzyklus) treibt 3D-Ansicht und Zähler.
- Compiler-Konzepte (H0, B1, H3) als 2D-Lab + kurzer Kreidetafel-Clip.
- Arbeitsort: Claude Code im Repo (Tests, check.py, Commits); `CLAUDE.md` hält die Regeln fest.

**Versucht**
- Motion-Clips für H0 (Pipeline) und B1 (Hash-Consing) im Chat gebaut; Export als MP4/GIF durch Julian nach `lessons/<id>/media/`.

**Was nicht funktioniert hat und warum**
- H0/B1-Clips sind Compiler-Konzepte, keine Hardware → Julian vermisste Hardware-Animationen. Ursache: Session 1 enthält kein Hardware-Modul; erstes echtes ist H1/H2.
- Teardown-Beispiele sind Maschinen mit einem Eingang (Kurbelwinkel); eine GPU hat keine Kurbel → eigenes Mini-Modell nötig.

**Offen**
- Teardown-Prototyp H6 (GPU-SM) als Stilprobe.
- Clips exportieren und einbinden.
- UIR-Spec nach `docs/spec/uir.md`.

## 2026-11-19 — Session 1 (H0 + B1) gebaut

**Entschieden**
- Repo soll auch als Kurs für andere taugen → README „Take the course yourself“, Zielleser ohne Vorwissen.
- Format: `lesson.md` als Quelle, `try-it.html` als eigenständiges Lab (Doppelklick, kein Build), Quiz mit `<details>`.
- B1-Schnittstelle bewusst minimal: nur `parse(text)` und `run(text)`; Innenleben ist Julians Design.
- CI läuft nur bis `PROGRESS` → grün während der Arbeit, rot bei Regression.

**Versucht / was funktioniert hat**
- H0-Lab: Tokens → Baum → IR → Maschinencode, Schalter für Constant Folding und Hash-Consing. Logik in Node getestet, Screenshots Desktop + Mobil geprüft.
- CPython-Beleg geprüft (3.12): `dis("y = (2 + 3) * x")` zeigt `LOAD_CONST 5`; `2 + x + 3` wird nicht gefaltet → Aufgabe in H0.
- Syllabus-Tests B1 gegen Wegwerf-Referenz (nicht im Repo) grün; Mutant ohne Hash-Consing fällt durch → Tests fangen das Wichtige.

**Was nicht funktioniert hat und warum**
- Lab v1: Erklärtexte neben durchgestrichenen IR-Zeilen liefen aus der Spalte → Notiz in eigene Zeile.
- Lab v1: mit Folding *und* Reuse wurden Konstanten als „reused“ markiert, obwohl inlined → bei Folding Konstanten nie per Reuse markieren.
- Erstes Skript-Setup scheiterte an `/bin/sh` ohne Brace-Expansion → `bash` explizit.

**Offen**
- Animationen H0 (Pipeline) und B1 (Hash-Consing) noch Platzhalter.
- UIR-Spec fehlt; B1-Syntax nur aus Syllabus-Beispielen → nach Spec-Import Lektion + Tests prüfen.
- Gegner-Tests B1 erst, wenn `test_mine.py` existiert.

## 2026-11-19 — Projektstart

**Entschieden**
- Selbststudium nach CMU 10-411 (George Hotz), Blöcke statt Wochen, Ausgangskriterium statt Deadline.
- Compiler in Python; erzeugt C (ab B3) und CUDA (ab B8). Claude schreibt keinen Compiler-Code.
- Hardware-Spur H0–H7 vor den Blöcken, die sie brauchen; Zielleser ohne Hardware-Erfahrung.
- Fabrik-Metapher nur als Einstieg, immer mit echtem Namen und benannter Bruchstelle.
- Lektionsinhalte Englisch, Arbeit zwischen uns Deutsch.
- Lektionen just in time erzeugen, nicht alle vorab.
- Repo-Name `zero-to-kernel`, „self-teaching experiment“.

**Versucht**
- C-Auffrischung als Aufgabe 0.1 vorab → verworfen: nicht hotz-like, C kommt erst in B3 → just in time.
- Motion-Clip H3 (Strides, Kreidetafel-Stil, 20 s) ohne Lektionskontext.

**Was nicht funktioniert hat und warum**
- Clip allein lehrt nicht: Warum fehlte, allgemeine Formel fehlte, Compiler-Bezug fehlte.
- Buchstaben A–F im Clip nirgends erklärt (Werte vs. Adressen) → erster Testleser-Fund → Regel „Jedes Symbol beim ersten Auftreten benennen“ + Bildsprache-Tabelle im Style Guide.

**Was funktioniert hat**
- Stil (handgezeichnet, helles Papier) ist ok; Prinzip von Reshape/Permute kommt rüber.

**Offen**
- Inhalt des technischen Syllabus-Gists (UIR-Spec) nach `docs/spec/` kopieren.
- GPU-Zugang erst ab B8 klären.
