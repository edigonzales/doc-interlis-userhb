# P1 · Compilervergleich

Am 13. Dezember 2026 mit Java 25, interlis-java 0.2.0-SNAPSHOT (ed7a729, Build 49) und ili2c 5.6.9 (bf16026) ausgeführt. Referenz ist der Handbuchstand 0ce5fcb. Der [Workflow](../../.github/workflows/verify-examples.yml) nennt Bezugsquellen und Prüfsummen. Units für 2.3 liegt im Verzeichnis standard der ili2c-Distribution. Für 2.4 dient [Units.ili](https://models.interlis.ch/refhb24/Units.ili).

Am 28. Dezember 2026 für P1.1 (`756d192`) mit interlis-compiler `9b96c4ee` und ili2c 5.6.9 wiederholt. Die 52 Vorlagen sind bytegleich mit den generierten Vorlagen aus `c4b64f1`. Alle 208 Aufrufe lieferten das bisherige Annahme- bzw. Ablehnungsmuster. Die Tabellenüberschrift interlis-java bezeichnet den früheren Projektnamen.

## Lokal wiederholen

Mit Python 3.9 oder neuer im Projektverzeichnis ausführen. Die vier Pfade an die Installation anpassen.

```sh
INTERLIS_COMPILER=/pfad/compiler/cli/bin/interlis-compiler \
ILI2C_JAR=/pfad/ili2c/ili2c.jar \
STANDARD_MODELS23=/pfad/ili2c/standard \
STANDARD_MODELS24=/pfad/refhb24 \
python3 spec/tests/run.py
```

[run.py](run.py) erzeugt je 52 vollständige Modelle für 2.3 und 2.4 in einem temporären Verzeichnis. Es verwendet [Koordinaten](02-04.ili), [Tarifbereiche](05.ili), [Funktionen](06.ili), [Rennzeiten](08.ili), die [frühere kombinierte Probe](KoordinatenUndConstraints.ili) und kleine eingebettete Modelle. Für 9 und 10 werden Ausschnitte aus den Kapiteln 6.14 und 6.17 mit Hilfsdefinitionen ergänzt. Seit R5.4 steht die frühere Klasse Bergbahn aus 6.14.5 für 09c und 09d direkt in `run.py`. Seit P1.1 sind bei 09b und 10 die korrigierten Blöcke die Positivproben. Der Generator stellt die ursprünglichen Fehler gezielt wieder her. Für den historischen Vergleich von Prüfskript und Kapiteln dient `c4b64f1`.

Die Ausgabe enthält Sprachversion, Fall, Werkzeug und Exitcode, bei Ablehnung die Diagnose. Ein erfolgreicher Skriptlauf bedeutet, dass der Vergleich durchgelaufen ist. Einzelne Ablehnungen sind beabsichtigt. Keine CI-Freigabe, keine Auswertung von Transferdaten. Die Proben für 11, 12a, 13 und 14 sind redaktionelle oder Transferfragen und werden in den [Befunden](../P1-BEFUNDE.md) behandelt.

## Beobachtungen

Gleiche Ergebnisse für 2.3 und 2.4, ausser wo vermerkt. „Offen“ bezeichnet eine Auslegungsfrage. Die erste Spalte verwendet die Fallnamen aus der Ausgabe. „OK“ bedeutet Exitcode 0. Alle anderen Werkzeugzellen beschreiben Ablehnungen.

| Fall | Erwartung oder Prüffrage | interlis-java | ili2c |
|---|---|---|---|
| 01 / 01-pflicht | Pflichtverlust ablehnen / Pflicht erhalten | Kardinalität / OK | Kardinalität / OK |
| 02 / 02-2d | Unabhängige Domains, offen | Domainwechsel | fehlendes EXTENDS |
| 02-extends / 02-09-kombiniert | Achse ergänzen zulässig | OK | Dimension |
| 02-2d-extends | identische Achsen mit Vererbung | OK | OK |
| 03 / 03-extends | 3D als 2D-Argument, offen | Argumenttyp | OK / Dimension der Domain |
| 03-2d / 03-2d-extends | strukturgleiche Argumente | OK | OK |
| 03-text | TEXT als Koordinate ablehnen | Argumenttyp | OK |
| 04 / 04-extends | 2D == 3D, offen | Gleichheit | OK / Dimension der Domain |
| 04-2d / 04-2d-extends / 04-3d | gleiche Dimension | OK | OK |
| 04-achsen | X und Y einzeln vergleichen | OK | TypeAlias/CoordType und Achsenindex |
| 05a-bahn / 05a-billette | Einzelvererbung prüfen / Topic mitvererben | Topic / OK | OK / OK |
| 05b-bahn / 05b-bahn-extern | EXTERNAL im geerbten Topic, offen | Topic und EXTERNAL / nur Topic | OK / OK |
| 05b-billette / 05b-billette-extern | externe Rolle ohne / mit Wiederholung | EXTERNAL / OK | EXTERNAL / OK |
| 06 / 06-einheit | NUMERIC ohne / mit Einheit, offen | Ergebnistyp | OK |
| 06-konkret | exakter Zielbereich | OK | OK |
| 06-len | Textlänge im Zielbereich, Auslegung offen | Ergebnistyp | OK |
| 06-length / 06-surface | 2.3 unbekannt, 2.4 für Ableitungen vorgesehen | 2.3 unbekannt, 2.4 Ergebnistyp | Funktion unbekannt |
| 06-km / 06-sekunden | Meter in km zulassen / in Sekunden ablehnen | OK / Einheit | OK / OK |
| 07 | vordefiniertes Zeitmodell | OK | OK |
| 08-kontrolle / 08a-ganz | vollständiges Format / ganze Minuten | OK | OK |
| 08a / 08b | Genauigkeitsfehler / Tippfehler ablehnen | Präzision / Syntax | Präzision / Syntax |
| 08c | gebrochene Vorgängereinheit ablehnen | Ganzzahligkeit | OK |
| 08d | implizit zirkulär, offen | CIRCULAR fehlt | OK |
| 08e | Hundertstel in Grenzen prüfen | FORMAT | OK |
| 09b / 09b-ende | abweichender / korrekter Abschluss | Name / OK | Name / OK |
| 09c | Linie gegen Stations- und Mastpunkte | OK | OK |
| 09d / 09d-pfad | fehlenden Inspektionskontext erkennen | Syntax bzw. Trassee unbekannt | Trassee unbekannt |
| 09d-sicht | gewöhnliche INSPECTION | OK | OK |
| 10 / 10-struktur | Klasse ablehnen / Struktur zulassen | Name nicht auflösbar / OK | STRUCTURE verlangt / OK |
| 12-kontrolle | vollständiges Modell | OK | OK |
| 12b-uri / 12b-ende / 12c | URI, Abschluss und Parametertrenner prüfen | Syntax | Syntax |
