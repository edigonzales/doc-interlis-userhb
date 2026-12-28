# P2 · INTERLIS Lab im Lesefluss

## Umsetzung vom 28. Dezember 2026

Die [lokale Vorschau](../README.md) führt die beiden Experimente mit dem echten
WASM-Compiler aus. Der folgende Entwurf bleibt als Planungsstand erhalten.
Bei der Umsetzung haben sich diese Punkte konkretisiert.

- Die eingebundenen Kapitel verwenden das Attribut `thoth-lab` für die interaktive HTML-Ausgabe. Die Module werden nur auf Seiten mit Lab eingebunden. Die fünf freien Übungen verwenden das Makro in ihren einzelnen Quelldateien.
- [prepare-labs.py](../scripts/prepare-labs.py) packt die Varianten, den eindeutigen Ersetzungstext, die Anzeige und alle Quellen in je eine JSON-Datei. Das Portal braucht zur Laufzeit keinen Zugriff auf andere Repositories. Der Ausschnitt für Bergbahnen endet vor dem Topic Billette. Beide Rollenvarianten prüfen nur das Modell.
- Für das Pflichtfeld in Übung 2 fehlt in der getesteten Projektion eine eindeutige Typangabe zur Pflicht. Eine isolierte Unterklasse versucht deshalb, Name optional zu verfeinern. Nur die spezifische Ablehnung der Lockerung am eingefügten Attribut bestätigt das Lernziel. Der Entwurf der lernenden Person bleibt unverändert.
- Die Browserprobe in `interlis-lab-web-component/scripts/browser.cjs` prüft die Experimente, schnelle Wechsel, blockiertes WASM mit erneutem Versuch, die Lesefassung ohne JavaScript und die fünf Übungen mit je drei Eingaben. Sie lief lokal in Chromium gegen die gerenderten Seiten. PDF und DOCX wurden gebaut. Eine unabhängige redaktionelle Abnahme steht aus.

## Ursprünglicher Entwurf

Planungsstand 28. Dezember 2026, nach P1.1. Die [Bedienprobe](P2-Tramlinie.html) lässt sich lokal im Browser öffnen. Sie zeigt die drei vorab geprüften Fälle aus Kapitel 5.2. Die Anbindung an den Compiler gehört zur Umsetzung.

## Was die Leserinnen und Leser erleben sollen

In [Kapitel 5.2](../docs/userhb_5_2.adoc) stehen fünf Zeichen für den Namen einer Tramlinie zur Verfügung. Darf die Tramlinie auch 101 Zeichen erlauben, wenn die allgemeine Bahn nur 100 erlaubt?

Direkt nach [Abbildung 27](../docs/images/userhb_fig27.png) und vor der Auflösung erscheint «Ausprobieren». Beim Öffnen bleibt die Abbildung im Buch. Der Versuch zeigt die beiden betroffenen Deklarationen direkt untereinander. Eine einzige Zahl ist veränderbar. Ein Klick auf 5, 100 oder 101 genügt. Das Ergebnis erscheint direkt an der veränderten Zeile. Beim Schliessen bleibt die Leseposition erhalten.

| Wert | Rückmeldung nach dem Prüfen |
|---|---|
| 5 | Die Tramlinie schränkt den Namen ein. Jeder Name mit höchstens fünf Zeichen passt auch in die Bahn. |
| 100 | Die Grenze bleibt gleich. Auch das ist zulässig. |
| 101 | Ein Name mit 101 Zeichen würde zur Tramlinie passen, wäre für die Bahn aber zu lang. |

«Ganzes Modell» zeigt den ausführbaren Kontext auf Wunsch. Der Einstieg verwendet genau die Klassen Bahn und Tramlinie aus der Abbildung. Die Schwesterklasse Bergbahn gehört weiterhin zur Abbildung. Eine knappe Beschriftung macht die Auswahl sichtbar. Der anschliessende Lehrtext bleibt in allen Ausgaben unverändert lesbar.

### Zwei Formen genügen für P2

- **Experiment im Buch.** Eine Variable ändern, Folge sehen, zur Erklärung weiterlesen. Der ausgewählte Wert startet die Prüfung direkt. Der erste Versuch braucht weder Editor noch Musterlösung.
- **Freie Übung.** Eine Aufgabe, darunter der bearbeitbare Quelltext und «Prüfen». Beim ersten Fehler führt eine anklickbare Meldung zur Stelle. Weitere Diagnosen und die technische Originalmeldung sind aufklappbar. «Hinweis» gibt schrittweise Hilfe. «Lösung vergleichen» zeigt den eigenen Entwurf und die Musterlösung mit Unterschieden. Schliessen bewahrt den Entwurf. Ein Zurücksetzen lässt sich rückgängig machen.

Beide Formen verwenden die Buchtypografie, die verfügbare Textbreite und die Farben des Portals. Eine kurze Frage ersetzt die dauerhaft sichtbare Aufgabenleiste. Keine feste Editorhöhe für kurze Programme. Auf dem Handy folgt das Resultat unmittelbar auf den Eingabebereich. Tastaturbedienung, sichtbarer Fokus, lesbare Rückmeldungen ohne Farbe und eine ruhige Live-Region sind Teil der ersten Umsetzung. Tab muss den Editor verlassen können.

