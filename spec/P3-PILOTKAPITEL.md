# P3 · Drei interaktive Kapitel im Ilistal

**Historischer Stand nach [P2.1](P2-WEB-COMPONENTS.md).** Die Einbettungen wurden entfernt. Die Tests verwenden nun die Testseite des Labs.

## Prüfstand

Lab 2.1.0, Diagramm 1.1.0 und Runtime 1.0.0 verwenden das bestehende Thoth.
Das Portal prüft die Buchformel und die Rollenvarianten bei der Vorbereitung.
Die Browserprobe prüft zusätzlich die beiden Rollen in der Compilerprojektion.
Das Diagramm erhält die Projektion der jeweiligen Lab-Sitzung über einen
benannten Slot und ein Ereignis. Für 101 erscheint ausschliesslich die
Rückmeldung zur abgelehnten Variante.

* Im Lab-Repository mit laufender [Vorschau](../README.md) zuerst
  `node scripts/pilots.cjs` ausführen. Die Probe prüft beide Fensterbreiten,
  Tastatureingaben, alle Kombinationen, schnelle Wechsel, zwei getrennte
  Tramlinienversuche, die Zahl der Kompilierungen, den gemeinsamen Worker,
  die Lesefassung und die 2.3-Seite.
* Mit den Lernseiten zusätzlich `node scripts/browser.cjs` ausführen.
  Die fünf Übungen, das blockierte WASM und der erneute Versuch wurden geprüft.
  In interlis-web prüft `node components/browser.cjs` den eigenständigen
  Diagrammmodus und die Wiederherstellung des Workers.
* Portal, Lernseiten, PDF und DOCX wurden lokal gebaut. Die Druckausgaben
  enthalten die drei Lehrtexte ohne Makros. Die Browserprobe bestand auch
  nach Installation aus dem gemeinsamen Archiv der beiden Websites.
* Für den Abgleich mit `scripts/prepare-labs.py --check` wurden die durch
  SHA-256 festgelegten Standardmodelle aus dem bisherigen Lab-Paket verwendet.
  Die lokale Spiegelkopie von CoordSys.ili hatte einen anderen Stand.
  Alle Beispielmodelle und Lab-Quelldaten blieben unverändert.

Ausstehend sind die didaktische Erprobung durch eine unbeteiligte Person,
die externe Bereitstellung des Archivs und die entfernte CI. Die Frage zur
alternativen Windstruktur bleibt offen. Der folgende Plan dokumentiert die
fachlichen Ziele und Abnahmekriterien.

Die Leserinnen und Leser sollen nach jedem Versuch eine Frage aus dem Buch in eigenen Worten beantworten können. Alle drei Versuche sind freiwillig. Text, Abbildungen und Modellbeispiele bleiben für sich verständlich. Der erste Durchgang umfasst genau einen Versuch je Kapitel.

| Reihenfolge | Frage | Tätigkeit | Was liefert die Antwort? |
|---|---|---|---|
| A · 2.2 | Darf eine Bahn zwei Betreiberinnen haben? | Verbindungen ändern und zählen | Vergleich mit der gezeigten Kardinalität |
| B · 5.2 | Weshalb ist die Grenze 101 unzulässig? | Verfeinerung und Oberklasse vergleichen | WASM-Compiler und Diagramm derselben Modellfassung |
| C · 6.14 | Warum ist Nordwind bei 0 km/h ein Widerspruch? | Zwei Angaben kombinieren und die Formel auswerten | Schrittweise Auswertung der abgedruckten Bedingung |

## A · Eine Bahn, zwei Gesellschaften

