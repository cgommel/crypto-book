---
stand: 0551fb2
datum: 2026-12-14
---

# Inhaltsplan (Skizze)

> Stand der Abstimmung vom 2026-12-14. Eine Skizze, kein Versprechen: Es werden
> zuerst zwei bis drei Besuchstage geschrieben, an Greta getestet und die
> Erfahrungen fließen in den Rest ein.

## Leitidee

Greta **baut** jede Chiffre erst (Bleistift, dann Python) und **bricht** sie
danach selbst (Aufgabentyp „Angriff"). Am Ende steht kein Algorithmus, sondern
ein Systementwurf: das Schließsystem ihrer Schule.

## Rahmen: Alice und Bob im Chiffrenland

Titel festgelegt am 2026-12-14. Alice und Bob nehmen Greta mit in den
Kaninchenbau der Kryptographie. Christoph: **immer wieder die Anspielung auf
das Original** („Alice im Wunderland", gemeinfrei).

Anknüpfungspunkte:

- Lewis Carroll war Mathematiker und hat selbst Chiffren entworfen; seine
  „Alphabet Cipher" (1868) ist eine Vigenère-Variante → Besuchstag 1.
- Der kleine goldene Schlüssel und die verschlossene Tür aus dem ersten Kapitel
  → Bogen bis zum Schließsystem.
- Eve (lauscht) und Mallory (fälscht) aus den Lehrbüchern als Gegenspieler in
  Wunderland-Rollen.
- „Kaninchenbau" als Bild für das Immer-tiefer-Graben.

### Figuren aus dem Original (Ideensammlung vom 2026-12-14, nicht entschieden)

Nur Carroll und die Tenniel-Zeichnungen sind gemeinfrei; nichts verwenden, was
erst der Disney-Film erfunden hat (z. B. der sprechende Türknauf).

| Figur | Rolle im Chiffrenland | Passt zu |
|---|---|---|
| Weißes Kaninchen | Bote mit der Uhr, „zu spät!": Zeitstempel, Ablaufdatum, Wiedereinspielen | Tag 1 (Einstieg), Teil III |
| Grinsekatze | Eve, die Lauscherin: unsichtbar, sieht alles. Das Grinsen bleibt, wenn die Katze weg ist | ECB-Bild an Tag 4 |
| Hutmacher und Märzhase | Teegesellschaft, alle rücken einen Platz weiter: Verschiebechiffre, Schieberegister | Tag 1, Tag 2 |
| Spielkarten | Kartenstapel mischen: RC4 von Hand. Gärtner, die Rosen umfärben: Nachrichten fälschen | Tag 2, Tag 5 |
| Raupe | „Wer bist du?": Ausweisen, Challenge-Response. Pilz mit zwei Seiten: Schlüsselpaar | Teil II |
| Herzkönigin | Mallory, die aktive Angreiferin: „Kopf ab!" | ab Tag 4 |
| Herzbube und der Prozess | Der unsignierte Brief als Beweisstück: Signatur | Tag 7 |
| Goggelmoggel (Humpty Dumpty) | Lässt sich nicht wieder zusammensetzen: Einwegfunktion | Tag 5 |
| Zwiddeldum und Zwiddeldei | Zwei, die gleich aussehen: Kollision | Tag 5 |
| Rote Königin | Rennen, um auf der Stelle zu bleiben: Wettlauf der Schlüssellängen | Ausblick |
| Haselmaus | Schläft fast immer: Batteriezähler, Offline-Schloss | Tag 3, Teil III |

Vorschlag: Kernbesetzung Kaninchen, Grinsekatze, Herzkönigin, Raupe; die
übrigen als einmalige Gastauftritte.

Dosierung (Vorschlag, noch nicht bestätigt): sparsam, etwa eine kurze Szene zu
Beginn jedes Besuchstags; der direkte Ton an Greta bleibt.

## Rhythmus

- Ein **Besuchstag** = drei **Etappen** von je etwa 2 Stunden:
  vormittags Bleistift, mittags Python, nachmittags Angriff.
- Ende jedes Besuchstags: Rätsel zum Mitnehmen (ein Chiffrat).
- Beginn jedes Besuchstags: 15 Minuten Wiedereinstieg.

## Teil I — Symmetrisch

| Tag | Thema | Was Greta am Ende geschafft hat |
|---|---|---|
| 1 | Cäsar, Buchstabenersetzung, Vigenère, Häufigkeitsanalyse, Kerckhoffs | Einen Text statistisch geknackt, einen Vigenère-Text ohne Schlüssel |
| 2 | One-Time-Pad, perfekte Sicherheit, Stromchiffren: Schieberegister, RC4 | Zwei Bilder mit demselben Pad getrennt; Schieberegister aus dem Ausgang rekonstruiert; RC4-Schieflage gemessen |
| 3 | Blockchiffren, Mini-AES von Hand, AES-128 in Python in Etappen | Eigenes AES besteht die Testvektoren; erster Block eines Zählertelegramms entschlüsselt |
| 4 | Betriebsarten ECB, CBC, Zählermodus | Ganzes Telegramm entschlüsselt; Padding-Oracle-Angriff gefahren |
| 5 | Hashfunktionen, Geburtstagsparadoxon, MAC, authentifizierte Verschlüsselung | Kollision auf gekürztem Hash; CRC-„gesicherte" Nachricht gefälscht; XEEny-Telegramm mit Schlüsselableitung und MAC |

### Enigma (Wunsch von Christoph, 2026-12-14; Einordnung ist Vorschlag)

Christoph möchte die Enigma erklärt haben: das Militär als ständiger Treiber
der Kryptographie, wie man dem Mechanismus auf die Spur kam und ihn brach.
Dazu: Enigma in Python nachbauen als Fleißübung, „eine Aufgabe für mehr als
einen Tag".

Vorschlag: **eigener Besuchstag direkt nach Tag 1** (die Enigma ist die
mechanisierte Fortsetzung von Vigenère: bei jedem Buchstaben ein anderes
Alphabet); die folgenden Tage rücken um eins.

| Etappe | Inhalt |
|---|---|
| Vormittag | Militär und Chiffren (Funk macht Mithören mühelos, daher Maschinen). Aufbau: Walzen, Umkehrwalze, Steckerbrett. Papier-Enigma als **Bastelbogen** (Walzenstreifen), ein Wort von Hand. Schlüsselraum ausrechnen |
| Mittag | Enigma in Python als Klassen (Walze, Umkehrwalze, Steckerbrett, Maschine), geprüft gegen bekannte Testnachrichten. Der Bau läuft als Fleißübung über die zwei Wochen weiter |
| Nachmittag | Angriff: Kein Buchstabe wird zu sich selbst → vermutetes Wort im Text verorten. Walzenstellung ohne Steckerbrett per Kennzahl aus Etappe 2 durchsuchen. Geschichte: Rejewski 1932 (doppelt gesendeter Spruchschlüssel, Permutationen), Bletchley Park, Turings Bombe |

Lehre des Tages: riesiger Schlüsselraum, gebrochen durch eine Bauart-Schwäche
(Umkehrwalze) und durch Bedienfehler — Kerckhoffs in der Praxis.

### Festlegungen zu Teil I

- **Tag 1, Text:** deutscher Text von etwa 700 Zeichen, dessen Buchstabenhäufigkeit
  per Skript gegen den deutschen Durchschnitt geprüft ist. Arbeitsblätter:
  Strichliste, Häufigkeitsdiagramm, Chiffrierscheibe zum Ausschneiden.
  Schnellspur bei Langeweile: Vigenère ohne bekannte Schlüssellänge.
- **Stromchiffren vor AES:** One-Time-Pad → Idee Schlüsselstrom → Schieberegister
  (linear, brechbar; löst Berlekamp-Massey aus dem ersten Buch ein) → RC4
  (Mini-Version mit acht Kärtchen von Hand, echtes RC4 in Python, zweites
  Ausgabebyte ist doppelt so oft null) → nach AES schließt der Zählermodus den Kreis.
- **AES von Hand:** Mini-AES komplett (etwa 45 Minuten), ein S-Box-Eintrag,
  eine echte Runde auf Werkstattbogen. Christoph hält einen **kompletten
  AES-128-Block von Hand** für Greta machbar; Bedingung: Zwischenergebnisse
  jeder Runde werden mitgegeben, um Folgefehler abzufangen.
- **AES in Python in Etappen:** GF-Klasse auf das AES-Polynom umstellen → S-Box
  erzeugen → vier Rundenschritte einzeln → Schlüsselexpansion → zusammenstecken →
  Entschlüsselung. Jede Stufe gegen die im Standard abgedruckten Zwischenstände.
- **Zählertelegramme als roter Faden** der AES-Tage (nicht als eigener Block):
  Tag 3 morgens live mit dem RTL-Stick einfangen, abends erster Block; Tag 4
  ganzes Telegramm mit CBC; Tag 5 der XEEny. Dabei erklären, **warum AES dort
  sinnvoll ist** (Batterie, Minirechner, Zähler sendet nur, Privatsphäre) und
  wo die Schwäche liegt (ein Schlüssel fürs ganze Leben, Schlüsselverteilung).
- **Offen:** Für Tag 4 wird ein Zähler gebraucht, der Mode 5 (reines CBC) sendet.

## Teil II — Asymmetrisch

| Tag | Thema | Was Greta am Ende geschafft hat |
|---|---|---|
| 6 | Zahlentheorie: Euklid, Fermat, schnelles Potenzieren, Diffie-Hellman | Schlüsseltausch von Hand; kleines Diffie-Hellman gebrochen |
| 7 | RSA: Verschlüsseln an einen Empfänger, Signatur | RSA von Hand; klassische Fehler ausgenutzt |
| 8 | Elliptische Kurven | Punktaddition auf einer Minikurve; privater Schlüssel aus doppelt benutztem Zufallswert |

### Enigma (Wunsch von Christoph, 2026-12-14; Einordnung ist Vorschlag)

Christoph möchte die Enigma erklärt haben: das Militär als ständiger Treiber
der Kryptographie, wie man dem Mechanismus auf die Spur kam und ihn brach.
Dazu: Enigma in Python nachbauen als Fleißübung, „eine Aufgabe für mehr als
einen Tag".

Vorschlag: **eigener Besuchstag direkt nach Tag 1** (die Enigma ist die
mechanisierte Fortsetzung von Vigenère: bei jedem Buchstaben ein anderes
Alphabet); die folgenden Tage rücken um eins.

| Etappe | Inhalt |
|---|---|
| Vormittag | Militär und Chiffren (Funk macht Mithören mühelos, daher Maschinen). Aufbau: Walzen, Umkehrwalze, Steckerbrett. Papier-Enigma als **Bastelbogen** (Walzenstreifen), ein Wort von Hand. Schlüsselraum ausrechnen |
| Mittag | Enigma in Python als Klassen (Walze, Umkehrwalze, Steckerbrett, Maschine), geprüft gegen bekannte Testnachrichten. Der Bau läuft als Fleißübung über die zwei Wochen weiter |
| Nachmittag | Angriff: Kein Buchstabe wird zu sich selbst → vermutetes Wort im Text verorten. Walzenstellung ohne Steckerbrett per Kennzahl aus Etappe 2 durchsuchen. Geschichte: Rejewski 1932 (doppelt gesendeter Spruchschlüssel, Permutationen), Bletchley Park, Turings Bombe |

Lehre des Tages: riesiger Schlüsselraum, gebrochen durch eine Bauart-Schwäche
(Umkehrwalze) und durch Bedienfehler — Kerckhoffs in der Praxis.

### Festlegungen zu Teil II

- Die **vielseitige Anwendung** bekommt je eine eigene Etappe: Verschlüsselung an
  einen Empfänger, Signatur, Schlüsseltausch, Ausweisen per Challenge-Response
  (Vorgriff auf die Chipkarte).
- Die **Schwächen** erlebt sie als Angriffe: langsam (daher hybrid), ohne
  Auffüllung fälschbar, untergeschobener öffentlicher Schlüssel.
- **Warum zwei Schlüsselpaare** für Verschlüsselung und Signatur: (1) Angriff,
  bei dem eine Entschlüsselung als Unterschrift abgeluchst wird; (2) der
  Entschlüsselungsschlüssel soll gesichert werden, den Signaturschlüssel darf es
  nur einmal geben.

## Teil III — Systeme bauen

| Tag | Thema | Was Greta am Ende geschafft hat |
|---|---|---|
| 9 | Geteilte Geheimnisse (das ist Reed-Solomon), Zertifikate, TLS | Geheimnis auf fünf Zettel verteilt; echten TLS-Handshake mitgelesen |
| 10 | Abschluss: Schließsystem der Schule | Entwurf mit Angriffsliste |

Bausteine für den Abschluss: Schlüsselableitung pro Schloss, Berechtigungen als
signierte Tickets mit Ablaufdatum, Sperrlisten, verlorene Karten, Schlösser
offline und online, Offline-Schlösser ohne Uhr. Ausblick danach: Chipkartenleser
und RSA-fähige Chipkarten.
