# Dartcounter

Ein einfacher Dartcounter für Linux (Python 3 + Tkinter, keine externen
Abhängigkeiten).

## Installation

Tkinter wird auf deinem System noch benötigt:

```bash
sudo apt install python3-tk
```

## Start

```bash
python3 dartcounter.py              # Kiosk-Modus (Vollbild, keine Taskleiste)
python3 dartcounter.py --windowed   # normales Fenster, z. B. zum Testen
```

Im **Kiosk-Modus** füllt das Programm den ganzen Bildschirm. Zum Verlassen
(*Spiel → Kiosk-Modus ein/aus*) und zum Beenden ist das Turnierleiter-Passwort nötig.
Systemweite Tastenkürzel des Desktops (z. B. Super-Taste, Strg+Alt+T) kann das
Programm nicht sperren - dafür müsste der Desktop selbst als Kiosk konfiguriert werden.

## Funktionen

- **1–4 Spieler** mit Namenseingabe beim Spielstart
- **Startpunktzahl** 301 / 501 / 701 (Standard: 501)
- **Double-Out** (Standard an, kann auf Straight-Out umgestellt werden)
- **Legs** als "First to X" einstellbar (Standard: 1)
- **F-Tasten** (Standard in dieser Reihenfolge):
  `F1`=0, `F2`=26, `F3`=41, `F4`=45, `F5`=60, `F6`=81, `F7`=85, `F8`=100 (F1–F8 sind unter
  *Einstellungen* änderbar und werden in `~/.config/dartcounter/config.json` gespeichert),
  `F9` oder `R` = **Rest**, `F10` / `F11` / `F12` (oder `Strg+1` / `Strg+2` / `Strg+3`) =
  **Finish mit 1 / 2 / 3 Darts**.
- **Rest-Eingabe:** `F9` oder `R` drücken, dann die *verbleibende* Punktzahl tippen - **ohne
  Enter**. Sobald die Zahl eindeutig ist, wird sie übernommen (bei Stand 100 ist `13` sofort
  fertig); kann sie noch länger werden (`4` könnte `40` oder `45` sein), wartet das Programm
  kurz (ca. 1 Sekunde) auf die nächste Ziffer. `Enter` übernimmt weiterhin sofort. Das
  Programm rechnet die geworfenen Punkte selbst aus.
- **Finish:** Die Finish-Tasten tragen automatisch den Rest des Spielers als Finish ein und
  merken sich die Anzahl der Darts (nur wählbar, wenn das Finish mit so vielen Darts möglich ist).
  Gibt man das Finish direkt als Zahl ein (oder per Rest 0), kommt die Frage *„Mit wie vielen
  Darts?“* (Tasten `1` / `2` / `3`).
- **Nur Zahlen:** In allen Zahlenfeldern werden nur Ziffern angenommen. Unmögliche Eingaben
  (über 180 oder Aufnahmen wie 179 / 163, die sich nicht werfen lassen) werden abgelehnt.
- **Finish-Wege für alle Spieler** stehen dauerhaft als große farbige Felder im Spielerfeld
  (rot = Triple, grün = Double/Bull, grau = Single), auch wenn man nicht am Zug ist.
- **Statistik nach dem Spiel:** Legs, 3-Dart-Average, Average der ersten 9 Darts, Darts gesamt,
  höchste Aufnahme, 180er / 140+ / 100+, höchstes Finish, bestes Leg, Busts - danach die Frage
  nach *Revanche* (gleiche Spieler und Einstellungen), *Neues Spiel* oder *Schließen*.
- **Neues Spiel merkt sich** Anzahl der Spieler, Namen, Handicaps und Einstellungen des
  vorherigen Spiels.
- **Startbildschirm per Tastatur:** große Schrift; `1`-`4` wählt die Spielerzahl, `↑` `↓` wechselt
  das Feld, `←` `→` ändert Startpunkte und Legs, die Leertaste setzt Haken, `Enter` startet das
  Spiel sofort (auch aus einem Namensfeld heraus). Im Dialog *Wer beginnt?* wirft `Enter` die
  Münze, ein zweites `Enter` startet.
- **Layout:** Die Oberfläche nutzt den ganzen Bildschirm; Schriften und Felder wachsen mit der
  Fenstergröße.
- **Modernes Aussehen:** dunkle Menüleiste mit Uhr und dunklen Aufklappmenüs, alle Dialoge mit
  dunklem Kopfband (Logo, Titel, rote Linie). Die Titelleiste über den Dialogen zeichnet das
  Betriebssystem; unter *Einstellungen → Dialoge ohne Fensterrahmen* lässt sie sich zum
  Ausprobieren ausblenden (Schließen dann mit `Esc` oder dem ✕ im Kopfband).
  Dunkle System-Titelleisten (labwc, Raspberry Pi OS): einmal `./setup/titelleiste-dunkel.sh`
  ausführen (rückgängig mit `./setup/titelleiste-dunkel.sh --zurueck`).
