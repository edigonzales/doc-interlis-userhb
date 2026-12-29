"""Erzeugt isolierte Varianten und berichtet Beobachtungen beider Compiler."""
import os
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def source(name):
    return (HERE / (name + ".ili")).read_text(encoding="utf-8")


def model(body):
    return f'''INTERLIS 2.4;
CONTRACTED MODEL Probe AT "https://example.org" VERSION "1" =
{body}
END Probe.
'''


def replace(text, old, new):
    if old not in text:
        raise ValueError(f"Vorlage geändert, Text fehlt: {old}")
    return text.replace(old, new)


def cases():
    duration = model("""STRUCTURE Basis =
  Dauer: MANDATORY (Tag, Woche, Monat, Jahr);
END Basis;
STRUCTURE Spezial EXTENDS Basis =
  Dauer (EXTENDED): (Saison);
END Spezial;""")
    yield "01", duration
    yield "01-pflicht", replace(duration, "(Saison)", "MANDATORY (Saison)")

    view = source("02-04")
    prefix = view.split("    CLASS Bahn")[0]
    end = "  END T;\nEND Probe.\n"
    base = prefix + """    CLASS Basis =
      Lage: K2;
    END Basis;
    CLASS Bahn EXTENDS Basis =
      Lage (EXTENDED): K3;
    END Bahn;
""" + end
    call = prefix + """    CLASS Bahn =
      Lage: K3;
      Ziel: K3 := Transform(Lage);
    END Bahn;
""" + end
    for label, probe in [("02", base), ("03", call), ("04", view)]:
        yield label, probe
        yield label + "-extends", replace(probe, "K3 =", "K3 EXTENDS K2 =")
        same = replace(probe, "0 .. 100, 0 .. 100, 0 .. 100;", "0 .. 100, 0 .. 100;")
        yield label + "-2d", same
        yield label + "-2d-extends", replace(same, "K3 =", "K3 EXTENDS K2 =")
    yield "03-text", replace(call, "Lage: K3", "Lage: TEXT")
    yield "04-3d", replace(view, "VERTEX K2", "VERTEX K3")
    yield "04-achsen", replace(view, "SegmentEndPoint == PARENT -> Lage;",
        "SegmentEndPoint[1] == PARENT -> Lage[1] AND\n"
        "      Trassee -> Segments[FIRST] -> SegmentEndPoint[2] == PARENT -> Lage[2];")
    yield "02-09-kombiniert", source("KoordinatenUndConstraints")

    original = source("05")
    moved = replace(original, "IhBBergbahnen", "IhBBillette")
    moved = replace(moved, "EXTENDS NatTour.Bergbahnen =",
                    "EXTENDS NatTour.Billette =\n    DEPENDS ON NatTour.Bergbahnen;")
    moved = replace(moved, "-- Bergbahn :=", "-- NatTour.Bergbahnen.Bergbahn :=")
    for key, code in [("bahn", original), ("billette", moved)]:
        yield "05a-" + key, code.split("    VIEW ")[0] + "  " + code[code.index("END IhB"):]
        yield "05b-" + key, code
        yield "05b-" + key + "-extern", replace(code, "Bergbahn (EXTENDED) --", "Bergbahn (EXTENDED, EXTERNAL) --")

    sale = source("06")
    yield "06", sale
    for label, result in [("einheit", "NUMERIC [Taler]"), ("konkret", "0.00 .. 99999.99 [Taler]")]:
        yield "06-" + label, replace(sale, "): NUMERIC;", "): " + result + ";")
    for label, expr in [
        ("len", "0 .. 100 := INTERLIS.len(Name)"),
        ("length", "0.00 .. 999999.99 [INTERLIS.m] := INTERLIS.length(Weg)"),
        ("surface", "0.00 .. 999999.99 [Units.m2] := INTERLIS.surface(Gebiet)"),
        ("km", "0.000 .. 1000.000 [Units.km] := INTERLIS.convertUnit(Distanz)"),
        ("sekunden", "0 .. 1000 [INTERLIS.s] := INTERLIS.convertUnit(Distanz)"),
    ]:
        yield "06-" + label, replace(sale, "0.00 .. 99999.99 [Taler] := Multiply(Anzahl, Preis)", expr)

    yield "07", model("""IMPORTS UNQUALIFIED INTERLIS;
REFSYSTEM BASKET TimeSystems ~ INTERLIS.TIMESYSTEMS
  OBJECTS OF TIMEOFDAYSYS: AZ;""")
    time = source("08")
    yield "08-kontrolle", time
    short = time.split("  TOPIC T")[0] + "END Probe.\n"
    simple = replace(short, "CONTINUOUS SUBDIVISION ", "")
    yield "08a", replace(simple, "9999", "9999.99")
    yield "08a-ganz", simple
    yield "08b", replace(short, "CONTINUOUS", "CONTINOUS")
    yield "08c", replace(short, "0 .. 9999", "0.00 .. 9999.99")
    yield "08d", replace(short, " CIRCULAR", "")
    yield "08e", replace(time, ":30.00", ":30")

    chapter = (HERE.parents[1] / "docs/userhb_6_14.adoc").read_text(encoding="utf-8")
    blocks = re.findall(r'\[source, interlis\]\n----\n(.*?)\n----', chapter, re.S)
    wind = next(b for b in blocks if b.startswith("STRUCTURE Windangabe")).split("CLASS Zustandsmeldung")[0]
    correct = model("IMPORTS UNQUALIFIED Units;\n" + wind)
    yield "09b", replace(correct, "END Windangabe;", "END Wind;")
    yield "09b-ende", correct
    context = """TYPE MODEL Ahland AT "https://example.org" VERSION "1" =
  UNIT Taler EXTENDS INTERLIS.MONEY;
  DOMAIN LandesKoord3 = COORD 0 .. 100, 0 .. 100, 0 .. 100;
    LinieNormal = POLYLINE WITH (STRAIGHTS) VERTEX LandesKoord3;
END Ahland.
"""
    def fragment(body):
        return replace(model("IMPORTS Ahland;\nTOPIC T =\n" + body + "\nEND T;"),
                       "CONTRACTED MODEL", context + "CONTRACTED MODEL")

    # Historisches Beispiel aus 6.14.5 vor R5.4, weiterhin für 09c und 09d benötigt.
    klass = """CLASS Bergbahn =
  LageTalstation: Ahland.LandesKoord3;
  LageBergstation: Ahland.LandesKoord3;
  Trasseeverlauf: Ahland.LinieNormal;
  MANDATORY CONSTRAINT
    Trassee -> Segments[FIRST] -> SegmentEndPoint == PARENT == LageTalstation
      AND
    Trassee -> Segments[LAST] -> SegmentEndPoint == PARENT == LageBergstation;
END Bergbahn;"""
    existence = next(b for b in blocks if b.startswith("CLASS BodenunabhaengigeBahn"))
    yield "09c", fragment(klass.split("MANDATORY CONSTRAINT")[0] +
                          "END Bergbahn;\nCLASS Mast = Lage: Ahland.LandesKoord3; END Mast;\n" + existence)
    yield "09d", fragment(klass)
    arrow = replace(klass, "PARENT ==", "PARENT ->")
    yield "09d-pfad", fragment(arrow)
    inspection = replace(arrow, "END Bergbahn;", "END Pruefung;")
    yield "09d-sicht", fragment(replace(inspection, "MANDATORY CONSTRAINT",
        "END Bergbahn;\nVIEW Pruefung INSPECTION OF Trassee ~ Bergbahn -> Trasseeverlauf;\n= MANDATORY CONSTRAINT"))

    tickets = (HERE.parents[1] / "docs/userhb_6_17.adoc").read_text(encoding="utf-8")
    ticket = re.search(r'STRUCTURE Billettart =.*?END Bergbahn;', tickets, re.S).group()
    example = fragment("STRUCTURE Zeitdauer = END Zeitdauer;\n"
                       "STRUCTURE Bezeichnung = Name: TEXT; END Bezeichnung;\n" + ticket)
    yield "10", replace(example, "STRUCTURE Billettart", "CLASS Billettart")
    yield "10-struktur", example
    syntax = model("FUNCTION Division (Dividend: NUMERIC; Divisor: NUMERIC): NUMERIC;")
    yield "12-kontrolle", syntax
    yield "12b-uri", replace(syntax, '"https://example.org"', 'https://example.org')
    yield "12b-ende", replace(syntax, "END Probe.", "END Probe;")
    yield "12c", replace(syntax, "; Divisor", ", Divisor")


