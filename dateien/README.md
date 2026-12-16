---
stand: f9a057e
datum: 2026-12-16
---

# Dateien zum Buch (Download-Seite)

Dieser Ordner wird von `master` als GitHub Pages veröffentlicht:
<https://cgommel.github.io/crypto-book/> (`.github/workflows/pages.yml`).
Die Adresse steht im Buch in jeder Materialzeile (`\dateienlink`); jede
Erwähnung einer Datei von dieser Seite trägt dort das Download-Zeichen
(`\datei{name.txt}` in `latex/befehle.tex`).

Zwei Bereiche, bewusst getrennt:

| Seite | Inhalt | Dateien |
|---|---|---|
| `index.html` | **Material für die Arbeit** | `chiffrat.txt`, `prosa.txt`, `brief.txt`, `raetsel.txt` |
| `loesungen.html` | **Lösungen zur Kontrolle** | `loesungen/loesung_*.py` |

Alle Dateien sind Kopien aus `latex/code/etappeN/`. Die Lösungen tragen den
Vorsatz `loesung_`, damit ein Download nie Gretas eigene Datei überschreibt.

## Pflege

1. Neue Datei in `latex/scripts/dateien_abgleich.py` eintragen (Material oder
   Lösung).
2. `make dateien` kopiert.
3. Auf der passenden Seite verlinken. `make test-code` scheitert, solange
   eine Kopie veraltet ist, ein Link fehlt oder eine Lösung auf der
   Materialseite steht.
