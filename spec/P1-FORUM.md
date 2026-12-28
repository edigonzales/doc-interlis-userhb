# P1 · Fragen an das INTERLIS-Forum

Entwürfe vom 13. Dezember 2026 mit Diskussionsstand vom 28. Dezember 2026. Die verlinkten Beiträge können im Wortlaut von den Entwürfen abweichen. Die Antworten sind persönliche Einschätzungen. Die Nummern entsprechen den [Befunden](P1-BEFUNDE.md). Die Ausschnitte zeigen die entscheidenden Zeilen. Vollständige Varianten und Werkzeugstände stehen im [Compilervergleich](tests/README.md). Es wurde kein Beitrag automatisch veröffentlicht.

## 2 und 3 · Wann sind benannte Koordinatenwertebereiche kompatibel?

Beim Überarbeiten des INTERLIS-Benutzerhandbuchs bin ich auf zwei verwandte Fälle gestossen. Die nationale Bergbahn erfasst die Lage in 2D, die lokale zusätzlich mit Höhe.

```ili
DOMAIN
  Koord2 = COORD 0 .. 100, 0 .. 100;
  Koord3 = COORD 0 .. 100, 0 .. 100, 0 .. 100;

FUNCTION Transform (P: Koord2): Koord3;
```

In der Basisklasse steht `Lage: Koord2;`, in der Unterklasse `Lage (EXTENDED): Koord3;`. Für beide Compiler reicht selbst bei identischen 2D-Achsen eine unabhängige Domain nicht aus. Ist nach §3.6.1 zwingend ein explizites EXTENDS nötig?

[§3.8.8](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=56) erlaubt zusätzliche Achsen. Mit `Koord3 EXTENDS Koord2` akzeptiert interlis-java die Attributerweiterung. ili2c 5.6.9 scheitert an der dritten Dimension.

Eine zweite Probe übergibt unabhängig von der Klassenvererbung eine Koord3 an `Transform(Lage)`. interlis-java lehnt dies auch bei expliziter Domain-Vererbung ab. Genügt eine gültige Spezialisierung für die Argumentkompatibilität nach §§3.13–14? Wie soll die Funktion die zusätzliche Achse behandeln?

