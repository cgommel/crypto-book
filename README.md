---
stand: 79b36be
datum: 2026-12-16
---

# Alice und Bob im Chiffrenland

Schwesterbuch zu [„Das Geheimnis der Redundanz"](../redundancy-book). Greta
kommt alle zwei Wochen einen ganzen Tag ins Büro ihres Onkels und lernt
Kryptographie — von der Häufigkeitsanalyse über AES, RSA und elliptische Kurven
bis zum Entwurf eines Schließsystems für ihre Schule. Jede Chiffre wird erst
gebaut (Bleistift, dann Python) und danach von ihr selbst gebrochen. Alice und
Bob, die zwei Dauerfiguren der Kryptographie, nehmen sie mit in den
Kaninchenbau; das Buch spielt immer wieder auf „Alice im Wunderland" an.

**Status:** Vorwort, Einführung, Etappe 1 (Cäsar, Buchstabenersetzung,
Häufigkeitsanalyse), Etappe 2 (Kennzahl für Sprache, automatischer
Cäsar-Brecher) und Etappe 3 (Vigenère, Kasiski-Test, Koinzidenzindex) als
erster Entwurf; damit ist Besuchstag 1 vollständig. Greta arbeitet seit
2026-12-16 damit, Rückmeldungen stehen noch aus.

## Bauen

```bash
make            # Hauptbuch nach pdf/alice-und-bob-im-chiffrenland.pdf
make container  # reproduzierbarer Container-Build
```

Details in [BUILD.md](BUILD.md).

## Wo steht was

| Pfad | Inhalt |
|---|---|
| [NOTES.md](NOTES.md) | Arbeitsstand, offene Punkte, Wiedereinstieg |
| [doku/inhaltsplan.md](doku/inhaltsplan.md) | Roter Faden über alle Besuchstage |
| [doku/zielpublikum.md](doku/zielpublikum.md) | Was Greta mitbringt, wohin es gehen soll |
| [doku/schreibstil.md](doku/schreibstil.md) | Tonalität und Konventionen |
| [doku/feedback-greta.md](doku/feedback-greta.md) | Rückmeldungen je Besuchstag |
| [doku/bildquellen.md](doku/bildquellen.md) | Übernommene Fotos und weitere Kandidaten mit Lizenz und Urheber |
| [doku/LAYOUT_BRIEFING.md](doku/LAYOUT_BRIEFING.md) | Layout-Entscheidungen (aus dem Schwesterbuch) |
| `latex/` | Quellen: Präambel, Aufgaben-Umgebungen, Etappen, Lösungen, Code |
| `knowledge/` | Fremdliteratur (Standards, Datenblätter) |

## Lizenz

Wie das Schwesterbuch: Buchtext CC BY-SA 4.0 ([LICENSE](LICENSE)),
Python-Snippets MIT ([latex/code/LICENSE](latex/code/LICENSE)), Schriften OFL-1.1.