Einstieg unmittelbar nach [Abbildung 5](../docs/userhb_2_2.adoc#L84). Zuerst die Richtung der Beziehung erfahrbar machen. INTERLIS-Syntax kommt später im [bestehenden Versuch in 4.2](../docs/userhb_4_2.adoc).

1. Die Standseilbahn Ilisdorf–Ilishorn ist mit den Ilishornbahnen verbunden. Daneben steht eine zweite, als hypothetisch bezeichnete Gesellschaft. Die Person kann beide Verbindungen unabhängig an- und ausschalten.
2. Beim Zuschalten der zweiten Betreiberin bleiben beide Linien sichtbar. Direkt am Gesellschaftsende steht «2 zugeordnet · genau 1 erlaubt». Wird die letzte Verbindung entfernt, erklärt die Anzeige, dass die Bahn eine Betreiberin braucht.
3. Mit «Eine oder zwei zulassen» ändert sich die Regel bei unveränderten Verbindungen. Jetzt passt die bisher beanstandete Zuordnung. Null bleibt unzulässig.
4. Für die Gegenrichtung lässt sich der Ponylift derselben Gesellschaft zuordnen. Zwei Bahnen bei einer Gesellschaft sind bereits im Ausgangsmodell erlaubt. Das Sternchen bleibt während des gesamten Versuchs unverändert.

**Lernprobe.** Die Person kann zeigen, an welchem Ende sie die Zahl ändern muss, damit zwei Gesellschaften dieselbe Bahn betreiben dürfen.

**Umsetzung.** Zwei Spalten mit beschrifteten Objekten und Verbindungslinien, daneben native Auswahlfelder. Auf schmalen Bildschirmen untereinander. Die Grafik ist eine ergänzende Darstellung. Alle Zuordnungen, Zählwerte und Erklärungen sind auch als Text zugänglich. Keine Bedienung ausschliesslich per Ziehen. Die ursprüngliche Abbildung bleibt stehen.

Die Regeln aus dem [Bergbahnen-Experiment](../docs/labs/bergbahnen/lab.json) beim Vorbereiten mit den beiden kompilierten Rollen abgleichen. In 2.2 nur die kleinen vorbereiteten Werte ausliefern. Die Anzeige zählt Beziehungen dieser Szene und trifft keine Aussage zur Gültigkeit eines ganzen Datensatzes. Den Umfang der Rolle Bahn in Gegenrichtung separat prüfen. Keine zweite Kopie des Bergbahnenmodells pflegen.

**Abnahme.** Beide Regeln mit 0, 1 und 2 Betreiberinnen prüfen, zusätzlich zwei Bahnen bei derselben Gesellschaft. Ein Regelwechsel lässt die Objekte und Linien bestehen. Beim Öffnen dieses Versuchs auf einer frisch geladenen Buchseite startet kein Worker.

## B · Wie weit darf die Tramlinie gehen?

Das [Experiment bei Abbildung 27](../docs/userhb_5_2.adoc#L11) und die bisher unabhängige Diagrammprobe zu einem Versuch zusammenführen. Die Abbildung bleibt. Die zweite Schaltfläche zum erneuten Laden des Originalmodells entfällt an dieser Stelle.

Direkt unter der Auswahl stehen die Grenzen von Bahn und Tramlinie im Vergleich. Die Person sieht, welche Deklaration unverändert bleibt. Als Gegenbeispiel genügt der Satz «Ein Name mit 101 Zeichen wäre für die Tramlinie erlaubt, für eine Bahn aber zu lang.»

| Wahl | Fachliche Rückmeldung | Anzeige |
|---|---|---|
| 5 | Alle so zugelassenen Namen passen auch zur Bahn. | Bahn 100, Tramlinie 5 |
| 100 | Die Unterklasse darf die Grenze übernehmen. | Bahn 100, Tramlinie 100 |
| 101 | Die Unterklasse würde längere Namen zulassen als die Oberklasse. | Versuch 101 kennzeichnen, keine gültige Projektion vortäuschen |

**Umsetzung.** Das Lab besitzt die Auswahl und die laufende Prüfung. Beim ersten technischen Versuch prüfen, welche Typen und Vererbungskanten die Projektion für 5 und 100 tatsächlich zurückgibt. Die Darstellung erhält nur die passende Projektion und den Prüfzustand. Dazu eine kleine, dokumentierte Schnittstelle zwischen Lab und Diagramm vereinbaren, beispielsweise ein Ereignis am Lab und eine Eigenschaft am Diagramm. Die Website verbindet jeweils genau ein Paar innerhalb desselben Versuchs. Keine globale Suche nach der ersten Instanz. Die eigenständige Diagrammprobe aus P2.1 bleibt separat verwendbar.

Pro Auswahl genau ein Kompiliervorgang. Bei Erfolg die Projektion vor dem Schliessen derselben Sitzung holen. Keine Weitergabe von Snapshot-IDs. Beim Wechsel alte Ergebnisse sofort ausblenden. Für 101 nur bei der bereits in P2 geprüften konkreten Diagnose die fachliche Erklärung zeigen. Bei fehlenden Projektionsdaten bleibt das Compilerergebnis sichtbar. Bei Ausfall der Runtime bleiben Auswahl und erneuter Versuch erhalten.

**Abnahme.** 5 → 100 → 101 → 5, auch in schneller Folge. Bei 101 darf kein altes Diagramm als aktueller Stand erscheinen. Zwei gleichzeitig geöffnete Versuche beeinflussen sich nicht. Ein gemeinsamer Worker für das gesamte Dokument. Die [Quelle Bahnen.ili](../docs/labs/tramlinie/Bahnen.ili) bleibt unverändert.

## C · Windstille an der Bergstation

Einstieg nach der Erklärung der [Gleichheit beider Aussagen](../docs/userhb_6_14.adoc#L41), vor der Alternative mit der Struktur. Mit der im Buch geschilderten Meldung beginnen. Die Richtung fehlt, die Geschwindigkeit beträgt 60 km/h. Die Frage lautet «Welche einzelne Angabe könntest du ändern, damit die Meldung passt?»

Die Person wählt «keine Angabe» oder «Nord» und 0 oder 60 km/h. Nord steht stellvertretend für jede definierte Richtung. Direkt unter den Eingaben stehen die beiden Teile der Originalformel. Die jeweils zutreffende Zeile ergibt sich aus den Eingaben.

| Richtung | km/h | `DEFINED (Windrichtung)` | `Windgeschwindigkeit > 0` | Gleichheit |
|---|---:|---|---|---|
| fehlt | 60 | falsch | wahr | verletzt |
| Nord | 60 | wahr | wahr | erfüllt |
| fehlt | 0 | falsch | falsch | erfüllt |
| Nord | 0 | wahr | falsch | verletzt |

Die zentrale Entdeckung ist, dass auch zwei falsche Teilaussagen die Gleichheit erfüllen. Beide Reparaturen des Startfalls anerkennen. Das Ergebnis heisst «Bedingung erfüllt» oder «Bedingung verletzt». Keine Meldung zur Gültigkeit des gesamten Objekts.

**Umsetzung.** Den Ausdruck als lesbare Formel mit zwei Wahrheitswerten darstellen. Die beiden Vergleiche direkt auf den vier vorgegebenen Kombinationen auswerten. Die Tabelle dient als unabhängige Testerwartung. Bei Änderungen an der Buchformel den Abgleich im Build fehlschlagen lassen. Keine allgemeine Ausdruckssprache, kein Compilerstart, keine XTF-Erzeugung.

**Redaktioneller Prüfpunkt.** Die folgende Struktur `Windangabe` lässt mit `0 .. 200` auch eine vorhandene Richtung bei 0 km/h zu. Damit unterscheidet sie sich im vierten Fall von der Formel. Diese Beobachtung vor einer Gleichsetzung der beiden Varianten separat besprechen. P3 verändert weder Wertebereich noch Lehrtext. Auch [Befund 9d](P1-BEFUNDE.md) zur Trasseelinie bleibt ausserhalb dieses Versuchs.

## D · Integration und Abnahme

1. **Zuerst A vollständig bis zur Browserprobe umsetzen.** Im Handbuch die kleine Szene vorbereiten, im Lab-Paket ein separat ladbares Element anbieten und im Portal registrieren. Anhand dieser ersten Seite Lesefluss, Fokus und Bedienung prüfen. Erst danach das gemeinsame Erscheinungsbild für B und C übernehmen.
2. **B auf der vorhandenen Runtime aufbauen.** Die Projektion in interlis-web darstellen. Verhalten und Darstellung bei drei aufeinanderfolgenden Revisionen prüfen. Keine neue Compiler-API einführen, solange der technische Versuch keinen konkreten Bedarf zeigt.
3. **C als zweites leichtgewichtiges Element ergänzen.** Gemeinsame Gestaltung und Rücksetzfunktion mit A teilen. Die Fachlogik bleibt pro Versuch getrennt. Eigene Einstiege verhindern, dass A oder C den Editor oder die Runtime anfordern.
4. **Gemeinsam prüfen.** Das Handbuch ist eine einzige HTML-Seite. Auf einer frischen Seite zuerst A und C öffnen, dann B und 4.2. Bis B keine WASM-Anfrage, danach höchstens ein aktiver Compiler-Worker im Normalbetrieb. Keine Abhängigkeit von der Aktivierungsreihenfolge. Mit Tastatur und bei 390 und 1200 Pixeln prüfen. Jede Rückmeldung ist ohne Farbe verständlich. Bei abgeschaltetem JavaScript, blockiertem WASM und in PDF und DOCX bleibt das Buch lesbar. Die fünf Übungen auf den Lernseiten und die 2.3-Fassung bleiben unverändert nutzbar.
5. **Freigabe vorbereiten.** Änderungen pro Pilot und Repository nachvollziehbar committen. Erst nach der gemeinsamen Prüfung das Archiv und die Sperrdateien beider Websites aktualisieren. Den externen Paketbezug und die CI aus P2.1 vor einem Deployment verifizieren. Für die lokale Entwicklung genügt der dokumentierte [Vorschauablauf](../README.md).

Thoth braucht für diese drei Versuche keine fachlichen Erweiterungen. Vorgeschlagen sind `interlis-cardinality` und `interlis-wind` als zusätzliche Elemente im Lab-Paket. Der Portal-Build muss die Einstiege mit ihren jeweiligen Abhängigkeiten und Versionen berücksichtigen. Die gemeinsame Registrierung bleibt Aufgabe der Website.

**Entscheid vor dem Ausbau.** Eine mit der Implementierung nicht vertraute Person soll die drei Fragen nach der Benutzung erklären können. Wo das misslingt, zuerst Frage, Darstellung und Rückmeldung überarbeiten. Ein vollständiger Datentransfer mit Validator gehört zu P4. Fortschrittsverwaltung und ein kapitelübergreifender Lernpfad bleiben P5 vorbehalten.