[Attributerweiterung](https://interlis.discourse.group/t/typkompatibilitaet-bei-der-erweiterung-von-attributen/535) bisher ohne Antwort. Bei [Funktionsargumenten](https://interlis.discourse.group/t/typkompatibilitaet-bei-funktionsargumenten/536/2) hält Peter Staub es für denkbar, dass die zusätzliche Achse ignoriert wird. Auch die Richtung der Vererbung stellt er zur Diskussion. **Beschluss** · offen

## 4 · Wie vergleicht INTERLIS eine 2D- mit einer 3D-Koordinate?

Eine Bahn hat ein zweidimensionales Trassee und dreidimensionale Stationslagen. In einer INSPECTION wird der Anfangspunkt geprüft.

```ili
Trassee -> Segments[FIRST] -> SegmentEndPoint == PARENT -> LageTalstation
```

[§3.13](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=81) erlaubt Gleichheit ganzer Koordinaten. ili2c 5.6.9 akzeptiert die Probe mit unabhängigen Domains, interlis-java lehnt sie ab. Beide akzeptieren gleiche Dimensionen.

Ist `(10, 20) == (10, 20, 30)` als Vergleich zulässig? Falls ja, ist er wahr, falsch oder undefiniert? Spielt eine Domain-Vererbung eine Rolle? Falls nur die Lage interessieren soll, muss man beide Achsen explizit vergleichen? Mich interessiert insbesondere die erwartete Auswertung im Validator.

[Peter Staub](https://interlis.discourse.group/t/gleichheit-von-koordinaten-unterschiedlicher-dimension/537/2) vermutet, dass der Vergleich unzulässig ist. **Beschluss** · offen

## 5a · Darf eine einzelne Klasse mit bestehenden Beziehungen in einem anderen Thema erweitert werden?

NatTour.Billette.Tarifbereich ist mit Billettart und über die Assoziation Gueltigkeit mit Bergbahn verbunden. Im lokalen Modell wird eine geografisch begrenzte Variante eingeführt.

```ili
TOPIC IhBBergbahnen EXTENDS NatTour.Bergbahnen =
  CLASS TarifbereichInGegend EXTENDS NatTour.Billette.Tarifbereich =
    Gegend: Gebiet;
  END TarifbereichInGegend;
END IhBBergbahnen;
```

Das lokale Thema erbt Bergbahnen. Die Klasse Tarifbereich stammt aus Billette. Nach [§3.5.3](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=37) würde ich erwarten, dass man Billette mitvererben muss. interlis-java verlangt dies, ili2c 5.6.9 akzeptiert den Ausschnitt im Testmodell.

Gilt das Verbot bereits bei jeder beteiligten Beziehung oder hängt es von den Beziehungszugängen der Basisklasse ab? Muss die Erweiterung hier in ein eigenes Thema `IhBBillette EXTENDS NatTour.Billette`?

Für diesen Entwurf ist noch keine Diskussion zugeordnet. **Beschluss** · offen

## 5b · Muss EXTERNAL bei einer Rollenverfeinerung wiederholt werden?

Eine abstrakte Assoziation in NatTour.Billette verweist auf eine Bahn in NatTour.Bergbahnen.

```ili
Bergbahn (EXTERNAL) -- {*} NatTour.Bergbahnen.Bergbahn;
```

Die abgeleitete Assoziation liegt in einem Thema, das NatTour.Bergbahnen erweitert. Die Zielklasse ist dort unter dem Namen Bergbahn verfügbar.

```ili
Bergbahn (EXTENDED) -- Bergbahn := BiG -> Bb;
```

[§3.7](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=45) fixiert den Beziehungszugang in der Basisdefinition. Bleibt EXTERNAL beim Weglassen implizit erhalten? Muss ich `(EXTENDED, EXTERNAL)` schreiben, auch wenn die Klasse im erweiterten Thema verfügbar ist?

ili2c 5.6.9 akzeptiert hier beide Schreibweisen. Bei interlis-java verschwindet mit EXTERNAL die Rollendiagnose, eine separate Klassenvererbungsdiagnose bleibt. Beim Wechsel in ein Thema, das Billette erweitert und von Bergbahnen abhängt, verlangen beide Compiler EXTERNAL für das externe Ziel.

[Peter Staub](https://interlis.discourse.group/t/vererbung-der-eigenschaft-external/538/2) geht von der Übernahme der Eigenschaft aus. Sein Verweis auf §3.7.1 betrifft die unverändert übernommene Rolle. Im Beispiel wird die Rolle explizit verfeinert. **Beschluss** · offen

## 6 · Darf ein NUMERIC-Funktionsergebnis einem konkreten Attribut zugewiesen werden?

Das Benutzerhandbuch verwendet eine allgemeine Multiplikationsfunktion. In dieser verkleinerten Probe passt jedes mögliche Produkt in den Zielbereich.

```ili
FUNCTION Multiply (A: NUMERIC; B: NUMERIC): NUMERIC;

CLASS Verkauf =
  Anzahl: 1 .. 100;
  Preis: 0.00 .. 999.99 [Taler];
  Betrag: 0.00 .. 99999.99 [Taler] := Multiply(Anzahl, Preis);
END Verkauf;
```

In [eCH-0031 V2.0, §2.6.1, S. 35](https://www.ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_NUL_2017-10-27_eCH-0031_V2.0_INTERLIS_2-Referenzhandbuch.pdf#page=35) verlangt die Erläuterung einen gleichen oder spezialisierten Wertebereich. In [V2.1.0, §3.6.1, S. 39](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=39) endet der Satz nach der Forderung der Zuweisungskompatibilität. Die [HTML-Fassung](https://geostandards-ch.github.io/doc_refhb24/) enthält die ältere Präzisierung weiterhin.

NUMERIC bleibt nach §3.8.5 abstrakt. Die neuen Funktionen length und surface liefern laut §3.14 NUMERIC. [Anhang Q](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=239) nennt abgeleitete Attribute als Einsatzzweck. Bereits V2.0 berücksichtigt bei convertUnit die Einheit des Ziels.

interlis-java lehnt die Zuweisungen mit Multiply, len, length und surface ab. Die Umrechnung Meter in Kilometer gelingt. ili2c 5.6.9 akzeptiert Multiply und len, kennt length und surface aber nicht.

War die Kürzung beabsichtigt? Welche Prüfungen zu Wertebereich und Einheit gehören in den Compiler, welche in die Laufzeitprüfung? Gilt für selbst definierte Funktionen dieselbe Regel wie für die Standardfunktionen?

[Peter Staub](https://interlis.discourse.group/t/zuweisungskompatibilitaet-abstrakter-numerischer-funktionsergebnisse/539/2) liest beide Fassungen gleich und hält die Zuweisung bei kompatiblen Faktoren für möglich. Welche Genauigkeit der Compiler prüfen soll, bleibt offen. **Beschluss** · offen

## 8d · Impliziert CONTINUOUS SUBDIVISION die Eigenschaft CIRCULAR?

Nachfrage zur [bestehenden Diskussion](https://interlis.discourse.group/t/continuous-subdivision-ohne-circular/512/4). Bei einer Rennzeit sind die ganzen Minuten fortlaufend, der Sekundenanteil beginnt bei der nächsten Minute wieder bei null.

```ili
Minuten: 0 .. 9999 [min];
CONTINUOUS SUBDIVISION Sekunden: 0.00 .. 59.99 [s];
```

[§3.8.5](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=52) verlangt Zirkularität. §3.8.7 schreibt das Schlüsselwort bei den Minuten ausdrücklich hin. Im Beispiel HMDiffWithinDay aus dem nichtnormativen [Anhang I](https://www.interlis.ch/download/interlis2/STAN_d_DEF_2024-04-24_eCH-0031_V2.1.0_INTERLIS_2-Referenzhandbuch.pdf#page=172) und in [Time.ili](https://models.interlis.ch/refhb24/Time.ili) steht es nur bei Hours. ili2c 5.6.9 akzeptiert die Rennzeit, interlis-java verlangt CIRCULAR bei Sekunden.

Bezieht sich die Forderung auf Sekunden oder auf das Vorgängerattribut Minuten? Falls Sekunden gemeint sind, soll der Compiler die Eigenschaft bei CONTINUOUS SUBDIVISION implizit setzen? Könnte die nächste Fassung diesen Punkt ausdrücklich regeln?

**Antwort** · Sepp Dorfschmid regt eine Präzisierung zur impliziten Zirkularität an. **Beschluss** · offen