- **Stationsanzeige:** Oben rechts steht groß `STATION 3`. Die Nummer wird automatisch aus dem
  PC-Namen erkannt (`station1` ... `station6`, auch `Station-3` o. ä.). Unter *Einstellungen →
  Station* lässt sie sich fest einstellen oder ausblenden (dauerhaft gespeichert). Beim Verbinden
  mit einem Turnier wird diese Nummer automatisch als Station vorgeschlagen.
- **Wer beginnt?** Vor jedem Spiel (auch bei Turnier-Matches) erscheint ein Dialog: eine
  virtuelle **Münze** kann geworfen werden (mit Animation, beliebig oft wiederholbar), oder
  die Spieler **bullen aus** und der Gewinner wird von Hand ausgewählt. Wer beginnt, lässt
  sich in jedem Fall frei festlegen; in den folgenden Legs wechselt der Anwurf. Bei Bedarf
  vor dem ersten Wurf auch später über *Spiel → Wer beginnt?* erreichbar.
- **Handicap** (Vorgabe in Punkten) pro Spieler - im freien Spiel (z. B. 1:1: Haken *„Mit
  Handicap spielen“*, die Vorschau zeigt sofort, mit wie vielen Punkten jeder startet) und im
  Turnier (Button *„Handicaps festlegen“* in der Turnier-Erstellung). Die Vorgabe wird relativ zum Spieler mit der kleinsten Vorgabe vom Startwert
  abgezogen: Bei 501 und Vorgaben 0 / 100 startet der eine mit 501, der andere mit 401.
  Bei mehr als zwei Spielern gilt dasselbe für jeden einzelnen.
- **Letzte Würfe** werden bei jedem Spieler angezeigt (neueste zuerst, Busts
  als `BUST (45)` markiert)
- **Vereinslogo** (TSV Feichten) im Kopf des Programms und als Fensterbild;
  die Bilddateien liegen in `assets/` und lassen sich dort austauschen
- **Manuelle Eingabe** eines beliebigen Turn-Scores (0–180) im Textfeld,
  Bestätigung mit Enter
- **Checkout-Vorschläge**: sobald ein Spieler am Zug ist und sein Rest mit
  double-out schaffbar ist, wird automatisch eine mögliche Wurf-Route
  angezeigt (z. B. `T20 → T20 → Bull` bei 170). Die Route wird live berechnet
  (kein starres Nachschlagewerk) und bevorzugt dabei die wenigsten Darts
  sowie die gängigen Zielfelder T20 / 20 / D20 / Bull — bei sehr krummen
  Zwischenwerten kann die vorgeschlagene Route daher gelegentlich von der
  einen "klassischen" Lehrbuch-Route abweichen, ist aber immer ein
  gültiger Double-Out-Checkout.
- **Bust-Erkennung**: Punktzahl unter 0, oder bei Double-Out genau 1 Rest,
  zählt als Bust — der Score bleibt unverändert, der nächste Spieler ist dran
- **Undo** (Button oder Strg+Z) macht die letzte Eingabe rückgängig
- **3-Darts-Average** je Spieler wird live mitgeführt

## Minispiele

Aufruf: *Spiel → Minispiele...* oder `Strg+G`. Man wählt Spiel, Spieler (1-4, die Namen des
letzten Spiels bleiben stehen) und Optionen; `Esc` öffnet im Spiel das Menü (Weiterspielen,
Rückgängig, Neustart, anderes Spiel, Regeln, Beenden), `Strg+Z` nimmt die letzte Eingabe zurück.
Am Ende gibt es den Endstand mit *Nochmal* / *Anderes Minispiel* / *Zurück*.

