> Historischer Review vom 12. Dezember 2026 zur Minimalmigration. Lokale Pfade wurden entfernt. Die [späteren Befunde](P1-BEFUNDE.md) werden separat fortgeführt.

# Unabhängiger Review der minimalen INTERLIS-2.4-Migration

Stand 12. Dezember 2026. Arbeitsbranch `ili24`, Vergleich `git diff ili23 -- docs examples scripts README.md .github`. Geprüft wurden die aktuellen Dateien einschliesslich des noch uncommitteten Arbeitsstands. Dieser Bericht ersetzt die früheren Reviewaussagen zu inzwischen zurückgenommenen Änderungen.

## Ergebnis

**PASS für die eingegrenzte Variante A.** In den geprüften Änderungen verbleiben keine festgestellten unbegründeten Korrekturen ursprünglicher Modellierungsbeispiele. Die Modell- und Transferdateien bleiben technisch ungeklärt. **Die ursprünglichen vollständigen P1-Abnahmekriterien sind nicht erfüllt.** NatTour, IlisTour und der Gesamtverbund kompilieren nicht erfolgreich; ein modellbasiert bestätigter gültiger Transfer und dessen Bahnart-Negativtest fehlen.

## Umfang und Bewahrung

Die Dokumentation enthält weiterhin 62 AsciiDoc-Dateien, 80 Source-Blöcke und 67 Bildeinbindungen. Elf AsciiDoc-Dateien unterscheiden sich von `ili23`. Kapitel 6, seine Datenmodellierungsbeispiele und die Bilder entsprechen wieder der Ausgangsfassung. Keine Veränderung der originalen Koordinatenhierarchie, Windwertebereiche, Zeitstrukturen, Existenzbedingungen und Billettdarstellungen wurde zur Herstellung eines erfolgreichen Compilerlaufs vorgenommen. Die Modellversion `2008-01` bleibt bestehen. `CONTRACTED` bleibt in den Modellen zulässig erhalten.

Die zusätzlichen eigenständigen Modellquellen entsprechen den abgedruckten Modellen nach Entfernung der AsciiDoc-Callouts. Das Skript überprüft diesen Zusammenhang. Beim IlisTour-Abdruck wird dabei der Leerraum an einer Callout-Zeile normalisiert.

## Fachliche Prüfung

- Die Umstellung auf `INTERLIS 2.4;` und die Aussage, dass `CONTRACTED` keine Wirkung mehr hat, stimmen mit dem Referenzhandbuch §3.5.1 überein.
- Die Datumsgrenzen `1900-01-01` sind eine notwendige Migration. Das 2.4-Referenzhandbuch §3.8.7 und Anhang A definieren XMLDate mit `Month/2` und `Day/2`. Die Gegenprobe mit dem aktuellen Compiler ergibt für `1900-1-1` unter 2.3 Exit 0, unter 2.4 einen FORMAT-Fehler und für `1900-01-01` unter 2.4 Exit 0. Ein anfänglicher Verdacht, diese Änderung repariere nur einen Originalfehler, wurde damit ausdrücklich widerlegt.
- Die geänderten Erklärungen zum polymorphen Lesen benennen die notwendige Kenntnis der Modellvererbung nach dem Wegfall der XTF-Alias-Tabelle. Die Kapitel 2.3, 5.6 und 10 bleiben untereinander konsistent.
- Die neuen XML-Ausschnitte folgen dem XTF-2.4-Grundaufbau aus §4.3 mit Modell-, INTERLIS- und Geometrie-Namespaces, Header, konkreten Themenbehältern, kürzeren Objekttags, `ili:tid` und `ili:ref`. Zustandsmeldungen stehen im eigenen Themenbehälter und referenzieren die Bahn. Betriebszeit und Betriebsentscheid sind ausdrücklich ausgelassen.
- Kapitel 8.5 erklärt bei `TRANSLATION OF` die Tagnamen der Ursprungssprache korrekt. Die zusätzlichen Erläuterungen zu FULL/INITIAL/UPDATE und OIDs passen zu §4.2 und §4.3.
- Der technische Datensatz ergänzt Betreiberin und 2D-Trasseeverlauf. Überlieferte Werte im Abdruck sind erhalten. Die optionalen nicht überlieferten WGS84-Koordinaten der Bergstation werden nicht erfunden. Die fehlende erfolgreiche Gesamtvalidierung ist im README ausgewiesen.

