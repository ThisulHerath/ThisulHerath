"""Render a local README preview with manual day/night appearance controls."""
from pathlib import Path
import re
import markdown

root = Path(__file__).resolve().parents[1]
body = (root / 'README.md').read_text(encoding='utf-8-sig').replace('./assets/', '../assets/')
body = markdown.markdown(body, extensions=['extra'])
page = '''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thisul · Winter Ops Preview</title>
<style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;padding:24px;background:#0d1117;color:#e6edf3;font:16px/1.6 Arial;transition:background .3s,color .3s}
body.day{background:#f0f7fc;color:#173649;color-scheme:light}main{max-width:1050px;margin:auto;padding:24px;border:1px solid #456273;border-radius:12px}
main>picture:first-child{margin:0}main>picture:first-child img{display:block}main{padding:0!important;background:#10120f}main>p,main>details{margin:12px 18px}body.day main{background:#10120f;color:#f0f0df}nav{max-width:1050px;margin:0 auto 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}button{padding:10px 18px;border:1px solid #7399ad;border-radius:24px;background:transparent;color:inherit;cursor:pointer}button[aria-pressed=true]{background:#275e62;color:white}nav span{margin-right:auto}img{max-width:100%;vertical-align:middle}p[align=center]{display:flex;justify-content:center;gap:7px;flex-wrap:wrap}main>img,main>picture{display:block;margin-bottom:14px}a{color:#75caba}body.day a{color:#176d62}strong{color:inherit}h2{font-size:24px;margin-top:34px;border-bottom:1px solid #456273;padding-bottom:8px}p{margin:16px 0}code{font-size:13px;white-space:normal}details{padding:12px;border:1px solid #7399ad;border-radius:10px}@media(max-width:600px){body{padding:8px}main{padding:8px}h2{font-size:21px}}
img[align="right"]{float:right;margin:0 0 8px 20px}main>picture:has(img[align="right"]),p:has(>picture>img[align="right"]){display:contents}br[clear="all"]{clear:both}
blockquote{margin:20px 0;padding:4px 20px;border-left:4px solid #65e8c5;background:#112b263b}blockquote h3{font-size:23px;color:#f4d58d;margin:14px 0}body.day blockquote{border-color:#126957;background:#d8e9df66}body.day blockquote h3{color:#83551c}
main>p[align="center"]{display:block;line-height:0;margin:0;padding:0}main>p[align="center"] img{display:block;width:100%}main>p[align="center"] br{display:none}main>p[align="center"] picture{display:block}main{background:#111a24!important}main>p:not([align]){line-height:1.6} </style><nav><span>TASK FORCE 141 // THE FROZEN BUNKER · Fan-art preview</span><button id="day" onclick="theme('day')">☀ Daytime</button><button id="night" onclick="theme('night')">☾ Nighttime</button></nav><main>'''+body+'''</main><script>
function theme(mode){document.body.classList.toggle('day',mode==='day');document.querySelectorAll('main picture source').forEach(s=>{const src=s.getAttribute('srcset')||'';s.media=src.includes('/frozen-bunker/')&&src.includes('-mobile.svg')?'(max-width: 600px)':src.includes('/winter-ops/dossier-mobile')?'(max-width: 600px)':src.includes('/profile-mobile')&&src.endsWith('-day.svg')?(mode==='day'?'(max-width: 600px)':'not all'):src.endsWith('/profile-mobile.svg')?(mode==='night'?'(max-width: 600px)':'not all'):'not all'});document.querySelectorAll('main img').forEach(img=>{if(!img.dataset.base)img.dataset.base=img.getAttribute('src').replace('-day.svg','.svg');if(img.dataset.base.startsWith('../assets/')&&!img.dataset.base.startsWith('../assets/winter-ops/')&&!img.dataset.base.startsWith('../assets/frozen-bunker/')&&img.dataset.base.endsWith('.svg'))img.src=mode==='day'?img.dataset.base.replace('.svg','-day.svg'):img.dataset.base});for(const m of ['day','night'])document.getElementById(m).setAttribute('aria-pressed',String(m===mode));}
theme(new URLSearchParams(location.search).get('theme')||(matchMedia('(prefers-color-scheme: light)').matches?'day':'night'));
</script></html>'''
out = root / '.preview' / 'christmas.html'
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding='utf-8')
print(out)
