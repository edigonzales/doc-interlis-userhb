# P1 · Befunde und Entscheidungen

Stand 28. Dezember 2026 nach P1.1 (`756d192`). Ausgangspunkt der Untersuchungen war `0ce5fcb`. Die Nummern bleiben für Diskussionen stabil. **Empfohlen** bedeutet, dass die Änderung noch zur Entscheidung steht. **Offen** kennzeichnet ungeklärte Auslegungen oder Varianten. **Erledigt** gilt nur für den bezeichneten Teil. Dieser Bericht erteilt keine technische Gesamtfreigabe.

Die Kapitelnummern der Norm beziehen sich auf [eCH-0031 V2.1.0, deutsche PDF-Fassung](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf). Die [Prüfmatrix](tests/README.md) enthält die Diagnosen von interlis-java ed7a729 und ili2c 5.6.9 für 2.3 und 2.4. Ein erfolgreicher Compilerlauf belegt weder die Auswertung eines Ausdrucks noch die Normkonformität. Die [Forumsdiskussionen und Entwürfe](P1-FORUM.md) dokumentieren den Stand der Auslegungsfragen.

**Entscheidung zu P1.1** · Korrigiert sind 1, 8a–c, 8e, der Zeichenfehler in 9a, 9b, 10, 12a–c und 14d. Die übrigen offenen Fragen bleiben für eine spätere Entscheidung stehen. Getestet mit Java 25, interlis-compiler `9b96c4ee`, ili2c 5.6.9 und ilivalidator 1.15.0. Der eigene Compiler meldet im Verbund acht Fehler in IlisTour (2–5b) und einen in NatTour (6). ili2c akzeptiert NatTour und beanstandet beide Stationsattribute in IlisTour (2). Die [Prüfmatrix](tests/README.md) ist unabhängig von der Gesamtprüfung.

## 1 · Pflicht bei der Attributerweiterung