## Selbst ausgeführte Verifikation

Verwendet wurde `interlis-compiler 0.2.0-SNAPSHOT`, Git `ed7a729c7ca9a48e32464cde4845bfcd2b0736de`, API 0.22, Java 25.0.5. SHA-256 des lokalen offiziellen Bindist-Archivs stimmt mit dem Workflow überein: `a5a5cbe30a3e8a71112f45a02b101a775e2e3303627ef8cde68714c82219e1d1`.

1. Den originalen 2.3-Gesamtverbund mit den zugehörigen 2.3-Standardmodellen und den 2.4-Gesamtverbund mit den 2.4-Standardmodellen eigenständig kompiliert. Beide enden mit Exit 1. Nach der notwendigen Datumsumstellung sind die relevanten Fehlergruppen gleich. Dazu gehören die Kardinalität von Dauer, die fehlende explizite Typverfeinerung der Stationsdomänen, die Koordinatenvergleiche, die Topic-/Klassenvererbung, die erweiterte externe Rolle und das Ergebnis von Multiply.
2. `scripts/verify-examples.sh` eigenständig mit `INTERLIS_COMPILER STANDARD_MODELS24` ausgeführt. Exit 1. Die Werkzeugdiagnosen bleiben sichtbar. Die Modellprüfung wird über die einzelnen Modelle und den Verbund fortgesetzt. Die fehlende Validatorausführung wird ausdrücklich als ausstehend gemeldet.
3. Dasselbe Skript mit `ILI2C_JAR ILIVALIDATOR_JAR STANDARD_MODELS24` ausgeführt. Exit 1. ili2c 5.6.9 und ilivalidator 1.15.0 scheitern bereits bei der ursprünglichen Kardinalitätserweiterung. Das Skript bezeichnet den Bahnart-Negativtest deshalb ausdrücklich als nicht bestätigt.
4. Die Positivprüfung der planaren Trassee-Endpunkte und die Gegenprobe mit geändertem X-Wert liefen in beiden Skriptaufrufen wie erwartet. Die Ausgabe bezeichnet dies als X/Y-Lagevergleich und weist auf die ungeprüfte Höhe hin.
5. Die neuen Ausschnittvergleiche für Kapitel 4.3 und 8.2 liefen erfolgreich. Sie prüfen Namespace aufgelöste Elementnamen, XML-Attribute, Werte und Reihenfolge. Kommentare markieren die Kürzungen. Der leere WGS84-Platzhalter der Bergstation ist ausdrücklich ausgenommen.
6. Die Datums-Gegenprobe wurde in einem eigenen temporären Minimalmodell durchgeführt. Es wurden keine Repositorydateien verändert.

## Skripte, CI und verbleibende Grenzen

Der primäre CI-Schritt verwendet den festgelegten Compiler-Snapshot und besitzt kein `continue-on-error`. Ein fehlerhafter Modellverbund führt zu einem fehlgeschlagenen Workflow. Der nachfolgende, ausdrücklich als Vergleich gekennzeichnete offizielle Lauf bleibt mit `if: always()` und `continue-on-error` separat sichtbar.

Die Quelle der Modellfehler wird nicht stillschweigend entfernt oder durch Ersatzmodelle umgangen. Der vorhandene 2D-Trassee-/3D-Stationsvergleich bleibt als Originalproblem bestehen. Die planare Zusatzprüfung ist keine Gesamtvalidierung. Die vollständige XTF-Datei darf weiterhin nicht als erfolgreich modellbasiert validiert bezeichnet werden.

Leerraumwarnungen von `git diff --check` betreffen die neu extrahierten Modellquellen, welche den ursprünglichen Leerraum des Abdrucks übernehmen. Daraus wurde keine Anforderung zur Umformatierung der bewahrten Originalbeispiele abgeleitet.

Der Review bestätigt den eingegrenzten Migrationsumfang. Er erteilt keine technische Gesamtfreigabe gemäss dem ursprünglichen P1-Auftrag.
