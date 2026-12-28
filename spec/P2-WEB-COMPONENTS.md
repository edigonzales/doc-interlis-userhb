# P2.1 · Web Components in Thoth und gemeinsame INTERLIS-Laufzeit

Planungsgrundlage ist der [P2-Stand](P2-LAB.md) mit Handbuch d2b03f0, Lab d4cac8e, Thoth 3bbdd92 und Lernseiten 7da9478. Die folgenden Schnittstellen sind Vorschläge. Die Umstellung erfolgt vor dem Ausbau der Pilotkapitel.

## Umsetzung und Prüfstand

Die Schritte A bis D sind lokal umgesetzt. Für E erzeugt das Portal ein
prüfsummengesichertes Archiv. Die beiden Websites verwenden dieselbe
`components.lock.json`. Der Bezug aus einer öffentlichen Paketablage und
ein unabhängiges Review stehen aus.

* Das Portal erzeugt `web-components.yml` mit `root` und `elements` auf oberster
  Ebene. Modulpfade enthalten einen Fingerabdruck der Browserdateien.
* Lab 2.0.0 und Diagramm 1.0.0 importieren bei Bedarf dieselbe Dienst-URL.
  Der Dienst 1.0.0 nutzt das Compilerprotokoll 3.1. Jede Prüfung öffnet
  eine eigene, kurzlebige Sitzung. Abbruch verwirft laufende Ergebnisse.
  Das Diagramm liest die Datei Bahnen.ili aus dem Handbuch.
* Die isolierte Browserprobe in `interlis-web/components/browser.cjs`
  zählt Worker und Initialisierungen, prüft gleichnamige Quellen, Abbruch,
  Entfernen und Wiederherstellung. Die Lab-Probe in `scripts/browser.cjs`
  prüft die beiden Experimente und fünf Übungen mit dem echten Compiler.
* Lokal geprüft wurden die Portal- und Lernseiten, ein frischer Aufbau
  mit dem Archiv, Änderungen an Aufgabe und Modul im Serve-Modus,
  HTML, PDF, DOCX, Katalog 2 und die Rückkehr zum bisherigen Tramlinienbeispiel.
  Die ursprüngliche Planung folgt zur Einordnung.

## Ziel und Zuständigkeiten

Eine Redaktion kann eine neue Komponente einbinden, ohne Thoth zu kompilieren oder zu veröffentlichen. Auf derselben Buchseite können zwei Labs und ein Diagramm jeweils unabhängig arbeiten. Die erste Compileranfrage startet einen Worker. Ein reines Anzeigeelement benötigt keinen Compiler.

| Eigentümer | Verantwortung |
|---|---|
| Thoth Core | Registrierte Elemente erkennen, sichere Pfade und Ausgabedateien prüfen, Module je Seite bestimmen |
| Biblios, Biblios Server und Blog | Dateien publizieren, relative URLs und Modulskripte erzeugen, statische Lesefassung erhalten |
| Portal bzw. publizierende Website | Vertrauenswürdige Pakete und exakte Versionen auswählen, gemeinsam ausliefern |
| interlis-lab-web-component | Aufgabenformat, inhaltliche Prüfung, Editor, Bedienung und Rückmeldungen |
| interlis-web | Browserpaket, Client, Worker, Sitzungen, Abbruch und Wiederanlauf |
| Handbuch und Lernseiten | Lehrtext, ILI-Quellen, Aufgaben, Beispiele und statische Alternativen |

Thoth enthält anschliessend keine Abhängigkeit von einem konkreten Komponentenpaket. Ein Build ohne Registrierungen funktioniert offline mit den vorhandenen Thoth-Abhängigkeiten. Das Biblios-JAR allein enthält künftig keine INTERLIS-Laufzeit mehr. Eine fertig publizierte Site bleibt vollständig statisch und benötigt keinen Paketdienst.

## 1. Vertrag für die Publikation

Die Website liefert eine lokale Datei mit der Registrierung. Sie wird neben der Website-Konfiguration aufgelöst. Die Namen im Beispiel sind frei gewählt. Der Eintrag für das Diagramm dient als Test für einen zweiten Verbraucher.

