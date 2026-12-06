"""Portable campaign type: editable source text, font-independent SVG outlines.

README images cannot depend on visitors having our fonts installed. Outlining
at the final rendering step preserves mobile layout and avoids web font loads.
The original words remain in each group's accessible label and the text edition.
"""
from functools import lru_cache
from html import escape, unescape
from pathlib import Path
import re

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

FONTS = Path(__file__).resolve().parents[1] / 'assets/fonts'
FILES = {
    'stencil': 'blackopsone/BlackOpsOne-Regular.ttf',
    'technical': 'rajdhani/Rajdhani-Medium.ttf',
    'technical-bold': 'rajdhani/Rajdhani-SemiBold.ttf',
    'festive': 'cinzel/Cinzel[wght].ttf',
}


@lru_cache(maxsize=None)
def font(role):
    source = TTFont(FONTS / FILES[role])
    return source, source.getGlyphSet(), source.getBestCmap()


@lru_cache(maxsize=4096)
def glyph(role, name):
    source, glyphs, _ = font(role)
    pen = SVGPathPen(glyphs)
    glyphs[name].draw(pen)
    return pen.getCommands(), source['hmtx'][name][0]


def outline_text(svg, width):
    """Convert text only after the desktop/mobile coordinates are finalized."""
    def render(match):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', match[1]))
        words = unescape(match[2])
        size = float(attrs.get('font-size', 18))
        bold = attrs.get('font-weight') == '700'
        role = attrs.get('data-font') or (
            'festive' if 'CHRISTMAS' in words.upper() else
            'stencil' if bold and size >= 20 else
            'technical-bold' if bold else 'technical')
        source, _, cmap = font(role)
        # These fonts have no arrow; use a readable technical chevron instead.
        display = words.replace('→', '>').replace('−', '-')
        missing = {char for char in display if ord(char) not in cmap}
        if missing:
            raise ValueError(f'{role}: unsupported glyphs {missing!r} in {words!r}')
        names = [cmap[ord(char)] for char in display]
        advance = sum(glyph(role, name)[1] for name in names)
        scale = size / source['head'].unitsPerEm
        x, y = float(attrs.get('x', 0)), float(attrs.get('y', 0))
        available = float(attrs.get('data-max-width', width - x - 30))
        scale_x = min(scale, available / advance) if advance else scale
        cursor, paths = 0, []
        for name in names:
            commands, step = glyph(role, name)
            if commands:
                paths.append(f'<path transform="translate({cursor} 0)" d="{commands}"/>')
            cursor += step
        return (f'<g class="campaign-type {role}" role="img" '
                f'aria-label="{escape(words, quote=True)}" data-font="{role}" '
                f'fill="{attrs.get("fill", "#EDF4F6")}" '
                f'transform="translate({x:g} {y:g}) scale({scale_x:.6f} {-scale:.6f})">'
                + ''.join(paths) + '</g>')
    return re.sub(r'<text\b([^>]*)>(.*?)</text>', render, svg, flags=re.S)