| Spiel | Worum geht es | Eingabe |
|---|---|---|
| **Random Checkout** | Zufälliges Finish in 3 Darts auschecken, alle Spieler bekommen dieselbe Zahl; Schwierigkeit und Rundenzahl wählbar | `1` / `2` / `3` = geschafft mit so vielen Darts, `0` oder `N` = nicht geschafft |
| **121** | Startziel 121, 9 Darts (3 Aufnahmen) zum Auschecken; geschafft = Ziel +1, nicht geschafft = ein Leben weniger (1/3/5 Leben) | `J` oder `1` = geschafft, `N` oder `0` = nicht |
| **Cricket** | 20, 19, 18, 17, 16, 15 und Bull schließen (3 Markierungen), auf offene Felder Punkte sammeln; gewonnen hat, wer alles geschlossen hat und nicht hinter den Punkten liegt | Dart so tippen, wie man ihn sagt - **ohne Enter**: `20` = Single 20, `T20` = Triple 20, `D16` = Double 16, `25` oder `B` = Bull, `50` oder `DB` = Doppel-Bull; `0`/`M` = Fehlwurf, `N` = Aufnahme beenden (3 Darts beenden sie automatisch) |
| **Around the Clock** | 1 bis 20 und Bull der Reihe nach treffen; klassisch oder mit Sprung (Double +2, Triple +3) | `1`/`H` = Treffer, `2` = Double, `3` = Triple, `0`/`M` = Fehlwurf |
| **Shanghai** | Runde n = Zielfeld n (Single/Double/Triple zählen 1x/2x/3x); Single+Double+Triple in einer Aufnahme gewinnt sofort | `1` Single, `2` Double, `3` Triple, `0`/`M` Fehlwurf |
| **Bob's 27** | Doubles-Training D1-D20 und Bull, Start mit 27 Punkten, ohne Treffer gibt es Abzug | Treffer aus drei Darts: `0`-`3` |
| **Highscore** | Feste Rundenzahl, Punkte der Aufnahmen werden addiert | Zahl + `Enter` (nur Ziffern) oder `F1`-`F8` |

Alle Minispiele lassen sich auch mit den Bildschirmtasten bedienen; die Tastenhilfe steht unten
im Spiel. Bei Cricket zeigt die Anzeige die Darts der laufenden Aufnahme (z. B. `T20  25  -`), die
letzte Aufnahme des Vorspielers und geschlossene Felder (grau = von allen geschlossen). Während eines Turnier-Matches sind sie gesperrt.

## Bedienung

| Taste | Wirkung |
|---|---|
| `F1`–`F8` | Schnell-Score der Taste (Standard 0, 26, 41, 45, 60, 81, 85, 100) |
| `F9` oder `R` | Rest-Modus: nächste Zahl ist die *Restpunktzahl* |
| `F10` / `F11` / `F12` oder `Strg+1` / `2` / `3` | Finish mit 1 / 2 / 3 Darts |
| Zahl + `Enter` | Eigene Aufnahme (nur Ziffern); bei einem Finish folgt die Dart-Abfrage |
| `Strg+Z` | Letzte Eingabe rückgängig |

## Bedienung ohne Maus (nur Tastatur / Touchpad-frei)

Alles lässt sich mit der Tastatur bedienen. Der Fokus wird durch einen **gelben Rahmen**
bzw. roten Eingabefeld-Rand angezeigt.

| Taste | Wirkung |
|---|---|
| `Esc` (Hauptfenster) | **Hauptmenü** öffnen: mit ↑ ↓ wählen, `Enter` führt aus, `1`-`9` wählt direkt |
| `Strg+N` / `Strg+W` / `Strg+R` | Neues Spiel / Wer beginnt? / Leg neu starten |
| `Strg+Z` | Letzte Eingabe rückgängig |
| `Strg+Q` / `Strg+Umschalt+K` | Beenden / Kiosk-Modus ein-aus (Passwort) |
| `Strg+Umschalt+N` / `O` / `L` | Turnier neu / fortsetzen / Turnierleiter-Fenster |
| `Strg+Umschalt+S` / `P` | Als Station verbinden / Station-Fenster |
| `Alt+S`, `Alt+M`, `Alt+T`, `Alt+E`, `Alt+H` | Menü der Leiste oben öffnen (Spiel, Minispiele, Turnier, Einstellungen, Hilfe; dann Pfeiltasten, `Enter`) |
| `Tab` / `Umschalt+Tab` | Nächstes / vorheriges Feld oder Button |
| `Enter` / `Esc` | In jedem Fenster: bestätigen / abbrechen (auf einem Button: diesen auslösen) |
| `↑ ↓ ← →` | Auswahlpunkte wechseln, Listeneinträge wählen, Zahlenfelder ändern |
| Münzwurf-Dialog | `M` oder Leertaste: Münze werfen, `1`-`4`: Spieler wählen, `Enter`: los |
| Station-Fenster | `↑ ↓` Match wählen, `Enter` spielen, `F5` aktualisieren, `Esc` schließen |
| Turnierleiter-Fenster | `← ↑ ↓ →` Match im Baum/in der Gruppe wählen (in Gruppen: ←/→ wechselt die Gruppe), `Enter` Ergebnis, `F` freigeben, `R` zurücksetzen, `Strg+1` / `Strg+2` Gruppen-/KO-Ansicht, `Strg+W` schließen |
| Neues Turnier (Spielerliste) | `Tab` springt aus dem Textfeld weiter, `Strg+Enter` startet das Turnier |

Hinweis: `F10`-`F12` sind als Score-Tasten belegt, deshalb gibt es kein `F10`-Menü; die
Menüleiste oben erreichst du über `Alt+Buchstabe` oder bequemer über `Esc`.