def main():
    compiler = os.environ["INTERLIS_COMPILER"]
    official = ["java", "-jar", os.environ["ILI2C_JAR"]]
    for cmd in [[compiler, "version"], official + ["--version"]]:
        subprocess.run(cmd, check=True)
    probes = dict(cases())
    with tempfile.TemporaryDirectory() as directory:
        for version in ("23", "24"):
            std = Path(os.environ["STANDARD_MODELS" + version]).resolve()
            units = std / "Units.ili"
            header = "INTERLIS 2." + version[-1] + ";"
            if header.encode() not in units.read_bytes():
                raise ValueError(f"{units} benötigt {header}")
            for key, code in probes.items():
                path = Path(directory) / (key + ".ili")
                path.write_text(replace(code, "INTERLIS 2.4;", header), encoding="utf-8")
                deps = [str(units)] if "IMPORTS Units;" in code or "UNQUALIFIED Units;" in code else []
                for tool, cmd in [
                    ("interlis-java", [compiler, "check", "--offline", "--diagnostic-language", "en", *deps]),
                    ("ili2c", official + ["--modeldir", str(std)]),
                ]:
                    result = subprocess.run(cmd + [str(path)], capture_output=True, text=True, timeout=60)
                    print(version, key, tool, result.returncode, flush=True)
                    if result.returncode:
                        print((result.stdout + result.stderr).replace(directory, ".").strip(), flush=True)


if __name__ == "__main__":
    main()