```yaml
web_components:
  root: ./build/web-components
  elements:
    interlis-lab:
      module: lab/register.js
      files: [src]
      assets: [lab, runtime]
    interlis-diagram:
      module: diagram/register.js
      files: [src]
      assets: [diagram, runtime]
    book-toggle:
      module: toggle/register.js
      assets: [toggle]
```

- Die Website bereitet das Verzeichnis vor dem Publizieren vor. Ein gemeinsames kleines Build-Werkzeug für die INTERLIS-Websites prüft Versionen und Integrität, kopiert die vollständigen Distributionsverzeichnisse einschliesslich Lizenzen und erzeugt die Registrierungsmodule. Es lebt zunächst beim INTERLIS-Portal als wiederverwendbarer Build-Schritt. Das Lab publiziert sein eigenes Paket ohne WASM. Kein npm-Aufruf im Java-Renderer.
- Reproduzierbare Builds verwenden eine eingecheckte Liste exakter Paketversionen und Prüfsummen. Lokale Builds erlauben explizite Verzeichnisse für Lab und interlis-web. Keine automatische Auswahl aufgrund zufälliger Nachbarverzeichnisse. Zunächst das vorhandene Browserpaket aus einem festgelegten Build verwenden. Vor der ersten Veröffentlichung einen dauerhaften Paketbezug für interlis-web bereitstellen.
- Thoth kopiert die Vereinigung der tatsächlich benötigten Verzeichnisse einmal je Ausgabe unter `site-assets/components/` bzw. dem Asset-Pfad des Blogs. Verzeichnisstruktur und relative Imports bleiben erhalten. Auch dynamische Module, Worker und Lizenzen gehören zum Paket. Pro Seite nur die unterschiedlichen Einstiegsmodule der dort verwendeten Elemente einbinden. Eine 2.3-Seite lädt auch dann nichts davon, wenn dieselbe Website 2.4 enthält.
- Nur die Website darf ausführbare Module registrieren. Fremde Buchquellen liefern Inhalte. Keine Modul-URLs aus dem Lehrtext, keine Ausführung fremder Build-Skripte durch Thoth. Ressourcengrenzen nach Normalisierung und Auflösung von Symlinks prüfen. Absolute Pfade, Ausbrüche, fehlende Dateien, widersprüchliche Registrierungen und Zielkollisionen mit Fundstelle ablehnen. Gleiche Quell- und Zieldateien deduplizieren.
- Die unter `files` deklarierten Attribute enthalten lokale Inhaltsdateien relativ zur einbindenden Quelldatei. Bei verschachtelten Includes den ursprünglichen Basisordner bewahren. Die Begrenzung ist das jeweilige Inhaltsverzeichnis. Thoth behandelt die Dateien als undurchsichtige Ressourcen. In JSON verschachtelte Verweise muss der Paketautor bündeln. Bei gleicher Zieldatei aus verschiedenen Quellen Kollision melden.
- Entwicklungsserver, statischer Export und Publikationspakete müssen dieselben URLs auflösen. JavaScript und WASM mit passenden MIME-Typen ausliefern. In der Vorschau Änderungen an Registrierung, Distribution und referenzierten Inhalten berücksichtigen. Keine absoluten Rechnerpfade in der Ausgabe.

### AsciiDoc und statische Alternativen

```asciidoc
image::userhb_fig27.png[]

web-component::interlis-lab[src="labs/tramlinie/lab.json",label="Ausprobieren"]

Die präzisierte, verfeinerte Angabe muss mit der übernommenen verträglich sein.
```

Ein gemeinsames Asciidoctor-Blockmakro verarbeitet auch eingebundene Kapitel. In interaktivem HTML entsteht das registrierte Element mit maskierten Attributwerten. Nur zugelassene Dateneigenschaften durchreichen, Ereignisattribute und HTML-Injektion unterbinden. Der bestehende HTML-Baum bestimmt nach der Konvertierung die Modulliste, auch für direkt gesetzte registrierte Elemente. Unbekannte Makroziele ergeben einen Buildfehler. Gewöhnliches HTML bleibt unberührt.

