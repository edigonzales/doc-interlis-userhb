"""Prüft die Stationskoordinaten und Trassee-Endpunkte im Ponylift-Beispiel."""

import sys
from decimal import Decimal
from xml.etree import ElementTree

NS = {
    "tour": "http://www.interlis.ch/xtf/2.4/IlisTour",
    "nat": "http://www.interlis.ch/xtf/2.4/NatTour",
    "geom": "http://www.interlis.ch/geometry/1.0",
}


def coordinates(point, dimensions):
    if len(point) != dimensions:
        sys.exit(f"Erwartet werden {dimensions} Koordinatenkomponenten.")
    return tuple(Decimal(point.findtext(f"geom:c{axis}", namespaces=NS)) for axis in range(1, dimensions + 1))


root = ElementTree.parse(sys.argv[1]).getroot()
bahn, = root.findall(".//tour:IhBBergbahn", NS)
segments = list(bahn.find("tour:Trasseeverlauf/geom:polyline", NS))
for station, endpoint in (("LageTalstation", segments[0]), ("LageBergstation", segments[-1])):
    point = bahn.find(f"nat:{station}/geom:coord", NS)
    if coordinates(point, 3)[:2] != coordinates(endpoint, 2):
        sys.exit(f"Lagevergleich: {station} stimmt nicht mit dem Trassee-Endpunkt überein.")
print("Lagevergleich: X und Y stimmen überein. Die 2D-Linie erlaubt keine Prüfung der Höhe.")
