"""Builds www/assets/LcdMatrix.woff2, the 5x7 dot-matrix font of the LCDs (pip install fonttools brotli).

8 dots per em: a font size of 8 px gives 1 px dots, 16 px gives 2 px dots."""
import os
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

# five columns from left to right, bit 0 = the top row, bit 6 = the bottom row
DOTS = {
    ' ': '0000000000', '!': '00005F0000', '"': '0007000700', '#': '147F147F14', '$': '242A7F2A12',
    '%': '2313086462', '&': '3649562050', "'": '0000070000', '(': '001C224100', ')': '0041221C00',
    '*': '2A1C7F1C2A', '+': '08083E0808', ',': '0040300000', '-': '0808080808', '.': '0060600000',
    '/': '2010080402', '0': '3E4141413E', '1': '00427F4000', '2': '4261514946', '3': '2141454B31',
    '4': '1814127F10', '5': '2745454539', '6': '3C4A494930', '7': '0171090503', '8': '3649494936',
    '9': '064949291E', ':': '0036360000', ';': '0056360000', '<': '0814224100', '=': '1414141414',
    '>': '0041221408', '?': '0201510906', '@': '3E415D594E', 'A': '7E1111117E', 'B': '7F49494936',
    'C': '3E41414122', 'D': '7F4141413E', 'E': '7F49494941', 'F': '7F09090901', 'G': '3E4149497A',
    'H': '7F0808087F', 'I': '00417F4100', 'J': '2040413F01', 'K': '7F08142241', 'L': '7F40404040',
    'M': '7F020C027F', 'N': '7F0408107F', 'O': '3E4141413E', 'P': '7F09090906', 'Q': '3E4151215E',
    'R': '7F09192946', 'S': '4649494931', 'T': '01017F0101', 'U': '3F4040403F', 'V': '1F2040201F',
    'W': '3F4038403F', 'X': '6314081463', 'Y': '0708700807', 'Z': '6151494543', '[': '007F414100',
    '\\': '0204081020', ']': '0041417F00', '^': '0402010204', '_': '4040404040', '|': '00007F0000',
    'Ł': '107F444040',
}
# letter: base and the columns of the mark, in the row above (or below) the letter
ABOVE = {'Á': 'A3', 'É': 'E3', 'Í': 'I3', 'Ó': 'O3', 'Ú': 'U3', 'Ö': 'O13', 'Ü': 'U13', 'Ä': 'A13', 'Ő': 'O24', 'Ű': 'U24',
         'Ñ': 'N123', 'Ń': 'N3', 'Ś': 'S3', 'Ź': 'Z3', 'Ć': 'C3', 'Ż': 'Z2', 'À': 'A1', 'È': 'E1', 'Ì': 'I1', 'Ò': 'O1', 'Ù': 'U1'}
BELOW = {'Ą': 'A4', 'Ę': 'E4'}

DOT, SIZE = 100, 86


def dots(ch):
    base = ABOVE.get(ch) or BELOW.get(ch) or ch
    cols = bytes.fromhex(DOTS[base[0]])
    out = [(c, r) for c in range(5) for r in range(7) if cols[c] >> r & 1]
    if len(base) > 1:
        out += [(int(c), -1 if ch in ABOVE else 7) for c in base[1:]]
    return out


def glyph(points):
    pen = TTGlyphPen(None)
    for c, r in points:
        x, y = c * DOT + 50, (6 - r) * DOT
        pen.moveTo((x, y)); pen.lineTo((x, y + SIZE)); pen.lineTo((x + SIZE, y + SIZE)); pen.lineTo((x + SIZE, y))
        pen.closePath()
    return pen.glyph()


chars = list(DOTS) + list(ABOVE) + list(BELOW)
names = {ch: f'uni{ord(ch):04X}' for ch in chars}
cmap = {ord(ch): n for ch, n in names.items()}
cmap.update({ord(ch.lower()): n for ch, n in names.items() if len(ch.lower()) == 1})
cmap.update({0xA0: names[' '], 0x2013: names['-'], 0x2014: names['-'], 0x2212: names['-']})
order = ['.notdef'] + list(names.values())
glyphs = {'.notdef': glyph([])} | {n: glyph(dots(ch)) for ch, n in names.items()}

fb = FontBuilder(800, isTTF=True)
fb.setupGlyphOrder(order)
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics({n: (600, getattr(glyphs[n], 'xMin', 0) or 0) for n in order})
fb.setupHorizontalHeader(ascent=750, descent=-50)
fb.setupNameTable({'familyName': 'LcdMatrix', 'styleName': 'Regular', 'uniqueFontIdentifier': 'LcdMatrix', 'fullName': 'LcdMatrix', 'psName': 'LcdMatrix'})
fb.setupOS2(sTypoAscender=750, sTypoDescender=-50, usWinAscent=800, usWinDescent=100)
fb.setupPost(isFixedPitch=1)
fb.font.flavor = 'woff2'
out = os.path.join(os.path.dirname(__file__), '..', 'www', 'assets', 'LcdMatrix.woff2')
fb.save(out)
print(os.path.normpath(out), os.path.getsize(out), 'bytes')
