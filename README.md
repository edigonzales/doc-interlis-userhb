# doc-interlis-userhb

Das AsciiDoc-Handbuch beginnt bei `docs/master.adoc`. Die vollständigen
Ilistal-Modelle und der XTF-2.4-Transfer liegen unter `examples/`.

Zur Prüfung werden Java, Python 3, der offizielle
[ili2c](https://downloads.interlis.ch/ili2c/),
[ilivalidator](https://downloads.interlis.ch/ilivalidator/) und die
[INTERLIS-2.4-Standardmodelle](https://models.interlis.ch/refhb24/) `Units.ili`
und `CoordSys.ili` benötigt. Der Workflow unter `.github/workflows/` enthält
die geprüften Versionen und Prüfsummen.

```sh
ILI2C_JAR=/pfad/zu/ili2c.jar \
ILIVALIDATOR_JAR=/pfad/zu/ilivalidator-1.15.0.jar \
STANDARD_MODELS24=/pfad/zu/refhb24 \
./scripts/verify-examples.sh
```

ilivalidator 1.15.0 wertet die Bedingung `CheckTrasseeStartAndEndPoint`
in der Inspektionssicht nicht aus. Das Prüfskript vergleicht deshalb
zusätzlich für den Ponylift die Stationskoordinaten mit den Trassee-Endpunkten.