## Turniermodus (mehrere Rechner im Netzwerk)

Ein Rechner ist **Turnierleiter** (hält Turnierbaum bzw. Gruppentabellen und startet einen
kleinen Server), beliebig viele weitere Rechner (Standard: 6) sind **Stationen**. Alle
laufen mit demselben Programm, alle Rechner müssen im selben Netzwerk sein. Es werden nur
Python-Standardbibliotheken benötigt.

### Turnierleiter (passwortgeschützt)

Der Turnierleiter-Bereich (*Turnier → Neues Turnier / Gespeichertes Turnier fortsetzen*)
ist durch ein Passwort gesperrt. Das Passwort ändert man unter
*Einstellungen → Turnierleiter-Passwort ändern...* (gespeichert wird nur ein Hash).
Es ist eine Sperre gegen versehentliche Bedienung, kein Hochsicherheitssystem.

1. *Turnier → Neues Turnier erstellen*
2. Turniername, Spieler (einer pro Zeile, 2-64) und der **Turniermodus**. Handicaps
   trägst du optional direkt in der Spielerliste ein: `Name;Vorgabe`, z. B. `Anna;100`.
   Im Match gilt dann der Unterschied der beiden Vorgaben (siehe oben), die Startwerte
   zeigen Station und Turnierleiter an.
   - **Nur KO-Runde**: Turnierbaum, bei ungerader Spielerzahl mit Freilosen.
   - **Gruppenphase + KO-Runde**: Anzahl Gruppen, wie viele pro Gruppe weiterkommen und
     Legs der Gruppenspiele einstellbar. Die Spieler werden per Schlangenverteilung auf
     die Gruppen verteilt, in jeder Gruppe spielt jeder gegen jeden.
3. Startpunktzahl, Double-Out, Legs (Gruppe / KO-Runde / Finale), Anzahl Stationen, Port.
4. Das Fenster zeigt oben die Adresse (`IP:Port`), mit der sich die Stationen verbinden,
   außerdem Gruppentabellen und Spiele, den Turnierbaum und den Status der Stationen.
5. Matches anklicken (Doppelklick): Ergebnis manuell eintragen/korrigieren, ein
   hängendes Match freigeben oder ein Ergebnis zurücksetzen.
6. Der Stand wird nach jeder Änderung in `~/.config/dartcounter/tournament.json`
   gespeichert und lässt sich nach einem Neustart fortsetzen.

**Gruppenphase im Detail:** Sieg = 2 Punkte. Platzierung nach Punkten, dann Leg-Differenz,
dann gewonnenen Legs, dann direktem Vergleich (bei genau zwei Gleichplatzierten), zuletzt
alphabetisch. Sind alle Gruppenspiele beendet, wird die KO-Runde automatisch ausgelost:
Gruppensieger gegen Zweite anderer Gruppen, die Besten bekommen bei Bedarf Freilose.
Gruppenergebnisse lassen sich nachträglich korrigieren, solange in der KO-Runde noch kein
Spiel begonnen hat (die Auslosung wird dann neu berechnet). Ein Spieler kann nie an zwei
Stationen gleichzeitig spielen.

### Stationen

1. *Turnier → Als Station verbinden...*: Der Turnierleiter wird **automatisch im Netzwerk
   gesucht** (IP und Port werden eingetragen, das Programm merkt sich außerdem die letzte
   Verbindung). Es genügt, die Nummer dieser Station zu prüfen und *Verbinden* (Enter) zu
   drücken. Wird nichts gefunden, kann die IP wie bisher von Hand eingegeben werden.
2. Im Station-Fenster erscheinen alle spielbereiten Matches (Gruppen- und KO-Spiele).
   Eins auswählen und *Ausgewähltes Match hier spielen* (oder Doppelklick) - es ist dann
   für alle anderen Stationen gesperrt.
3. Das Match wird mit Namen, Startpunktzahl, Double-Out und Legs aus dem Turnier im
   normalen Zähler gespielt. Ist es zu Ende, mit *Ergebnis senden* übermitteln (vorher ist
   noch Undo möglich) - Tabelle bzw. Turnierbaum werden automatisch aktualisiert.
   *Match abbrechen* gibt das Match wieder frei.

Hinweis: Die Verbindung ist unverschlüsselt und ohne Passwort - gedacht für das lokale
Netzwerk in der Halle. Eine eventuelle Firewall muss am Turnierleiter-Rechner den Port
8765 (TCP, Turnierdaten) und 8766 (UDP, automatische Suche) durchlassen. Die Suche nutzt
UDP-Broadcast und scannt zusätzlich das lokale Netz (/24) nach Port 8765; in WLANs mit
Geräte-Isolation findet sie nichts - dann bitte die IP von Hand eintragen.
