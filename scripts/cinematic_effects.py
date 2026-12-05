"""Reusable environmental effects for approved raster scenes, not human rigs.

Coordinates must be registered against real artwork before activation. No API,
JavaScript, body-part transforms, invented frames or third-party image URLs.
"""
from random import Random


def snow(width,height,seed=141):
    rng=Random(seed);nodes=[]
    for i in range(35):
        x=rng.randrange(width);y=rng.randrange(height);duration=15+(i%3)*7;radius=1+(i%3)*.65
        nodes.append(f'<g class="cinematic-snow" style="animation-duration:{duration}s;animation-delay:-{i%duration}s;--fall:{height}px"><circle cx="{x}" cy="{y}" r="{radius}" fill="#EDF4F6"/><circle cx="{x}" cy="{y-height}" r="{radius}" fill="#EDF4F6"/></g>')
    return '<g opacity=".38" pointer-events="none">'+''.join(nodes)+'</g>'


def ghost_light_reveal(image_id,width,height,face_bounds,period=12):
    """Move an illumination mask over real raster textures; never fade a cartoon."""
    if not 8<=period<=15:raise ValueError('Ghost reveal period must be 8–15 seconds')
    x,y,w,h=face_bounds
    if x<0 or y<0 or x+w>width or y+h>height:raise ValueError('Face bounds outside artwork')
    return f'''<defs><linearGradient id="cinematic-light"><stop stop-color="#000"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><clipPath id="face-region"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.2}"/></clipPath><mask id="moving-light"><rect width="{width}" height="{height}" fill="#000"/><rect x="{x-w}" y="{y}" width="{w}" height="{h}" fill="url(#cinematic-light)"><animateTransform attributeName="transform" type="translate" values="0 0;{w*2} 0;0 0" dur="{period}s" repeatCount="indefinite"/></rect></mask><filter id="light-exposure"><feComponentTransfer><feFuncR type="linear" slope="1.35"/><feFuncG type="linear" slope="1.35"/><feFuncB type="linear" slope="1.35"/></feComponentTransfer></filter></defs><g class="ghost-local-light" clip-path="url(#face-region)" mask="url(#moving-light)"><use href="#{image_id}" filter="url(#light-exposure)"/></g>'''


STYLE='''<style>.cinematic-snow{animation:cinematic-snow linear infinite}@keyframes cinematic-snow{to{transform:translate(10px,var(--fall))}}@media(prefers-reduced-motion:reduce){.cinematic-snow,.ghost-local-light{display:none}}</style>'''
