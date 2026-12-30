"""Small SVG-native environmental loops; text and data stay stationary."""
from random import Random

STYLE='''<style>
.ambient-dust{animation:ambient-drift 19s ease-in-out infinite;pointer-events:none}
.ambient-scan{animation:ambient-scan 14s linear infinite;pointer-events:none}
.ambient-lamp{animation:ambient-lamp 9s ease-in-out infinite;pointer-events:none}
.ambient-radio{animation:ambient-radio 6s ease-out infinite;transform-box:fill-box;transform-origin:center;pointer-events:none}
@keyframes ambient-drift{0%,100%{opacity:0;transform:translate(0,6px)}20%,75%{opacity:.24}95%{opacity:0;transform:translate(24px,-27px)}}
@keyframes ambient-scan{0%{opacity:0;transform:translateY(0)}8%,85%{opacity:.13}100%{opacity:0;transform:translateY(var(--scan-travel))}}
@keyframes ambient-lamp{0%,100%{opacity:.035}50%{opacity:.095}}
@keyframes ambient-radio{0%{opacity:0;transform:scale(.75)}20%{opacity:.35}100%{opacity:0;transform:scale(1.55)}}
@media(prefers-reduced-motion:reduce){.ambient-dust,.ambient-scan,.ambient-radio{animation:none!important;display:none}.ambient-lamp{animation:none!important;opacity:.045}}
</style>'''


def atmosphere(name,w,h):
    rng=Random(name)
    parts=[]
    for i in range(12):
        x=rng.randint(int(w*.45),w-35);y=rng.randint(45,h-30)
        parts.append(f'<circle cx="{x}" cy="{y}" r="{.7+i%3*.35}" fill="#DCEAF1" opacity="0" class="ambient-dust" style="animation-duration:{18+i%4*3}s;animation-delay:-{i*2.3}s"/>')
    if name in ['02-laboratories','04-telemetry']:
        left=170 if w==1200 and name=='04-telemetry' else 45
        width=910 if w==1200 and name=='04-telemetry' else w-90
        parts.append(f'<rect x="{left}" y="75" width="{width}" height="3" fill="#9FCCD9" opacity="0" class="ambient-scan" style="--scan-travel:{h-115}px"/>')
    if name in ['01-dossier','03-equipment','07-ceasefire']:
        parts.append(f'<ellipse cx="{w*.78}" cy="{h*.48}" rx="{w*.20}" ry="{h*.40}" fill="#E0B16A" opacity=".035" class="ambient-lamp"/>')
    if name=='06-extraction':
        for i in range(3):
            parts.append(f'<circle cx="{w-58}" cy="80" r="{14+i*8}" fill="none" stroke="#8CBF73" stroke-width="1" opacity="0" class="ambient-radio" style="animation-delay:-{i*2}s"/>')
    return ''.join(parts)
