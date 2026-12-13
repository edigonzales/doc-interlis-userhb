# P1 · Variante A am 12. Dezember 2026

Der Stand von [ili23](https://codeberg.org/edigonzales/doc-interlis-userhb/src/commit/704a37f911aa7b463bda0413ff18bd0a0aba9d06/docs) ist der Ausgangspunkt. Der erste P1-Stand 0696571 veränderte mehrere Lehrbeispiele. Die Zwischenkorrektur 6a6e1e1 stellte unter anderem nationale 2D-Stationen, lokale 3D-Stationen und die Existenzbedingung über den ganzen Linienzug wieder her. Die damals zusätzlich eingeführte Domain-Vererbung war eine Lösungshypothese. Sie ist im [veröffentlichten Stand 0ce5fcb](https://codeberg.org/edigonzales/doc-interlis-userhb/src/commit/0ce5fcb3bd6f856cfa8ba9e89b07d93042c324c5/docs) zurückgenommen. Der vorherige Zustand bleibt über die Git-Historie erhalten.

Die Commits bc2e259, b8fda57 und 0ce5fcb trennen Wiederherstellung, Handbuchmigration und Prüfmittel. Die Gegenüberstellung lässt sich im Repository reproduzieren.

```sh
git diff 704a37f 0ce5fcb -- docs
git diff -w 704a37f 0ce5fcb -- docs
```

Massgebend sind [INTERLIS 2.3](https://www.interlis.ch/download/interlis2/ili2-refman_2006-04-13_d.pdf#page=44) und [eCH-0031 2.1.0](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=9). Die Einleitung zur Abwärtskompatibilität gilt für gültige Modelle. Bei XMLDate ergibt die konkrete Definition des vordefinierten Typs eine zusätzliche Anforderung.

## Alle Änderungen im Handbuch

Die Dateinamen beginnen mit docs/userhb_ und enden auf .adoc.

| Datei | Bisher und jetzt | Grund und Nachweis |
|---|---|---|
| 0_vorwort, 4_2 | Ausgabe, Kommentar und vier INTERLIS-Köpfe von 2.3 auf 2.4 | Einleitung und §3.5.1, Vergleich der vier extrahierten Modelle. VERSION bleibt 2008-01. |
| 4_2, NatTour.Saison | Anfang und Ende verwenden 1900-01-01 anstelle von 1900-1-1 | 2.3 S. 44 und Anhang A ohne feste Breite, 2.4 §§3.8.6–7 und Anhang A mit Month/2 und Day/2. Nur die ungepolsterte 2.4-Fassung erzeugt zwei zusätzliche FORMAT-Diagnosen. Datum und Grenzen bleiben gleich. |
| 4_2, 7_2 | Verpflichtender Kontrakt für Funktionen und Parameter entfällt. CONTRACTED bleibt im Code. | §3.5.1 und Einleitung. Der Kommentar und zwei Textstellen erklären die weggefallene Wirkung. |
| 2_3, 5_6, 10_schlussbericht_fur_behorden_und_management | Das Leseprogramm muss die Zuordnung zur Basisklasse kennen. Der Transfer allein garantiert sie nicht mehr. | Einleitung und §4.3.4. ALIAS entfällt. Die Ilistaler schicken weiterhin ihre Erweiterungen. |
| 4_3, 8_2 | TRANSFER, BASKET, TID und qualifizierte Punktnamen werden zu ili:transfer, Themen-Tags, ili:bid, ili:tid und XML-Namensräumen. Header mit Modell und Absender, kein ALIAS. | §§4.3.2–7. Das Original verwendet abweichende Schreibweisen für IlisTour. Der Namensraum folgt der Modelldeklaration. |
| 4_3, 8_2 | Strukturwerte mit Modellpräfixen, P/C1 usw. als geom:coord/geom:c1 usw. | §4.3.11. Kapitel 8.2 zeigt die Hülle für die verwendeten Namensräume. Auslassungen stehen in XML-Kommentaren. Beide Ausschnitte werden mit dem technischen Datensatz verglichen. |
| 4_3 | Zustandsmeldung aus der Bahn in IhBAktuell verschoben, Bahn über ili:ref verknüpft. Die ausgelassenen Betriebszeiten und Entscheide gehören ebenfalls zu anderen Themen. | §§4.3.6–9 und IlisTour.IhBAktuell. Für neuen Behälter und Objekt sind eigene Identifikationen nötig. Die fachliche Zuordnung folgt schon aus dem Originalmodell. Die frühere Verschachtelung war auch dort problematisch. |
| 8_3, 8_4 | Inkrementelle Nachlieferung und Identifikation auf die konkreten XTF-Attribute ili:kind, ili:operation und ili:tid bezogen. | §§4.3.6–7. Die Klarstellung unterscheidet FULL von INITIAL und UPDATE. Sie ändert keine Modellwerte. Die OID-Grundidee gab es bereits in 2.3. |
| 8_5 | Bei TRANSLATION OF bleibt ah:Dauer auch im französischen Tal erhalten. LapsTemps bleibt als Frage. | §4.3.3 schreibt die ursprünglichen Tagnamen vor. |

## Prüfung

Die Variante mit den alten Datumsgrenzen erzeugte in 2.4 zwei zusätzliche FORMAT-Diagnosen. Der temporäre Vorschauprozess auf Port 8091 wurde beendet. Beide Browserseiten zeigten die erwarteten Versionsunterschiede in 4, 7 und 8 sowie das gleiche Beispiel aus 6.12. Alle Kapitel-6-Dateien sind identisch.

Die vier Modelle stammen aus den Druckblöcken ohne Callouts, einschliesslich der Anmerkung 8 mit nachfolgendem Leerzeichen. Die kopierten Quelldateien behalten 46 Zeilen mit Leerraum am Ende aus dem Original. Nur dort meldet git diff --check ili23 Leerraum. Kein neuer Leerraumfehler in docs.

Java 25, interlis-java ed7a729 (Snapshot 49, Vorgänger 43 lieferte HTTP 404), ili2c 5.6.9 und ilivalidator 1.15.0. Prüfsummen stehen im Workflow. Für 2.3 stammen Units und CoordSys aus ili2c/standard, für 2.4 von models.interlis.ch/refhb24. Jeweils Ahland und Adressen einzeln, NatTour mit Ahland, IlisTour mit allen Importen und alle vier zusammen geprüft. Nur die ersten beiden bestehen. Die zehn interlis-java-Diagnosen im Verbund sind wortgleich, ili2c stoppt jeweils bei NatTour Zeile 100. Der geprüfte Snapshot akzeptiert TIMESYSTEMS. Beide verify-Läufe enden mit Status 1. Die Vergleichsstufe ist separat ausgewiesen.

Der technische Transfer ergänzt die Betreiberin mit Bahngesellschaft, Namen, Sprache und Kurzbezeichnung sowie zwei 2D-Endpunkte aus den Stationslagen. Die Bergstation hat keinen überlieferten WGS84-Wert. Ihr Platzhalter aus 4.3 entfällt. Auch die ausgelassenen Betriebsdaten werden nicht erfunden. In 8.2 fehlen zusätzlich Talstation, WGS84, Trassee, WandererSchlittler und Meldung. Die ursprünglichen Stationswerte, WGS84-Talstation, Bildadresse, Zeitwerte und Meldungsdaten aus 4.3 bleiben erhalten. XML-Abgleich und Negativproben für X und WGS84 bestanden. Der Modellfehler blockiert die Transfervalidierung einschliesslich der Bahnart-Gegenprobe.

[Unabhängiger Review](P1-REVIEW.md) bestätigt Variante A. Abschliessend wurde der XML-Test um Pflichtfelder und eine WGS84-Gegenprobe ergänzt und erneut mit beiden Werkzeugketten ausgeführt. Die technische Gesamtfreigabe bleibt offen. [Separate Befunde](P1-BEFUNDE.md).