## Was wir schon wissen

Im lokalen Chromium 156 mit dem gebauten interlis-web `477cd34` (Compiler `e48ca64`) wurden die fünf Startstände und Lösungen aus `learn_interlis_guru/docs-src/labs` geprüft. Alle fünf Lösungen kompilieren. Drei Startstände kompilieren ebenfalls. Das heutige Lab zeigt vor allem die Compilerausgabe. Die bisherigen Textprüfungen würden sogar Deklarationen in TODO-Kommentaren finden.

| Übung | Start kompiliert | Zusätzlich nachweisen |
|---|---|---|
| 1 · Attribut | Ja | `Building.Name` ist ein Text mit höchstens 100 Zeichen. |
| 2 · Pflicht und Bereich | Ja | Name ist obligatorisch und auf 100 Zeichen begrenzt, Floors hat den Bereich 1 bis 60. |
| 3 · Domain und Aufzählung | Nein | Name verwendet die deklarierte Domain, Usage besitzt die drei geforderten Werte. |
| 4 · Fehlersuche | Nein | Die korrigierten Blöcke enthalten weiter die verlangte Klasse mit beiden Attributen. Löschen genügt nicht. |
| 5 · Beziehung | Ja | Ownership verbindet die richtigen Klassen mit den geforderten Rollen und Kardinalitäten. |

Jede freie Übung erhält zwei getrennte Aussagen, etwa «Modell gültig» und «Noch offen – der Name darf zurzeit fehlen». Eine technische Störung liefert keinen Lernentscheid. Die drei Tramlinienfälle oben und der Ausschnitt Bergbahnen mit den Standardmodellen wurden ebenfalls im Browser geprüft.

## Technischer Entwurf

**Eine statische Publikation mit lokaler Ausführung.** Der Browser lädt einen kleinen Einstieg nur auf Seiten mit Übungen. Erst beim Öffnen folgt das für die Übung nötige Paket. Der Editor wird nur bei freien Übungen geladen. Ein Worker pro Seite bedient getrennte Sitzungen über den vorhandenen `CompilerClient`. Alle Quellen, auch Units und CoordSys, werden explizit bereitgestellt. Die Übungen laufen lokal ohne Anmeldung. Bearbeitete Quelltexte bleiben im Browser.

**Eine Quelle pro Beispiel.** Im Handbuch liegen die Aufgaben unter `docs/labs/`, erreichbar innerhalb des Biblios-Quellverzeichnisses. Eigenständige Modelle sind lesbare ILI-Dateien. Einträge in AsciiDoc verweisen auf ein kleines Manifest, beispielsweise `interlis-lab::labs/tramlinie/lab.json[]`. Diese Schreibweise ist ein Vorschlag. Die alte Konfiguration entfällt. Statische Frage, Beispiel und Erklärung bleiben auch ohne JavaScript verfügbar. Bereits im Buch abgedruckte Inhalte werden nicht doppelt ausgegeben.

```json
{
  "id": "tramlinie",
  "mode": "experiment",
  "question": "Wie lang darf der Name der Tramlinie sein?",
  "entry": "Bahnen.ili",
  "control": {
    "target": "Bahnen.Netz.Tramlinie.Name",
    "property": "textLength",
    "choices": [5, 100, 101],
    "initial": 5
  }
}
```

Der Build prüft den Zielbereich auf eindeutige Zuordnung und den Ausgangswert. Er erzeugt die drei Varianten aus einer Quelle. Im Browser prüft der Compiler jeweils das gewählte Modell. Eine Erklärung zur unzulässigen Erweiterung erscheint nur bei der passenden Diagnose am Zielattribut. Bei Abweichungen zeigen wir das tatsächliche Ergebnis. Die Buchstabenfolge `TEXT*100` im Basistyp darf beim Umschalten nie verändert werden.

Für freie Übungen ersetzen `hints`, `solution` und deklarative `goals` das Feld `control`. Optional führt `sources` weitere ILI-Dateien auf. Pfade werden relativ zum Manifest aufgelöst und beim Build auf das Quellverzeichnis begrenzt. Keine ausführbaren Skripte im Manifest. Fehlende Dateien, doppelte IDs auf einer Seite und ungültige Optionen brechen den Build mit Fundstelle ab.

**Lernziele am kompilierten Stand prüfen.** Bei Erfolg die fachlichen Eigenschaften derselben Revision abfragen. Im untersuchten Browserpaket liefert die Diagrammprojektion Namen, Typanzeigen, Aufzählungswerte und Rollenkardinalitäten. Bei `MANDATORY TEXT*100` ist die Attributkardinalität dort jedoch leer. Die Abfrage `semanticProperties` auf dem Attribut zeigte keine Pflichtangabe. Vor Übung 2 mit einem Paar aus optionalem und obligatorischem Attribut die verfügbare API prüfen. Wo Felder fehlen, die typisierte Projektion in Compiler und Web gezielt ergänzen. Keine Suche nach Textfragmenten, kein Nachbau des Parsers. Bei fehlender Information «Lernziel nicht prüfbar» anzeigen. Leerraum, Kommentare und gleichwertige Kardinalitätsschreibweisen dürfen das Ergebnis nicht verfälschen.

