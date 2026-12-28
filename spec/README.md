# Arbeitsunterlagen zum Benutzerhandbuch

## P1 · Migration

Ausgangspunkt ist die [Minimalmigration](P1-MIGRATION.md) von `704a37f` auf `0ce5fcb`. Der [historische Review](P1-REVIEW.md) bestätigt den eingegrenzten Umfang. Die Freigabe der vollständigen Modelle und der modellbasierten Transferprüfung bleibt offen.

1. [Befunde 1–14](P1-BEFUNDE.md) enthalten die aktuelle fachliche Einschätzung. Bei einer Entscheidung dort Datum, Begründung und gegebenenfalls Commit nachtragen.
2. [Compilervergleich](tests/README.md) dokumentiert die isolierten Versuche, Werkzeugstände und Wiederholung.
3. [Forumsdiskussionen und Entwürfe](P1-FORUM.md) trennen Rückmeldungen und Beschlüsse. Bei neuen Erkenntnissen auch den betreffenden Befund aktualisieren.

Biblios liest nur `docs/`. Die Proben sind unabhängig von den [Handbuchbeispielen](../examples/) und deren [Prüfung](../README.md). Für historische Vergleiche die Git-Stände verwenden. Lokale Rohprotokolle und die überholten Zwischenberichte bleiben ausserhalb des Repositories.

## P2 · INTERLIS Lab

Der [Umsetzungsplan](P2-LAB.md) beschreibt den neuen Einstieg in Kapitel 5.2, die fünf Übungen und die technische Integration. Die [Bedienprobe](P2-Tramlinie.html) zeigt die vorgesehenen Zustände ohne Compiler.

## P2.1 · Generische Web Components

Der [Architektur- und Umsetzungsplan](P2-WEB-COMPONENTS.md) trennt die Publikation mit Thoth vom Lab und der gemeinsamen WASM-Laufzeit.

## P3 · Interaktive Pilotkapitel

Der [Umsetzungs- und Prüfbericht für drei Pilotkapitel](P3-PILOTKAPITEL.md) beschreibt die Versuche zu Kardinalitäten, Vererbung und Konsistenzbedingungen sowie deren Abnahme.