Im statischen AST, in PDF und DOCX entfällt das Makro. Bei abgeschaltetem JavaScript bleibt der umgebende Buchtext einschliesslich Abbildung und Beispiel lesbar. Freie Übungen behalten eine statische Aufgabe mit Musterlösung. Bei Fehlern der Runtime zeigt die Komponente eine lokale Meldung und erhält den Entwurf.

### Ausbau der bisherigen Kopplung

In Thoth `gradle/interlis-lab.gradle`, die feste Assetliste, `validLabMode`, das alte Lab-Makro und die Felder `usesInterlisLab`, `interlisLabEnabled` sowie `interlisLabScriptHref` ablösen. Die pro Seite sortierte, eindeutige Liste relativer Modulpfade ersetzt das Flag. Dazu gehören DocPage, Post, Templates, ViewModel, PublicationCatalogWriter, PackageCatalog und PortalFrames sowie die eigenen Templates der Lernseiten. Bei inkompatiblem Katalogformat die Version erhöhen, alte Pakete mit klarem Hinweis auf Neubau abweisen und die bisherigen Artefakte für einen Rückwechsel behalten.

Das Lab stellt einen eigenen Prüfbefehl bereit. Er validiert alle Aufgaben im jeweiligen Inhaltsprojekt einschliesslich Pflichtfeldern, IDs pro Seite, erlaubten Varianten, Zielen, Quellen und Musterlösungen. Handbuch und Lernseiten führen ihn vor dem Website-Build aus. Der bestehende Abgleich mit den Originalmodellen bleibt im Handbuch. Neue Aufgabentypen dürfen keine Java-Änderung erfordern.

## 2. Eine Runtime pro Browserdokument und kompatiblem Paket

Heute teilt das Lab über eine Variable in `src/compiler.ts` einen Client zwischen seinen Instanzen. `scripts/wasm.mjs` kopiert den Compiler in das Lab. Ein Fehler im Prüfpfad kann den Client für alle beenden. Diese drei Aufgaben gehen an interlis-web bzw. die Paketvorbereitung.

**Vorschlag für die Verdrahtung.** Das erzeugte Registrierungsmodul verbindet die Komponente mit einem verzögert geladenen Dienst. Ein Diagramm erhält dieselbe Funktion über denselben Modulpfad. Die Komponente importiert keine Kopie der Runtime und kennt keinen fest verdrahteten Portalpfad.

```js
// lab/register.js
import { registerLab } from './element.js'
const loadCompiler = () => import('../runtime/compiler-service.js')
registerLab({ loadCompiler })
```

Die kanonische URL des ES-Moduls sorgt innerhalb eines Dokuments für eine gemeinsame Modulinstanz. Darin koordiniert genau ein gespeichertes Start-Promise den ersten parallelen Zugriff. Versionierte Ausgabepfade oder ein gemeinsamer Build-Fingerabdruck verhindern gemischte Cache-Stände. Die Paketvorbereitung prüft die von allen Verbrauchern verlangte API und Protokollversion. Bei Konflikt bricht sie mit den beteiligten Paketen ab. Kein zweiter stillschweigend gestarteter Compiler. Andere Tabs, Frames und Seitenwechsel teilen keine laufende Instanz. Für P2.1 ist kein SharedWorker nötig.

**Sitzungen und Besitz.** Nur der Dienst darf den CompilerClient neu starten oder beenden. Die Komponenten erhalten eine begrenzte Sitzung mit Methoden für Quellen, Kompilierung, Abfragen und Diagramme. Kurze Versuche verwenden einen Helfer mit garantiertem Aufräumen. Ein Editor kann eine Sitzung über mehrere Revisionen behalten.

```js
const service = await loadCompiler()
await service.withSession({ sources, signal }, async session => {
  const result = await session.compile({ roots })
  if (result.outcome === 'succeeded') {
    return session.diagram(result.schemaId)
  }
  return result
})
```

