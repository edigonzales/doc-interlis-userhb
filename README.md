# doc-interlis-userhb

Das AsciiDoc-Handbuch beginnt bei `docs/master.adoc`. Die vollständigen
Ilistal-Modelle und der XTF-2.4-Transfer liegen unter `examples/`.

## Beispiele prüfen

Benötigt werden Java 25, Python 3 und die INTERLIS-2.4-Standardmodelle
`Units.ili` und `CoordSys.ili` von
[models.interlis.ch](https://models.interlis.ch/refhb24/).

Mit dem [INTERLIS Compiler](https://github.com/edigonzales/interlis-compiler) läuft die Prüfung so.

```sh
INTERLIS_COMPILER=../interlis-compiler/interlis-compiler-cli/build/install/interlis-compiler/bin/interlis-compiler \
STANDARD_MODELS24=/pfad/zu/refhb24 \
./scripts/verify-examples.sh
```

Die CI verwendet Snapshot `0.2.0-20261211.140435-49` (Commit `ed7a729`).
Der Workflow enthält Downloadadressen und SHA-256-Prüfsummen.
Die vier Dateien unter `examples/models24` entsprechen Kapitel 4.2 ohne
Anmerkungsnummern. Die Prüfung vergleicht den Abdruck und kompiliert die
Modelle mit ihren Abhängigkeiten sowie als Gesamtbestand.

**Der Modellverbund ist nicht freigegeben.** Ahland und Adressen bestehen.
Seit P1.1 bleibt die Pflichtangabe bei `Dauer` erhalten. Mit interlis-compiler
`9b96c4ee` scheitert NatTour noch am Ergebnistyp von Multiply. In IlisTour
kommen acht Diagnosen zu Koordinaten und Vererbung hinzu. Die Gesamtprüfung
endet mit Fehlerstatus.

Für den separaten Vergleich mit ili2c und ilivalidator gilt folgender Aufruf.

```sh
ILI2C_JAR=/pfad/zu/ili2c.jar \
ILIVALIDATOR_JAR=/pfad/zu/ilivalidator.jar \
STANDARD_MODELS24=/pfad/zu/refhb24 \
./scripts/verify-examples.sh
```

ili2c 5.6.9 akzeptiert NatTour. In IlisTour scheitert die Verfeinerung
der beiden Stationskoordinaten. Damit kann ilivalidator 1.15.0 weder
den Transfer noch den Negativtest zur Bahnart abschliessend prüfen.

**Hinweis zu Daten aus früheren Fassungen** · In NatTour heisst der
Aufzählwert jetzt `Luftseilbahn` statt `Lufseilbahn`. Bei der Übernahme
betroffener Daten muss der Wert angepasst werden.

Die XML-Beispiele in 4.3 und 8.2 sind Ausschnitte. Der technische Datensatz
unter `examples/xtf24` ergänzt die Betreiberin mit ihrer Bahngesellschaft
und die beiden Trassee-Endpunkte. Für die Bergstation ist kein WGS84-Wert
überliefert. Der leere Platzhalter aus 4.3 entfällt im Datensatz.
Die Prüfung vergleicht die abgedruckten Werte, Attribute und Reihenfolge
mit dem Datensatz. Sie vergleicht auch X und Y der 3D-Stationen mit der
2D-Linie und testet einen abweichenden Endpunkt. Die vollständige
Gleichheit der Punkte einschliesslich Höhe bleibt ungeprüft.

## Arbeitsunterlagen zur Migration

Unter [spec/](spec/README.md) stehen die [14 Befunde](spec/P1-BEFUNDE.md),
die [Forumsdiskussionen und Entwürfe](spec/P1-FORUM.md) und der separate
[Compilervergleich](spec/tests/README.md). Biblios publiziert nur das Handbuch unter `docs/`.

## Statisches Handbuch und Vorschau

Das Handbuch enthält keine eingebetteten Übungen. Die fünf Übungen im separaten
INTERLIS Lab lassen sich über `../learn_interlis_guru/scripts/serve.sh 8092` starten.
Der [P3-Bericht](spec/P3-PILOTKAPITEL.md) beschreibt die frühere Einbettung.

Für die [lokale HTML-Vorschau](http://localhost:8091/userhb/ili24/) die
Vorbereitung in `../docs_interlis_guru/README.md` beachten. Nach der Vorbereitung
genügt folgender Aufruf mit Java 25.

```sh
cd ../docs_interlis_guru
java -Dthoth.work.dir=.thoth/cache-local -jar ../thoth/thoth-biblios/build/libs/*-all.jar serve --config biblios.local.yml --use-local-working-tree --port 8091
```

## Abbildungen pflegen

Die UML-Diagramme 2, 3, 5, 6, 13, 44 und 61 verwenden [PlantUML 1.2025.4](https://repo.maven.apache.org/maven2/net/sourceforge/plantuml/plantuml/1.2025.4/plantuml-1.2025.4.jar)
mit dem integrierten Layout Smetana. Das Skript liest alle nummerierten
Quellen in `figures/` mit dem gemeinsamen Stil aus `figures/style.puml`.
Die JAR-Datei als `~/.cache/plantuml/plantuml-1.2025.4.jar` ablegen
oder ihren Pfad mit `PLANTUML_JAR` angeben.

```sh
./scripts/generate-figures.sh
```

Das Skript benötigt Python ab 3.9. `scripts/format-uml.py` passt die
Klassenkästen an das Raster der übrigen Abbildungen an. Die SVG-Dateien
unter `docs/images/` zusammen mit den Quellen
versionieren. Zur Anzeige genügt Biblios. Abb. 4 ist direkt als SVG
gezeichnet, damit der in der Legende erwähnte Knick erhalten bleibt.
Die Positionen der Klassen entsprechen Abb. 5.

Abb. 7–10 sind AsciiDoc-Tabellen in `docs/userhb_2_2.adoc`.
Abb. 11 und 22 verwenden gemeinsam `docs/images/userhb_fig11.svg`. Die
Bildlegenden und Alternativtexte stehen beim jeweiligen Verweis im Kapitel.

Für alle übrigen SVGs ist die Datei in `docs/images/` selbst die Quelle.
Bei den Beziehungsdiagrammen sind die Positionen der Rollen, Kardinalitäten
und Pfeilspitzen dort ausdrücklich festgelegt. Die INTERLIS-Beispiele zu
Abb. 26–28, 48, 49, 51 und 52 stehen als Quelltext im jeweiligen Kapitel.

### Massstab und Schrift

Die SVGs verwenden Schwarz, Weiss und Grautöne. Bei einer `viewBox` von
`0 0 500 200` erhält das SVG `width="400px" height="160px"`. Damit entspricht
eine Zeicheneinheit 0,8 CSS-Pixeln bzw. 0,6 Punkt im PDF. Die Breite im
Bildverweis offen lassen. Kleine Diagramme behalten so ihre natürliche Grösse.
Bei breiten Diagrammen zuerst die Anordnung optimieren und erst bei Bedarf
die gesamte Zeichnung proportional verkleinern.

Für UML gelten folgende Masse in Zeicheneinheiten.

- Weisse Kästen mit eckigen Ecken und schwarzen Linien der Stärke 1,2.
- Mindestbreite 100. Dieselbe Klasse mit demselben Inhalt gleich breit zeichnen.
- Kopf 36 hoch, bei einem Stereotyp 52. Klassennamen in Source Sans 3,
  fett, Grösse 17, zentriert.
- Attribute linksbündig in JetBrains Mono, Grösse 15, mit 9 Einheiten
  Rand und 22 Einheiten Zeilenabstand. Pro Zeichen 9 Einheiten einplanen.

Die gemeinsame PDF-Vorlage und die Prüfung der gedruckten Masse liegen
im Portalprojekt `docs_interlis_guru` unter `pdf/userhb/` und
`scripts/check-handbook-pdf.py`.

Zusammengesetzte Abbildungen verwenden einen offenen Block mit der Rolle
`figure`, dessen Titel den AsciiDoc-Zähler `{counter:figure-number}` fortsetzt.
Abb. 36 übernimmt die drei Karten aus dem [Original, Seite 63](https://www.interlis.ch/download/interlis2/ili23_handbuch_final_d.pdf#page=63).
Die Dateien `userhb_fig36_ch.png`, `userhb_fig36_fr.png` und `userhb_fig36_de.png`
enthalten die historischen Karten in ihrer ursprünglichen Auflösung. Das PDF
spiegelt jede eingebettete Bitmap bei der Anzeige vertikal. Die PNGs enthalten
diese Korrektur bereits. Ländernamen und Anordnung stehen in
[Kapitel 6.7](docs/userhb_6_7.adoc).