**Laufzeit.** Änderungen entwerten alte Ergebnisse sofort. Nur Antworten zur aktuellen Revision anzeigen, nicht mehr benötigte Snapshots freigeben, Sitzungen beim Entfernen schliessen. Entwürfe beim Einklappen im Speicher erhalten. Bei fehlendem WASM, Ladefehler oder Worker-Abbruch bleibt der Buchinhalt sichtbar, mit Möglichkeit zum erneuten Versuch. Ohne JavaScript erscheinen keine funktionslosen Schaltflächen. Für PDF und DOCX bleibt eine vollständige statische Lesefassung.

## Umsetzung in überprüfbaren Schritten

1. **Tramlinie mit echtem Compiler.** In `interlis-lab-web-component` die Oberfläche neu aufbauen. TypeScript und ein eigenständiges Custom Element beibehalten. CheerpJ, JAR, alte Runner, Pflicht zur alten API und alte Lektionstypen entfallen. Paket, Entwicklungsanleitung, Tests und bisherige Kompatibilitätsvorgabe in AGENTS.md gemeinsam auf die neue Hauptversion ausrichten. In einer kleinen Testseite den echten Worker aus `interlis-web` verwenden. 5 und 100 bestehen, 101 scheitert aus dem richtigen Grund. Eine schnelle Folge 101 → 5 darf keine alte Fehlermeldung hinterlassen.
2. **Im echten Buch erproben.** In `thoth` das Asset-Paket mit gepinnter Version und lokalem Buildpfad integrieren. Gradle kopiert die benötigten Module einschliesslich Worker, WASM, Runtime und Lizenzen. Makro, HTML-Ausgabe, Fallback und die bisherige JAR-Verteilung gemeinsam umstellen. Geteilte Verwendung in Biblios und Blog berücksichtigen. Lokale Vorschau über `docs_interlis_guru` mit `ili24` unter dem tatsächlichen Unterpfad prüfen. Die unveränderte Fassung `ili23` lädt keine Lab-Assets. Vor der Ausweitung Lesefluss und Bedienung an diesem Beispiel beurteilen.
3. **Freie Übungen umsetzen.** CodeMirror erst beim Öffnen laden. Die fünf Aufgaben in `learn_interlis_guru` anhand ihrer Lernziele neu schreiben. Die bisherigen Skripte setzen einen übergeordneten Thoth-Checkout voraus. Build und Vorschau auf den tatsächlichen eigenständigen Checkout ausrichten. Jede Aufgabe mit Start, Lösung und einer plausiblen falschen Antwort im Browser prüfen. Insbesondere ein gültiges Modell mit fehlendem Pflichtfeld und ein auskommentiertes Ziel testen.
4. **Ilistal mit mehreren Quellen.** Aus [NatTour](../examples/models24/NatTour.ili) beim Vorbereiten der Übung den unveränderten Anfang bis einschliesslich `END Bergbahnen;` übernehmen und durch `END NatTour.` schliessen. Vorbereiten im Handbuch-Repository, damit Biblios keine Dateien ausserhalb von `docs/` lesen muss. Eindeutigkeit der Abschnittsgrenze und Gleichstand des erzeugten Ausschnitts mit dem Original prüfen. [Ahland](../examples/models24/Ahland.ili), Units und CoordSys mitliefern. Das Beispiel explizit als Ausschnitt kennzeichnen. Beide Betreiberinnen-Varianten `{1}` und `{1..2}` kompilieren. Die Prüfung konkreter Daten folgt später.

## Abnahme und Grenze zu P3

- Den Pilot im gerenderten Kapitel auf Desktop und Mobilgerät bedienen, auch mit Tastatur und bei 200 Prozent Zoom. Erneut öffnen, zwei Übungen auf einer Seite ausprobieren und Fehler gezielt beheben.
- Im Netzwerkprotokoll prüfen, dass vor der ersten Aktivierung kein Compiler geladen wird. Ohne JavaScript, mit blockiertem WASM und in PDF und DOCX bleiben Abbildung, Lehrbeispiel und Kernaussage verständlich. Im realen Portal müssen Ressourcentypen und relative Pfade stimmen.
- Eine kurze unabhängige Durchsicht von Lernziel, Darstellung und Integration vor der Übernahme. Die Gesamtprüfung von NatTour und IlisTour bleibt getrennt sichtbar.
- P3 ergänzt den grafischen Betreiberinnenversuch in 2.2, vertieft die Vererbung in 5 und erprobt Wind und Konsistenzbedingungen in 6.14. Modellprüfung und Datenvalidierung werden getrennt ausgewiesen. Der XTF-Durchlauf und ein kapitelübergreifender Lernpfad bleiben P4 und P5 vorbehalten.
