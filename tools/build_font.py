"""Rebuild the font from editable vector contours: python tools/build_font.py."""
import json
from pathlib import Path
from string import ascii_letters, digits

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

ROOT = Path(__file__).resolve().parents[1]
FAMILY = 'Schrift Handschrift'
PS_NAME = 'SchriftHandschrift-Regular'
CHARACTERS = ascii_letters + digits

source = json.loads((ROOT / 'source/glyphs.json').read_text(encoding='utf-8'))
assert set(source) == set(CHARACTERS)

names = {character: f'uni{ord(character):04X}' for character in CHARACTERS}
order = ['.notdef', 'space', *[names[character] for character in sorted(CHARACTERS)]]
glyphs = {}
metrics = {}
for name, advance in (('.notdef', 500), ('space', 295)):
    pen = TTGlyphPen(None)
    if name == '.notdef':
        for points in [
            [(80, 0), (80, 650), (420, 650), (420, 0)],
            [(140, 60), (360, 60), (360, 590), (140, 590)],
        ]:
            pen.moveTo(points[0])
            for point in points[1:]:
                pen.lineTo(point)
            pen.closePath()
    glyphs[name] = pen.glyph()
    metrics[name] = (advance, 80 if name == '.notdef' else 0)

for character, glyph in source.items():
    pen = TTGlyphPen(None)
    for points in glyph['contours']:
        pen.moveTo(tuple(points[0]))
        for point in points[1:]:
            pen.lineTo(tuple(point))
        pen.closePath()
    name = names[character]
    glyphs[name] = pen.glyph()
    metrics[name] = (glyph['advance'], min(p[0] for ring in glyph['contours'] for p in ring))

fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder(order)
fb.setupCharacterMap({32: 'space', **{ord(c): n for c, n in names.items()}})
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics(metrics)
fb.setupHorizontalHeader(ascent=900, descent=-435, lineGap=0)
fb.setupNameTable({
    'familyName': FAMILY,
    'styleName': 'Regular',
    'uniqueFontIdentifier': 'SchriftHandschrift-Regular 1.0',
    'fullName': FAMILY,
    'psName': PS_NAME,
    'version': 'Version 1.000',
})
fb.setupOS2(sTypoAscender=900, sTypoDescender=-435, sTypoLineGap=0, usWinAscent=900,
            usWinDescent=435, sCapHeight=640, sxHeight=420, fsSelection=0x40)
fb.setupPost()
fb.font['head'].created = fb.font['head'].modified = 3879187200
fb.font.recalcTimestamp = False

output = ROOT / 'dist'
output.mkdir(exist_ok=True)
fb.font.save(output / 'schrift-handschrift.ttf')
fb.font.flavor = 'woff2'
fb.font.save(output / 'schrift-handschrift.woff2')
