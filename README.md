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

## P3 · Im Browser ausprobieren

In Kapitel 2.2 lassen sich die Verbindungen zwischen Bergbahnen und Gesellschaften
ändern. Kapitel 4.2 zeigt die zugehörigen Rollen im Modell. In Kapitel 5.2
passt sich das Klassendiagramm der gewählten Namenslänge an. In Kapitel 6.14
lassen sich die beiden Aussagen der Windbedingung einzeln nachvollziehen.
Die Versuche in 2.2 und 6.14 funktionieren auch ohne WASM. Der Buchtext bleibt
ohne JavaScript lesbar.

Für die Vorschau mit benachbarten Checkouts und Java 25 einmal die Abhängigkeiten
vorbereiten. Nach Änderungen am Lab oder Dienst den dritten Befehl wiederholen.

```sh
(cd ../interlis-web && npm ci --prefix interlis-wasm-teavm && ./gradlew "-PnodeExecutable=$(command -v node)" prepareBrowserHarness)
(cd ../interlis-lab-web-component && npm ci)
(cd ../docs_interlis_guru && ./scripts/prepare-local.sh)
(cd ../docs_interlis_guru && java -Dthoth.work.dir=.thoth/cache-local -jar ../thoth/thoth-biblios/build/libs/*-all.jar serve --config biblios.local.yml --use-local-working-tree --port 8091)
```

[Handbuch 2.4](http://localhost:8091/userhb/ili24/) ·
[P3 und Prüfstand](spec/P3-PILOTKAPITEL.md)

Die fünf Editorübungen liegen separat in learn_interlis_guru. Mit
`../learn_interlis_guru/scripts/serve.sh 8092` starten.

Die versionierten Dateien unter `docs/labs/*/lab.json` enthalten den
ausführbaren Quelltext einschliesslich der Abhängigkeiten. Erzeugung mit
`python3 scripts/prepare-labs.py "$STANDARD_MODELS24"`, Prüfung mit
`python3 scripts/prepare-labs.py "$STANDARD_MODELS24" --check`. Die
Standardmodelle müssen den Prüfsummen im Workflow entsprechen. Bei Änderungen
an NatTour, Ahland oder Bahnen.ili die Dateien neu erzeugen und mitcommitten.
