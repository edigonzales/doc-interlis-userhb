"""Align PlantUML's class compartments with the hand-drawn handbook SVGs."""
import sys
from math import ceil
from pathlib import Path
from xml.etree import ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
ET.register_namespace('', SVG)
PX_PER_UNIT = 0.8  # 0.6 pt in the PDF
HEADER, ROW, INSET = 36, 22, 9
# JetBrains Mono advances by 0.6 em at a font size of 15.
CHAR_WIDTH = 9


def format_diagram(path):
    tree = ET.parse(path)
    svg = tree.getroot()
    drawing = svg.find('{*}g')
    links = drawing.findall('{*}g[@class="link"]')
    # Keep the tip of a generalisation attached to the parent when it grows.
    parents = {}
    children = {}
    for link in links:
        tip = link.find('{*}polygon')
        if tip is None:
            continue
        # The handbook uses vertical inheritance with an open triangle.
        x, y = (round(float(v)) for v in tip.get('points').split(',')[:2])
        parents[link.get('data-entity-1')] = y
        children[link.get('data-entity-2')] = y + 40
        tip.set('points', f'{x},{y} {x-9},{y+16} {x+9},{y+16}')
        tip.set('style', 'stroke:black;stroke-width:1.2;')
        link.find('{*}path').set('d', f'M{x} {y+16}V{y+40}')
    left = top = 0
    _, _, right, bottom = map(float, svg.get('viewBox').split())
    for label in svg.iter('{%s}text' % SVG):
        # Java font measurements stretch letters in other renderers.
        label.attrib.pop('textLength', None)
        label.attrib.pop('lengthAdjust', None)
        label.set('font-family', "'Source Sans 3', Arial, sans-serif")

    for group in drawing.findall('{*}g[@class="entity"]'):
        box = group.find('{*}rect')
        title, *fields = group.findall('{*}text')
        x, y, w, h = (float(box.get(k)) for k in ('x', 'y', 'width', 'height'))
        cx = round(x + w / 2)
        height = HEADER + (12 + ROW * len(fields) if fields else 0)
        longest = max((len(f.text) for f in fields), default=0)
        width = 2 * ceil(max(100, w, longest * CHAR_WIDTH + 2 * INSET) / 2)
        x = cx - width // 2
        name = group.get('data-entity')
        if name in parents:
            y = parents[name] - height
        else:
            y = children.get(name, round(y + (h - height) / 2))
        box.attrib.update(x=str(x), y=str(y), width=str(width), height=str(height))
        title.attrib.update({'x': str(cx), 'y': str(y + 24), 'text-anchor': 'middle'})
        if fields:
            rule, = group.findall('{*}line')
            rule.attrib.update(x1=str(x), x2=str(x + width),
                               y1=str(y + HEADER), y2=str(y + HEADER))
            for i, field in enumerate(fields, 1):
                field.set('font-family', 'JetBrains Mono, monospace')
                field.set('x', str(x + INSET))
                field.set('y', str(y + HEADER + ROW * i))
        left, top = min(left, x - 5), min(top, y - 5)
        right, bottom = max(right, x + width + 5), max(bottom, y + height + 5)
        # Let the white boxes cover the ends of PlantUML's connecting lines.
        drawing.remove(group)
        drawing.append(group)

    w, h = int(right - left), int(bottom - top)
    svg.attrib.pop('style', None)
    svg.attrib.pop('preserveAspectRatio', None)
    if left or top:
        drawing.set('transform', f'translate({-left} {-top})')
    svg.attrib.update(viewBox=f'0 0 {w} {h}',
                      width=f'{w * PX_PER_UNIT:g}px', height=f'{h * PX_PER_UNIT:g}px')
    ET.indent(tree)
    path.write_text(ET.tostring(svg, encoding='unicode') + '\n', encoding='utf-8')


if __name__ == '__main__':
    for filename in sys.argv[1:]:
        format_diagram(Path(filename))