- Jede Instanz besitzt eigene Quellen und Revisionen. Zwei Übungen dürfen dieselbe Datei unterschiedlich definieren. Für ein synchrones Diagramm zum Editor kann später ein gemeinsamer Eigentümer beiden die Projektion derselben Revision geben. Eine geteilte Runtime teilt von sich aus keine Modelldaten.
- Anfragen pro Sitzung ordnen. Bei schnellen Änderungen nur den jüngsten ausstehenden Stand prüfen, laufende Arbeit soweit unterstützt abbrechen und überholte Antworten ignorieren. Der Worker arbeitet seriell. Warteschlange begrenzen und keine einzelne Übung dauerhaft bevorzugen.
- Bei Entfernen einer Komponente ihre Aufträge abbrechen, Snapshots freigeben und nur ihre Sitzung schliessen. Nach der letzten Sitzung zunächst den Worker für das Dokument warm halten. Bei endgültigem Verlassen aufräumen. Zurücknavigation aus dem Browsercache prüfen.
- Eine fachliche Ablehnung, ein ungültiges Ziel oder ein Fehler in einer UI-Funktion beendet keine fremde Sitzung. Bei fatalem Workerfehler koordiniert der Dienst genau einen Neustart, nutzt die vorhandene Wiederherstellung des Clients, aktualisiert die Sitzungsreferenzen und verwirft alte Snapshot-IDs. Laufende Prüfungen als unterbrochen markieren. Eine erneute Prüfung verwendet den letzten Entwurf. Ein gescheiterter Erststart darf keinen dauerhaft abgelehnten Promise hinterlassen.
- Erstes Ziel ist die Wiederverwendung des **Compiler**-Workers für Lab und Diagramm. Die lokale XTF-Probe verwendet ein eigenes WASM-Modul. Parser und Validator erst bei Bedarf als eigene Dienste derselben Distribution anbieten. Gemeinsamer Paketbezug garantiert weder einen gemeinsamen WASM-Speicher noch die Austauschbarkeit von Objekt-IDs verschiedener Module.

## 3. Reihenfolge und Abnahme

| Schritt | Änderung | Nachweis |
|---|---|---|
| A · Runtime zuerst | interlis-web führt den Dienst ein. Lab und eine kleine Diagrammprobe verwenden ihn auf einer isolierten Testseite. | Zwei gleichzeitig aktivierte Komponenten, genau ein Worker und eine WASM-Initialisierung. Unabhängige Modelle, Fehler und Abbruch getestet. |
| B · Lab entkoppeln | Registrierungsfunktion, externes Runtime-Paket, Aufgabenprüfung und eigenständiges HTML-Beispiel. | Das Lab-Paket enthält kein Compiler-WASM. Die bisherigen zwei Experimente und fünf Übungen bestehen die Browserprobe. |
| C · Thoth generisch machen | Gemeinsame Registrierung, Makro, Ressourcen, Templates und Serverkatalog. | Eine fachfremde Komponente läuft ohne Lab, Java-Änderung oder Compiler. Biblios, Server und Blog funktionieren unter Unterpfaden. |
| D · Websites umstellen | Paketvorbereitung in docs_interlis_guru und learn_interlis_guru, neue Makros in Handbuch und Übungen. | Vollständiges Portal, lokaler Serve-Modus, Änderungen ohne Commit, statische Ausgabe, PDF und DOCX. Keine Lab-Anfrage auf ili23. |
| E · Veröffentlichung vorbereiten | Versionen, Prüfsummen und Anleitungen fixieren, alten Buildpfad entfernen, unabhängige Durchsicht. | Sauberer Build ohne Geschwister-Checkouts aus veröffentlichten Paketen. Rückwechsel auf zusammengehörige bisherige Versionen erprobt. |

Für A die tatsächlichen Worker-Erzeugungen und Runtime-Starts zählen. Ein einzelner HTTP-Abruf kann durch den Browsercache mehrere Instanzen verdecken. Zusätzlich beide Komponenten mit identischer Source-ID, unterschiedlichem Modell, raschem Wechsel, Entfernen einer Instanz, absichtlich blockiertem WASM und Worker-Abbruch testen. Erst wenn die zweite Komponente ohne Änderung am Lab oder an Thoth funktioniert, ist die Trennung belegt.

Der erste Implementierungsauftrag umfasst A mit einer kleinen echten Diagrammprojektion. Eine fertige Diagrammoberfläche, allgemeine Plugin-Verwaltung, XTF-Validierung und ein neuer Paketserver gehören nicht zu diesem Schritt.
