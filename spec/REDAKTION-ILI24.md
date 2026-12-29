# Redaktionelle Bestandsaufnahme des INTERLIS-Benutzerhandbuchs

**Arbeitsstand** [ili24 · 1809af4](https://codeberg.org/edigonzales/doc-interlis-userhb/src/commit/1809af45743e4cdc838f6b50e7ed19d46d272824). Die Zeilenangaben gelten für diesen Stand. Die Vorschläge sind noch offen.

## Empfehlung

Zuerst die Lesefehler in A und B beheben. Die drei fehlerhaften Namen in C in einem eigenen Commit berichtigen. Sie betreffen gedruckte Ausschnitte. Die vollständigen Modelle verwenden bereits die richtigen Namen. Die Entscheidungen in D bis F separat treffen.

## A · Übertragung und Satz

Bei zwölf Vorkommen fehlt zwischen Wortstamm und Bindewort der Ergänzungsstrich samt Abstand. Das [Original](https://www.interlis.ch/download/interlis2/ili23_handbuch_final_d.pdf) zeigt die Trennung, teilweise über zwei Zeilen hinweg. Zwei der drei Vorkommen von «Talund» stehen im Fliesstext und in der Legende von Abb. 26.

| Fundstelle | Im Handbuch | Vorschlag | PDF-Seite |
|---|---|---|---|
| [2.2 L11](../docs/userhb_2_2.adoc#L11) | Talund · Luftseilund · Skiund | Tal- und · Luftseil- und · Ski- und | 11 |
| [2.2 L15](../docs/userhb_2_2.adoc#L15) | Tochteroder | Tochter- oder | 11 |
| [2.3 L7](../docs/userhb_2_3.adoc#L7) | Betriebsund | Betriebs- und | 17 |
| [2.3 L47](../docs/userhb_2_3.adoc#L47) | Schneeund | Schnee- und | 18 |
| [3.2 L11](../docs/userhb_3_2.adoc#L11) | Konsistenzund · Modellals | Konsistenz- und · Modell- als | 28 |
| [3.3 L9](../docs/userhb_3_3.adoc#L9) | Ingenieurund | Ingenieur- und | 29 |
| [5.1 L35](../docs/userhb_5_1.adoc#L35) und [5.1 L37](../docs/userhb_5_1.adoc#L37) | Talund | Tal- und | 45 |
| [6.7 L134](../docs/userhb_6_7.adoc#L134) | Schwereoder | Schwere- oder | 62 |

**Vier Absatzbrüche sind in der HTML-Ausgabe sichtbar.** Jeweils die Leerzeile entfernen. Ein einfacher Zeilenumbruch in der Quelle ist unproblematisch.

| Fundstelle | Zusammengehöriger Text |
|---|---|
| [3.4 L4](../docs/userhb_3_4.adoc#L4)–6 | «HTML (dem Format von Webseiten)» |
| [6.17 L5](../docs/userhb_6_17.adoc#L5)–7 | «aus denen geübte Kartenleser» |
| [8.2 L65](../docs/userhb_8_2.adoc#L65)–67 | «dass alle Identifikationen» |
| [9.2 L5](../docs/userhb_9_2.adoc#L5)–7 | «eben das Ilishorn» |

Weitere Übertragungen mit eindeutiger Vorlage sind «TextAttribute» → «Text-Attribute» ([2.3 L172](../docs/userhb_2_3.adoc#L172)), «WebPräsentationssystem» → «Web-Präsentationssystem» ([2.4 L5](../docs/userhb_2_4.adoc#L5)), «Rollennahmen» → «Rollennamen» ([4.2 L302](../docs/userhb_4_2.adoc#L302), Anmerkung 9 zu NatTour) und «BézierKurven» → «Bézier-Kurven» ([7.3 L3](../docs/userhb_7_3.adoc#L3)). Vgl. PDF S. 24, 35 und 103.

## B · Sprache, Navigation und Darstellung

| Fundstelle | Befund | Empfohlener Eingriff |
|---|---|---|
| [1 L14](../docs/userhb_1_lekture_zwischen_dichtung_und_wahrheit.adoc#L14) | Biblios zeigt «der lässt Kapitel Kapitel 5 bis Kapitel 8 einfach weg». | Das Wort «Kapitel» vor dem ersten automatisch beschrifteten Verweis entfernen. |
| [2.4 L19](../docs/userhb_2_4.adoc#L19) | «Betriebentscheide» steht bereits auf PDF S. 25. | «Betriebsentscheide» wie in [2.3 L75](../docs/userhb_2_3.adoc#L75) und beim Klassennamen in [4.2 L462](../docs/userhb_4_2.adoc#L462). |
| [5.2 L3](../docs/userhb_5_2.adoc#L3) | «Hundert Zeichen … mag» und «Kinder- und- FamilienSchlittenlift» | «Hundert Zeichen … mögen» und «Kinder- und Familienschlittenlift Region Ilishorn». Den absichtlich langen Namen als Pointe bewahren. |
| [6.15 L47](../docs/userhb_6_15.adoc#L47) | «Bergbahn, auf den er sich bezieht» | «Bergbahn, auf die er sich bezieht». |
| [6.17 L7](../docs/userhb_6_17.adoc#L7) | «hervor schaut» | «hervorschaut». |
| [7.2 L35](../docs/userhb_7_2.adoc#L35) | «TALERToEUR» weicht in der Grossschreibung von Aufruf und Deklaration in [7.2 L10](../docs/userhb_7_2.adoc#L10) und [7.2 L21](../docs/userhb_7_2.adoc#L21) ab. | Im Begleittext `TALERtoEUR` verwenden. In [7.2 L52](../docs/userhb_7_2.adoc#L52) «Systemparametern» schreiben. |
| [8.1 L11](../docs/userhb_8_1.adoc#L11) | «möglich, … eine Datei … schicken» | «… zu schicken». |
| [8.2 L57](../docs/userhb_8_2.adoc#L57) | Der Hinweis «hier fett gedruckt» führt in Abb. 67 ins Leere. | «Aha, hier war einmal etwas Einfacheres. Im Element `nat:Name` steht ‹Ponylift Ilisdorf›.» So lässt sich die Stelle auch ohne Syntaxfarben finden. |
| [9.3 L7](../docs/userhb_9_3.adoc#L7) | Der Einschub «also die Datenobjekte» bleibt offen. | «Damit auch die Abbilder der Realität, also die Datenobjekte, die spezifischen Computersysteme …» |
| [9.3 L9](../docs/userhb_9_3.adoc#L9) | «systemunabängig» | «systemunabhängig». Bereits auf PDF S. 112. |
| [10 L30](../docs/userhb_10_schlussbericht_fur_behorden_und_management.adoc#L30) | «aller beteiligtenrStellen» | «aller beteiligten Stellen». Bereits auf PDF S. 116. |

Fünf fest eingetragene Abschnittsnummern lassen sich mit den vorhandenen Überschriften verknüpfen. Die Ziele passen inhaltlich. Die Kurzbeschriftung von Biblios jeweils mitprüfen.

| Verweis | Ziel |
|---|---|
| [4.2 L117](../docs/userhb_4_2.adoc#L117) | 2.3.4 · Ilistaler Spezialitäten, Gebäudeadressen |
| [6.1 L108](../docs/userhb_6_1.adoc#L108) | 5.4 · Abstrakte Eigenschaften |
| [6.7 L28](../docs/userhb_6_7.adoc#L28) | 6.7.5 · Dreidimensionale Koordinaten. Die Quellenangabe zur gedruckten Literatur beibehalten. |
| [6.14 L197](../docs/userhb_6_14.adoc#L197) | 7.3 · Liniensegmente, insbesondere Abb. 64 mit `SegmentEndPoint` |
| [8.5 L10](../docs/userhb_8_5.adoc#L10) | 6.18 · Schema in einer Fremdsprache |

## C · Drei inkonsistente Strukturbezeichnungen

Alle drei Abweichungen stehen bereits im Original. Einsteiger, die den Ausschnitt abtippen, erhalten unterschiedliche Namen für dieselbe Struktur. Die Änderung betrifft je einen Bezeichner. Sie lässt Datentypen, Vererbung und didaktische Aussage unverändert.

| Fundstelle | Abweichung und Vorschlag | Vergleich |
|---|---|---|
| [6.11 L26](../docs/userhb_6_11.adoc#L26)–29 · PDF S. 73 | `STRUCTURE Bezeichung` → `STRUCTURE Bezeichnung` passend zu `END Bezeichnung;` | [NatTour.ili](../examples/models24/NatTour.ili#L15) |
| [6.12 L74](../docs/userhb_6_12.adoc#L74)–76 · PDF S. 76 | `END inTagen;` → `END ZeitdauerInTagen;` passend zu Deklaration und Abb. 47 | [Ahland.ili](../examples/models24/Ahland.ili#L59) |
| [6.14 L159](../docs/userhb_6_14.adoc#L159)–161 · PDF S. 90 | `STRUCTURE Bahnbezeichung` → `STRUCTURE Bahnbezeichnung` passend zu Abschluss und Verwendung in `BAG` | [NatTour.ili](../examples/models24/NatTour.ili#L31) |

## D · Entscheidungen zur Geschichte und zu den Beispielen

1. **Welches Gasthaus liegt an der Dorfstrasse 27?** [2.3 L94](../docs/userhb_2_3.adoc#L94) beginnt mit dem Schnellimbiss INTERLUNCH und endet beim Hotel Sonne. Der Wechsel steht bereits im Original. Ich würde im letzten Satz beim Schnellimbiss bleiben. Falls beide denselben Eingang nutzen sollen, dies ausdrücklich sagen.
2. **Wie heisst das Adressmodell?** In [Abb. 16](../docs/images/userhb_fig16.svg) und [2.3 L92](../docs/userhb_2_3.adoc#L92) steht `Gebaeudeadressen`. In [4.2 L103](../docs/userhb_4_2.adoc#L103) und [4.2 L440](../docs/userhb_4_2.adoc#L440) lautet der Pfad `Adressen.Gebaeude.Hauseingang`. Ich würde den vereinfachten Einstieg erhalten und beim Übergang in Kapitel 4.2 den tatsächlichen Pfad nennen.
3. **Wie lange dauert die Fahrt?** [4.3 L51](../docs/userhb_4_3.adoc#L51), [8.2 L61](../docs/userhb_8_2.adoc#L61) und [8.5 L6](../docs/userhb_8_5.adoc#L6) nennen drei Minuten. [8.3 L3](../docs/userhb_8_3.adoc#L3)–5 korrigiert siebzehn auf eine Minute. Wie in [P1, Befund 11](P1-BEFUNDE.md) empfehle ich 17 → 3. Dann müssen der ursprüngliche Volltransfer in beiden Kapiteln, der Begleittext und der [Testdatensatz](../examples/xtf24/ilistal-ponylift.xtf#L47) zusammen geändert werden. Die acht Minuten Wartezeit bleiben erhalten. Alternativ das heutige Datenbeispiel mit drei Minuten behalten und die siebzehn Minuten als hypothetischen Erfassungsfehler einführen.
4. **Worauf verweist die Bedingung?** [6.14 L204](../docs/userhb_6_14.adoc#L204)–208 deklariert `Trasseeverlauf`, verwendet aber `Trassee` und `PARENT == LageTalstation`. Der vollständige Code in [4.2 L383](../docs/userhb_4_2.adoc#L383) steht in einer Inspektion. Ein blosses Ersetzen des Operators reicht nicht. Als [P1, Befund 9d](P1-BEFUNDE.md) weiterführen.
5. **Welche Identifikation gilt über Lieferungen hinweg?** [8.2 L65](../docs/userhb_8_2.adoc#L65)–72 stellt das Präfixverfahren als allgemeine Regel dar, der Nachsatz spricht von einem Vorschlag. [8.4 L22](../docs/userhb_8_4.adoc#L22) unterscheidet die Lieferarten bereits. In 8.2 das Verfahren der Ilistaler als Beispiel einordnen. Vor Änderungen an Identifikatoren und Modellen [P1, Befund 14](P1-BEFUNDE.md) entscheiden.

## E · Stilfragen für das ganze Buch

- [1 L12](../docs/userhb_1_lekture_zwischen_dichtung_und_wahrheit.adoc#L12) «an Hand» → «anhand». «Webpage» ([2.1 L5](../docs/userhb_2_1.adoc#L5) und [10 L11](../docs/userhb_10_schlussbericht_fur_behorden_und_management.adoc#L11)), «Web-Seite» ([2.4 L7](../docs/userhb_2_4.adoc#L7)) und «Webseite» ([3.5 L7](../docs/userhb_3_5.adoc#L7)) bei gleicher Bedeutung als «Webseite» schreiben. Eigennamen wie WebSys behalten. Bei geänderten Überschriften die bisherigen Sprungziele sichern.
- «graphisch» und «grafisch» kommen beide vor. Ich würde in der Prosa «grafisch» wählen. Das berührt auch Bildlegenden und Alternativtexte. Schweizer Ausdrücke wie «Billette», «Schlittler» und das erzählerische «snöben» in [8.4 L11](../docs/userhb_8_4.adoc#L11) beibehalten.
- Bei der ersten Erklärung eines konkreten Bezeichners im Fliesstext Codeformat verwenden, etwa `MANDATORY` oder `SegmentEndPoint`. Fachwörter wie «Klasse» und «Beziehung» bleiben gewöhnlicher Lesetext. [6.2 L43](../docs/userhb_6_2.adoc#L43) und [7.2 L61](../docs/userhb_7_2.adoc#L61) verwenden `Text * 100`, [7.2 L8](../docs/userhb_7_2.adoc#L8) verwendet `TEXT*100`. Die Schreibweise der Schlüsselwörter separat mit dem Compiler prüfen.
- Bei «0.13%» ([6.13 L83](../docs/userhb_6_13.adoc#L83)) und «95%» ([6.14 L86](../docs/userhb_6_14.adoc#L86)) im Lesetext ein geschütztes Leerzeichen vor dem Prozentzeichen erwägen. Zahlen und Operatoren im Code unverändert lassen.

## F · Zeitgebundene Aussagen für den späteren Faktencheck

- [Vorwort L4](../docs/userhb_0_vorwort.adoc#L4)–8 trennt die Angaben der ursprünglichen Herausgeberschaft und Autoren noch nicht von der Bearbeitung für 2.4. Herkunft und Bearbeitungsstand getrennt ausweisen. Historische Kontakte vor einer erneuten Publikation prüfen.
- [3.1 L10](../docs/userhb_3_1.adoc#L10) beschreibt mit «Zurzeit» den Stand textueller UML-Notation. [3.4 L4](../docs/userhb_3_4.adoc#L4) verallgemeinert mit «Neuere Austauschformate sind alle …» die Rolle von XML. Ich würde die zweite Aussage auf die im Kapitel behandelten XML-Formate eingrenzen.
- [3.5 L5](../docs/userhb_3_5.adoc#L5)–9 nennt Websites und verfügbare Werkzeuge. Vor einer Aktualisierung die Zielseiten, Produktnamen und Verfügbarkeit prüfen und die drei Adressen direkt verlinken. In Zeile 7 «zum modellbasierten Ansatz» schreiben.

## Prüfumfang und Grenzen

Die Prüfung folgte den Includes von [master.adoc](../docs/master.adoc) durch alle 61 Inhaltsdateien. Sie umfasste Vorwort, Kapitel 1–10, Bildlegenden, Alternativtexte und Codeblöcke. Der Abgleich mit dem PDF erfolgte gezielt bei auffälligen Stellen.

- In der lokalen HTML-Ausgabe führen alle 218 Vorkommen interner Fragmentlinks einschliesslich Navigation zu vorhandenen IDs. Keine doppelte ID gefunden. Die 68 Anker von `fig1` bis `fig68` stimmen mit der Nummer ihrer Legende überein.
- In Kapitel 4 stimmen die Nummern aller 49 Codeanmerkungen mit den Erläuterungslisten überein. Die 85 INTERLIS- und zwei XML-Blöcke wurden als Lehrtext behandelt. Die Ausschnitte sind teils absichtlich unvollständig.
- [Der Ausschnittvergleich](../scripts/check-ponylift-excerpts.py) für 4.3 und 8.2 mit dem XTF-Testdatensatz besteht. Das erklärt, weshalb der Widerspruch zur Geschichte in 8.3 bei diesem Test unentdeckt bleibt.
- Bild und Text wurden an ausgewählten Stellen verglichen, darunter Abb. 16, 26, 28, 47, 64 und 67. Keine vollständige fachliche Neuabnahme aller Zeichnungen, keine neue Compiler- oder Normprüfung und keine externe Linkprüfung. Die Befunde sind eine Arbeitsliste für das Lektorat.
