# doc-interlis-userhb

Das AsciiDoc-Handbuch beginnt bei `docs/master.adoc`. Die vollständigen
Ilistal-Modelle und der XTF-2.4-Transfer liegen unter `examples/`.

## Beispiele prüfen

Benötigt werden Java 25, Python 3 und die INTERLIS-2.4-Standardmodelle
`Units.ili` und `CoordSys.ili` von
[models.interlis.ch](https://models.interlis.ch/refhb24/).

Der [interlis-java-Compiler](https://github.com/edigonzales/interlis-java)
kann die normgerechte Erweiterung zweidimensionaler Koordinaten um die Höhe
prüfen. Verwende seinen Compiler-Launcher:

```sh
INTERLIS_COMPILER=/pfad/zum/compiler/cli/bin/interlis-compiler \
STANDARD_MODELS24=/pfad/zu/refhb24 \
./scripts/verify-examples.sh
```

Der Workflow enthält den geprüften Snapshot
`0.2.0-20261204.195114-43` vom Commit `1acca5564bc82a94deaf7261004942534dae38a0`,
die Downloadquelle und SHA-256-Prüfsumme. Das Skript prüft zuerst den
eigenständigen Kontext unter `examples/checks24/` und einen gezielt
unzulässig erweiterten Koordinatenbereich. Danach prüft es die vier
vollständigen Modelle einzeln und gemeinsam sowie die Übereinstimmung mit
den abgedruckten Beispielen.

Mit diesem Snapshot besteht der eigenständige Kontext die Prüfung.
**Der vollständige Modellverbund ist noch nicht freigegeben.** Der Compiler
meldet Fehler bei `INTERLIS.TIMESYSTEMS` und beim numerischen Ergebnis von
`Multiply`. Diese Diagnosen bleiben sichtbar. Das Skript endet dann mit
einem Fehlerstatus.

Zum Vergleich können die offiziellen Werkzeuge verwendet werden:

```sh
ILI2C_JAR=/pfad/zu/ili2c.jar \
ILIVALIDATOR_JAR=/pfad/zu/ilivalidator.jar \
STANDARD_MODELS24=/pfad/zu/refhb24 \
./scripts/verify-examples.sh
```

ili2c 5.6.9 lehnt die 2D→3D-Erweiterung ab. Auch der mit ili2c arbeitende
ilivalidator kann den wiederhergestellten Modellstand daher nicht
vollständig validieren. Der Vergleichsschritt im Workflow dokumentiert
diese Grenze. Die primäre Compilerprüfung muss erfolgreich sein, damit
der Workflow erfolgreich endet.

`ILIVALIDATOR_JAR` lässt sich auch beim Aufruf mit `INTERLIS_COMPILER`
angeben. Das Skript führt dann zusätzlich die modellbasierte Transferprüfung
und einen negativen Test mit einer ungültigen Bahnart aus. Ohne diese
Variable wird die Transferprüfung ausdrücklich als ausstehend gemeldet.
Der separate Endpunktvergleich des Ponylift-Trassees und sein Negativtest
werden unabhängig davon ausgeführt. Sie prüfen nur diesen Zusammenhang,
nicht den vollständigen Transfer.
