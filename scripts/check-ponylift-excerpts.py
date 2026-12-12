"""Vergleicht die abgedruckten Ausschnitte mit dem technischen Testdatensatz."""

import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET


TOUR = "{http://www.interlis.ch/xtf/2.4/IlisTour}"


def compare(part, full):
    if part.tag != full.tag or part.attrib != full.attrib:
        sys.exit(f"Abweichendes Element oder Attribut bei {part.tag}")
    if (part.text or "").strip() != (full.text or "").strip():
        sys.exit(f"Abweichender Wert bei {part.tag}")
    remaining = iter(full)
    for child in part:
        if (
            child.tag == TOUR + "LageBergstationWGS"
            and not len(child)
            and not child.attrib
            and not (child.text or "").strip()
        ):
            # Für die Bergstation druckt das Original keinen WGS84-Wert ab.
            continue
        match = next((node for node in remaining if node.tag == child.tag), None)
        if match is None:
            sys.exit(f"Element fehlt oder steht in falscher Reihenfolge: {child.tag}")
        compare(child, match)


transfer = ET.parse(sys.argv[1]).getroot()
for chapter in ("4_3", "8_2"):
    source = Path(f"docs/userhb_{chapter}.adoc").read_text(encoding="utf-8")
    xml = source.split("----\n")[1]
    xml = re.sub(r" +<\d+> *$", "", xml, flags=re.M)
    excerpt = ET.fromstring(xml)
    required = ["IhBBergbahn", "Name", "LageBergstation", "Fahrzeit", "Art", "BildBergstation"]
    if chapter == "4_3":
        required.extend(["LageTalstation", "LageTalstationWGS", "Zustandsmeldung", "Bahn"])
    for tag in required:
        if excerpt.find(".//{*}" + tag) is None:
            sys.exit(f"{tag} fehlt in {chapter}")
    compare(excerpt, transfer)
    print(f"XML-Ausschnitt {chapter} stimmt mit den Testdaten überein.")
