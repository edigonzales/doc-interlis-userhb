"""Erzeugt die eigenständigen Lab-Pakete für Biblios."""
from pathlib import Path
import argparse
import json
import hashlib

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("standard", type=Path, help="refhb24")
parser.add_argument("--check", action="store_true")
args = parser.parse_args()


def package(name, question, entry, text, token, choices, messages, sources=None):
    if text.count(token) != 1 or choices[0] != token or len(choices) != len(messages):
        raise ValueError(f"Ungültige Auswahl für {name}")
    if name == "tramlinie":
        excerpt = "\n".join(line[4:] for line in text.splitlines() if line.startswith("    "))
        labels = [value.split("*")[1] for value in choices]
    else:
        excerpt = "ASSOCIATION =\n" + "\n".join(
            line[4:] for line in text.splitlines()
            if line.strip().startswith(("Betreiberin -<>", "Bahn --"))
        ) + "\nEND;"
        labels = [value.split()[-1] for value in choices]
    assert excerpt.count(token) == 1
    data = dict(id=name, mode="experiment", question=question, entry=entry,
                initialCode=text, sources=sources or {}, control=dict(
                    token=token, choices=choices, messages=messages,
                    labels=labels, excerpt=excerpt))
    path = root / "docs/labs" / name / "lab.json"
    value = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if path.read_text() != value:
            raise SystemExit(f"{path} neu erzeugen")
    else:
        path.parent.mkdir(exist_ok=True)
        path.write_text(value)


tram = (root / "docs/labs/tramlinie/Bahnen.ili").read_text()
package("tramlinie", "Wie lang darf der Name der Tramlinie sein?", "Bahnen.ili", tram,
        "TEXT*5", ["TEXT*5", "TEXT*100", "TEXT*101"], [
            "Jeder Name mit höchstens fünf Zeichen passt auch in die Bahn.",
            "Die Tramlinie darf dieselbe Grenze wie die Bahn verwenden.",
            "Ein Name mit 101 Zeichen wäre für die Bahn ein Zeichen zu lang."])
models = root / "examples/models24"
sources = {"Ahland.ili": (models / "Ahland.ili").read_text()}
for filename, digest in [
    ("Units.ili", "cd8dc140c65fc0d193b8dd29c700699f93eb2f169861913e395eec8dd238ef5d"),
    ("CoordSys.ili", "b6ee5e9c9a74f9d75d5223cdf3f8313f1ae850d00b356ca682b3e8868f4237b2"),
]:
    raw = (args.standard / filename).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit(f"Unbekannter Stand von {filename}")
    sources[filename] = raw.decode()
head, tail = (models / "NatTour.ili").read_text().split("  END Bergbahnen;")
assert tail.lstrip().startswith("TOPIC Billette =")
package("bergbahnen", "Wie viele Betreiberinnen darf eine Bahn haben?", "NatTour.ili",
        head + "  END Bergbahnen;\nEND NatTour.\n", "Betreiberin -<> {1}",
        ["Betreiberin -<> {1}", "Betreiberin -<> {1..2}"], [
            "Jede Bahn braucht genau eine Betreiberin.",
            "Eine oder zwei Betreiberinnen sind erlaubt. Die Anzahl Bahnen je Gesellschaft bleibt offen."], sources)