**Erledigt.** [Ahland](../examples/models24/Ahland.ili#L48) verlangt `Dauer: MANDATORY (Tag, Woche, Monat, Jahr);`. In [NatTour](../examples/models24/NatTour.ili#L100) machte `Dauer (EXTENDED): (Saison);` die Angabe optional. Beide Compiler beanstanden die gelockerte Kardinalität (§3.6.1). Mit `Dauer (EXTENDED): MANDATORY (Saison);` bestehen beide Proben. Die Saison ergänzt weiterhin die vorhandene Aufzählung.

## 2 · Zwei benannte Koordinatenwertebereiche

**Normfrage offen.** [Ahland](../examples/models24/Ahland.ili#L36) definiert LandesKoord und LandesKoord3 unabhängig. [NatTour](../examples/models24/NatTour.ili#L57) verwendet 2D, [IlisTour](../examples/models24/IlisTour.ili#L50) verfeinert beide Attribute wie folgt.

```ili
LageTalstation (EXTENDED): Ahland.LandesKoord3;
```

Beide Compiler verlangen eine Domain-Vererbung, selbst bei identischen 2D-Achsen. §3.8.8 erlaubt das Hinzufügen einer Dimension. Mit `LandesKoord3 EXTENDS LandesKoord` akzeptiert interlis-java die Erweiterung, ili2c beanstandet die dritte Achse. Vor einer Änderung klären, ob §3.6.1 eine explizite Typbeziehung verlangt. Die nationale 2D- und lokale 3D-Erfassung sollen erhalten bleiben.

## 3 · Typ des Funktionsarguments

**Normfrage offen.** [AhlandToWGS84](../examples/models24/IlisTour.ili#L35) erwartet `Ah: Ahland.LandesKoord`. [Der Aufruf](../examples/models24/IlisTour.ili#L52) übergibt mit `AhlandToWGS84(LageTalstation)` eine 3D-Lage. §§3.8, 3.8.8, 3.13 und 3.14 sprechen für die Kompatibilität einer gültigen Spezialisierung. Die genaue Behandlung der zusätzlichen Achse bleibt zu klären.

interlis-java lehnt 3D auch mit EXTENDS ab. ili2c akzeptiert unabhängige 3D-Argumente und sogar TEXT. Bei EXTENDS scheitert dort bereits die Domain. Signatur beibehalten, bis das Substitutionsverhalten geklärt ist. Fachlich separat festlegen, woher bei einem reinen 2D-Eingang die Höhe des WGS84-Ergebnisses kommt.

## 4 · Stationslage und Trassee-Endpunkt

**Normfrage offen.** [Die Linie](../examples/models24/IlisTour.ili#L28) hat 2D-Stützpunkte. Die [Inspektion](../examples/models24/IlisTour.ili#L65) prüft unter anderem `Trassee -> Segments[FIRST] -> SegmentEndPoint == PARENT -> LageTalstation`. §3.13 erlaubt Gleichheit ganzer Koordinaten. Die Bedeutung von (7931.11, 13171.23) gegenüber (7931.11, 13171.23, 1771.34) bleibt offen.

ili2c akzeptiert den Vergleich, interlis-java lehnt ihn auch bei erweiterter Domain ab. Gleiche Dimensionen funktionieren bei beiden. Ein expliziter Achsenvergleich funktioniert in interlis-java, bei ili2c tritt ein interner Typfehler auf. Eine 3D-Linie würde Höhen an allen Stützpunkten verlangen. Ein X/Y-Vergleich würde nur die Lage prüfen. Vor der Wahl die gewünschte Aussage und das Laufzeitverhalten klären. Die [technische Prüfung](../scripts/check-ponylift-trassee.py) vergleicht nur X/Y.

## 5 · Tarifbereiche und abgeleitete Gültigkeit

### 5a · Klassenvererbung über Themen hinweg

**Normauslegung prüfen.** [IhBBergbahnen](../examples/models24/IlisTour.ili#L39) erweitert NatTour.Bergbahnen, aber [TarifbereichInGegend](../examples/models24/IlisTour.ili#L77) erweitert `NatTour.Billette.Tarifbereich`. Die [Basisklasse](../examples/models24/NatTour.ili#L126) nimmt an zwei Beziehungen teil. §3.5.3 schränkt die isolierte Vererbung solcher Klassen ein. interlis-java beanstandet sie, ili2c akzeptiert sie. Eine Verschiebung in `IhBBillette EXTENDS NatTour.Billette` ist technisch möglich, ändert aber die Themenstruktur. Die automatische Zuordnung über die Stationslagen soll erhalten bleiben.

### 5b · Vererbung von EXTERNAL

**Normfrage offen.** [Die Basisrolle](../examples/models24/NatTour.ili#L132) trägt EXTERNAL. Die [abgeleitete Beziehung](../examples/models24/IlisTour.ili#L100) verwendet `Bergbahn (EXTENDED) -- Bergbahn := BiG -> Bb;`. §3.7 verlangt die Beibehaltung der Eigenschaft. Muss sie wiederholt werden? Im geerbten Bahnthema akzeptiert ili2c beide Schreibweisen. Bei interlis-java beseitigt `(EXTENDED, EXTERNAL)` nur die Rollendiagnose. 5a bleibt. In der Variante mit Billettthema, qualifiziertem Ziel und `DEPENDS ON NatTour.Bergbahnen` verlangen beide die explizite Kennzeichnung. Die Sicht und ihre fachliche Herleitung bleiben erhalten.

## 6 · NUMERIC als Funktionsergebnis

**Norm- und Compilerfrage offen.** [Multiply](../examples/models24/NatTour.ili#L9) liefert NUMERIC. [Verkauf](../examples/models24/NatTour.ili#L164) weist das Ergebnis einem konkreten Betrag zu.

```ili
Betrag: 0.00 .. 9999999.99 [Ahland.Taler] := Multiply(Anzahl, Billettart -> Preis);
```

§3.8.5 behandelt NUMERIC als abstrakt. §3.6.1 fordert Zuweisungskompatibilität. Die ältere Präzisierung fehlt im genehmigten PDF. §3.14 und Anhang Q nennen numerische Funktionen für Ableitungen. Siehe [Versionsvergleich und offene Frage](P1-FORUM.md).

interlis-java akzeptiert für Multiply erst einen passenden konkreten Ergebnistyp. Selbst NUMERIC mit Taler-Einheit genügt nicht. Auch len, length und surface scheitern bei konkreten Zielattributen. convertUnit berücksichtigt dagegen die Zieleinheit. ili2c akzeptiert Multiply und len, kennt die beiden Geometriefunktionen nicht und akzeptiert sogar die Gegenprobe Meter in Sekunden. Die Prüfdaten für Multiply sind absichtlich klein genug. Im Original sind zusätzlich 999999 × 9999.99 = 9999980000.01 möglich, deutlich über dem Zielmaximum. Diesen Laufzeitfall getrennt beurteilen. Bis zur Klärung die allgemeine Funktion erhalten.

## 7 · TIMESYSTEMS

**Im geprüften Compiler erledigt.** [Ahland](../examples/models24/Ahland.ili#L27) benutzt `REFSYSTEM BASKET TimeSystems ~ INTERLIS.TIMESYSTEMS` mit TIMEOFDAYSYS (Anhang A). Nach [Korrektur 42f09b1b](https://github.com/edigonzales/interlis-java/commit/42f09b1b) bestehen die Probe und Ahland mit beiden Werkzeugen. Die frühere Diagnose des Snapshots 43 ist überholt. Kein Handbucheingriff erforderlich.

## 8 · Rennzeiten

Die [beiden Strukturen](../docs/userhb_6_12.adoc#L96) und die [FORMAT-Grenzen](../docs/userhb_6_12.adoc#L122) werden einzeln geprüft. Das Rennen bleibt auf 30 Sekunden bis 3 Minuten 30 Sekunden begrenzt.

| Fall | Entscheidung | Beleg |
|---|---|---|
| 8a | Erledigt. Beide Beispiele verwenden `0 .. 9999` statt `0 .. 9999.99`. | §3.8.5 verlangt gleiche Präzision. Beide lehnen die Mischung ab. |
| 8b | Erledigt. `CONTINOUS` zu `CONTINUOUS` korrigiert. | §3.6.1, Syntaxfehler bei beiden. |
| 8c | Mit 8a erledigt. Ganze Minuten vor SUBDIVISION. | §3.6.1, interlis-java lehnt selbst `0.00 .. 9999.99` als Vorgänger ab, ili2c akzeptiert es. |
| 8d | Offen. Die implizite Zirkularität der Sekunden ist plausibel. Kein explizites CIRCULAR vorwegnehmen. | §§3.6.1 und 3.8.5, nichtnormativer Anhang I und [Forenbeitrag](https://interlis.discourse.group/t/continuous-subdivision-ohne-circular/512/4). interlis-java verlangt das Schlüsselwort, ili2c akzeptiert die Auslassung. |
| 8e | Erledigt. `"0:30.00" .. "3:30.00"` gibt die Grenzen in Hundertsteln an. | §3.8.6, interlis-java verlangt die Hundertstel, ili2c akzeptiert beides. |

## 9 · Konsistenzbedingungen

- **9a – Minuszeichen korrigiert, Zeitbezug offen.** [Zustandsmeldung](../docs/userhb_6_14.adoc#L9) setzt dreimal `ZeitpunktMEZ` voraus. Im [Gesamtmodell](../examples/models24/IlisTour.ili#L178) steht XMLDateTime. Der Zeitbezug wäre separat zu klären. In den drei Fragmenten und in [6.5](../docs/userhb_6_5.adoc#L17) sowie [6.10](../docs/userhb_6_10.adoc#L10) steht jetzt `-50` (§3.8.5). Beide Compiler akzeptieren alle sechs Ausschnitte mit Hilfsdefinitionen für die vorausgesetzten Typen, darunter `ZeitpunktMEZ = DATETIME;` für 6.14.
- **9b – Erledigt.** [Windangabe](../docs/userhb_6_14.adoc#L48) endet mit `END Windangabe;` statt `END Wind;`. Beide Compiler verlangen übereinstimmende Namen (§3.5.3).
- **9c – Kein Fehler im isolierten Beispiel.** [Trasseeverlauf REQUIRED IN](../docs/userhb_6_14.adoc#L181) prüft die Stützpunkte gegen Mast- und Stationslagen (§3.12). Mit passenden Koordinatentypen akzeptieren beide die ganze Linie.
- **9d – Im Handbuch mit R5.4 erledigt.** [Kapitel 6.14.5](../docs/userhb_6_14.adoc#L192) zeigt an der Pistenmeldung, wie die Windbedingung der Zustandsmeldung vererbt wird. Die [historischen Proben 09d](tests/run.py) bleiben erhalten. In der früheren Klasse fehlte für `Trassee` der Inspektionskontext. Auch `PARENT -> LageTalstation` allein genügte nicht. Mit einem 3D-Linientyp scheiterte die Klasse bei beiden Compilern, die Inspektionssicht bestand. Die offene Frage zur Gleichheit von 2D- und 3D-Koordinaten im vollständigen Modell bleibt unter Befund 4 bestehen.

## 10 · Verzeichnis der Billettarten

**Erledigt.** Nur im [losgelösten Ausgabemodell](../docs/userhb_6_17.adoc#L115) ersetzt `STRUCTURE Billettart` die bisherige `CLASS Billettart`. §3.6.4 schliesst Klassen als direkten Elementtyp von `BAG OF Billettart` aus. ili2c verlangt eine Struktur, interlis-java meldet einen unauflösbaren Namen. Die Struktur besteht bei beiden. Die ursprüngliche Klasse im Basismodell und die anschliessenden Sichten behalten ihren eigenen Kontext.

## 11 · Fahrzeit des Ponylifts

**R5.3 · Variante A umgesetzt.** Der Volltransfer in [4.3](../docs/userhb_4_3.adoc#L51), [8.2](../docs/userhb_8_2.adoc#L42) und im [XTF-Testdatensatz](../examples/xtf24/ilistal-ponylift.xtf#L47) enthält den Erfassungsfehler von 17 Minuten. Die Nachlieferung in [8.3](../docs/userhb_8_3.adoc#L5) korrigiert die Fahrzeit auf drei Minuten. [8.5](../docs/userhb_8_5.adoc#L6) verwendet den korrigierten Wert. Die Wartezeit beträgt weiterhin acht Minuten.

## 12 · Namen und Syntax

- **12a – Erledigt.** [NatTour](../examples/models24/NatTour.ili#L63) und [Abdruck](../docs/userhb_4_2.adoc#L185) verwenden jetzt `Luftseilbahn` wie in [6.2](../docs/userhb_6_2.adoc#L21). Beide Namen sind zulässig (§3.8.2). Die Korrektur ändert den Transferwert. Der Testdatensatz verwendet Skilift. Externe Daten mit `Lufseilbahn` benötigen beim Wechsel auf diesen Entwurf eine Umbenennung. Die 2.3-Fassung bleibt unverändert.
- **12b – Erledigt.** Im [Modellkopf](../docs/userhb_7_2.adoc#L29) steht die URI nach AT in Anführungszeichen. `END IlisTour.` schliesst das Modell ab (§3.5.1). Die Auslassung bleibt erhalten.
- **12c – Erledigt.** Bei [Division und ToCurrency](../docs/userhb_7_2.adoc#L39) trennt `;` die Parameter (§3.14). Kommas in Aufrufen bleiben erhalten. Beide Deklarationen bestehen gemeinsam im vervollständigten Modellkopf. Die isolierten Syntaxproben für 12b und Division scheitern bei beiden Compilern, die korrigierte Kontrolle besteht.

## 13 · Transferdarstellung

**13a und 13b im Handbuch erledigt.** Die [XML-Ausschnitte](../docs/userhb_4_3.adoc#L13) und [8.2](../docs/userhb_8_2.adoc#L12) verwenden den Modellnamen IlisTour und das Thema IhBBergbahnen. Die Zustandsmeldung steht in IhBAktuell und verweist über `Bahn ili:ref` auf den Ponylift (§4.3). Die ursprünglichen Varianten IliTour und Ilistour sowie die Verschachtelung unter der Bahn sind bereinigt.

**13c – Auslassungen beibehalten, Validierung offen.** Der [Testdatensatz](../examples/xtf24/ilistal-ponylift.xtf) ergänzt Betreiberin und 2D-Trassee. WGS84 der Bergstation, Betriebszeiten und Entscheide sind nicht überliefert. Die XML-Teilprüfung besteht. Nach der Korrektur von 1 scheitert ilivalidator bei 2 (IlisTour, Zeilen 50 und 51). Das betrifft auch den Negativtest mit ungültiger Bahnart.

## 14 · Identifikationen und Nachlieferung

- **14a – Präzisierung offen.** [8.2](../docs/userhb_8_2.adoc#L72) beschreibt das Präfixverfahren als allgemein gültig. Als Beispiel für STANDARDOID kennzeichnen. §3.8.9 kennt auch UUIDOID.
- **14b – Vom OID-Entscheid abhängig.** `xAHTOUIHB04231336` hat 17 Zeichen. Im FULL-Beispiel ist die Transfer-ID zulässig. Für STANDARDOID mit 16 Zeichen das führende x bei Objekt und Behälter sowie allen Referenzen konsistent behandeln (§4.3, Anhang F).
- **14c – Fachlich offen.** [8.3](../docs/userhb_8_3.adoc#L14) erläutert UPDATE. [8.4](../docs/userhb_8_4.adoc#L22) unterscheidet FULL und INITIAL. Im Modell fehlen stabile OID-Definitionen (§§3.5.2–3 und 4.2). Für eine ausführbare Nachlieferung die betroffenen Themen und externen Bezüge prüfen, etwa `BASKET OID AS INTERLIS.STANDARDOID;` und `OID AS INTERLIS.STANDARDOID;` festlegen und INITIAL sowie UPDATE mit denselben IDs testen. Das wäre eine Modellerweiterung.
- **14d – Erledigt.** [Verweis in 8.2](../docs/userhb_8_2.adoc#L75) von Anhang D (Zeichentabelle) auf Anhang F (Erweiterungsvorschlag zum OID-Aufbau) geändert und „Objektidentifikationen“ berichtigt.
