"""Artwork intake and isolated raster-first draft renderer.

Never modifies README.md, old assets, git state or Actions. No API calls.
Requires Pillow. --check reports missing artwork; --build-draft is gated on
complete, provenance-recorded, visually reviewed source scenes.
"""
from pathlib import Path
from html import escape
from textwrap import wrap
from datetime import datetime,timedelta,timezone,date
import argparse,base64,hashlib,json,shutil,sys
from PIL import Image
from cinematic_effects import snow,ghost_light_reveal,STYLE

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'design/cinematic-v2/manifest.json'
DRAFT=ROOT/'.preview/cinematic-v2'


def load():return json.loads(MANIFEST.read_text(encoding='utf-8'))


def save(data):MANIFEST.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')


def check(data):
    issues=[]
    for asset in data['assets']:
        src=ROOT/(asset.get('source') or '__missing__')
        if not asset.get('required',True) and not src.is_file():continue
        if not src.is_file():issues.append(asset['id']+': missing source');continue
        if not asset.get('license_or_generation_record'):issues.append(asset['id']+': provenance required')
        if not asset.get('reviewed'):issues.append(asset['id']+': visual review required')
        with Image.open(src) as im:
            im.verify()
        with Image.open(src) as im:
            if im.width<asset['minimum_dimensions'][0] or im.height<asset['minimum_dimensions'][1]:issues.append(asset['id']+': below minimum dimensions')
    return issues


def ingest(data,ident,source,provenance):
    asset=next(a for a in data['assets'] if a['id']==ident)
    source=Path(source).resolve()
    with Image.open(source) as im:
        im.verify()
    with Image.open(source) as im:
        if im.format not in asset['format']:raise ValueError('Unsupported source image format')
        if im.width<asset['minimum_dimensions'][0] or im.height<asset['minimum_dimensions'][1]:raise ValueError('Artwork is below the manifest minimum size')
        suffix={'PNG':'.png','JPEG':'.jpg','WEBP':'.webp'}[im.format]
    destination=ROOT/'assets/cinematic-v2/source'/(ident+suffix)
    destination.parent.mkdir(exist_ok=True,parents=True)
    if destination.exists() and destination.read_bytes()!=source.read_bytes():
        raise ValueError('A different imported source already exists. Preserve it before importing a replacement.')
    if destination.resolve()!=source:shutil.copy2(source,destination)
    asset.update(source=str(destination.relative_to(ROOT)).replace('\\','/'),license_or_generation_record=provenance,status='awaiting_visual_review',reviewed=False)
    save(data)
    print('Imported',ident,'without changing the working profile. Inspect it before marking reviewed in the manifest.')


def encoded_scene(asset):
    """Cache a format-optimized encoding; never repaint, rig or distort people."""
    src=ROOT/asset['source'];digest=hashlib.sha256(src.read_bytes()).hexdigest()
    cache=DRAFT/'cache';cache.mkdir(parents=True,exist_ok=True);jpg=cache/(digest+'.jpg')
    if not jpg.exists():
        with Image.open(src) as im:
            im.convert('RGB').save(jpg,quality=90,optimize=True)
    return base64.b64encode(jpg.read_bytes()).decode()


def text(x,y,value,size=20,colour='#EDF4F6',bold=False):
    family='Bahnschrift,Arial Narrow,Arial,sans-serif' if bold else 'Arial,Helvetica,sans-serif'
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{colour}" font-weight="{700 if bold else 400}">{escape(str(value))}</text>'


def lines(value,x,y,cols=51,size=20):
    return ''.join(text(x,y+i*(size+9),s,size) for i,s in enumerate(wrap(value,cols)))


def copy_for(asset,stats):
    ident=asset['id']
    if ident=='00-hero':
        today=datetime.now(timezone(timedelta(hours=5,minutes=30))).date();target=date(today.year,12,25)
        if target<today:target=date(today.year+1,12,25)
        return ['THISUL HERATH','AI / ML RESEARCH & ENGINEERING','LLMs / RAG / AGENTIC AI','IT undergraduate / Sri Lanka','Open to internship opportunities','Merry Christmas!' if today==target else f'{(target-today).days} days to Christmas / Asia/Colombo']
    if ident=='01-identity':return ['CLASSIFIED IDENTITY','IT undergraduate in Sri Lanka focused on AI/ML.','Exploring LLMs, retrieval-augmented generation and agentic AI workflows. Python experimentation comes first; web and mobile skills help turn AI ideas into usable applications.']
    if ident=='02-intelligence':return ['INTELLIGENCE OPERATIONS','Telco Customer Churn / Python, MLflow, FastAPI, Docker, GitHub Actions. Data preparation, feature engineering, tracking and API serving.','UniVault / React Native, Expo, TypeScript, Node.js, MongoDB. Study notes, resource reviews, collections and groups.','ShareBite LK / React, Vite, Express, MongoDB, JWT. Team-built surplus food discovery and reservations in Sri Lanka.']
    if ident=='03-engineering':return ['ENGINEERING LOADOUT','Data & AI: Python, R, SQL, scikit-learn, TensorFlow, PyTorch, Keras, Pandas, NumPy, Jupyter, OpenCV, Matplotlib.','Web/mobile: JavaScript, TypeScript, Java, C++, React, React Native, Node.js, Express, Spring Boot, HTML, CSS.','Storage & tools: MongoDB, PostgreSQL, MySQL, Supabase, Docker, Ubuntu, Git, GitHub Actions, Postman.']
    if ident=='04-road':return ['THE ROAD AHEAD','Java foundations → Python/ML projects → web/mobile development → deeper NLP and intelligent applications.','Current exploration: LLMs, RAG and agentic AI. Learning goals are not claims of professional experience.']
    if ident=='05-signals':return ['SIGNALS INTELLIGENCE',f'{stats["public_repositories"]} public repositories / {stats["stars_original_repos"]} stars on original public repos / {stats["followers"]} followers',f'Snapshot {stats["updated_at"][:16]} UTC / public GitHub data']
    if ident=='06-extraction':return ['EXTRACTION POINT',"Have a curious problem? Let's build something useful.",'thisulh@gmail.com / Sri Lanka','AI/ML internships and collaboration']
    if ident=='07-ceasefire':return ['MISSION COMPLETE','MERRY CHRISTMAS FROM TASK FORCE 141','STAY FROSTY. KEEP BUILDING.','Fan-inspired personal portfolio. Not an official Call of Duty or Activision project.']
    return ['GHOST / COLD CORRIDOR','A fan-inspired cinematic interlude.']


def draft_svg(asset,stats,mobile=False):
    w,h=(600,860) if mobile else (1200,650)
    encoded=encoded_scene(asset)
    x=28 if mobile else 48;y=385 if mobile else 65
    art_h=338 if mobile else h
    image=f'<image id="scene-art" width="{w}" height="{art_h}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{encoded}"/>'
    # No independent transforms on heads, limbs or characters. Art composition stays intact.
    body=image
    if asset['id']=='00-hero':body+=snow(w,art_h)
    if asset['id']=='08-ghost-reveal':
        body+=ghost_light_reveal('scene-art',w,art_h,[w*.49,art_h*.16,w*.45,art_h*.75],12)
    if mobile:body+=f'<rect y="338" width="600" height="{h-338}" fill="#080D10"/>'
    else:body+='<path d="M0 0H760V650H0Z" fill="url(#readability)"/>'
    values=copy_for(asset,stats)
    for i,value in enumerate(values):
        if i==0:
            body+=text(x,y,value,34 if mobile else 43,'#EDF4F6',True);y+=49
        else:
            rows=wrap(value,43 if mobile else 52)
            body+=lines(value,x,y,43 if mobile else 52,19 if mobile else 21)
            y+=len(rows)*(28 if mobile else 30)+18
    if asset['id']=='05-signals':
        # Data must live inside the source's physical monitor, never across the room.
        bounds=asset['monitor_bounds'];gx=1200*bounds[0];gy=650*bounds[1]+120
        if mobile:gx,gy=28,580
        cell=9 if mobile else 9
        from datetime import date as dte
        start=dte.fromisoformat(stats['days'][0]['date']);start-=timedelta(days=(start.weekday()+1)%7)
        for d in stats['days']:
            n=(dte.fromisoformat(d['date'])-start).days
            cx=gx+(n//7)*cell;cy=gy+(n%7)*cell
            body+=f'<g><title>{d["date"]}: {d["count"]} contributions</title><rect x="{cx}" y="{cy}" width="7" height="7" fill="{["#20333A","#3D6167","#669391","#96B9A4","#D6DFC9"][d["level"]]}"/></g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(asset['scene'])} / cinematic draft</title>{STYLE}<defs><linearGradient id="readability"><stop stop-color="#080D10" stop-opacity=".88"/><stop offset="1" stop-color="#080D10" stop-opacity="0"/></linearGradient><clipPath id="edge"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs><g clip-path="url(#edge)">{body}</g></svg>'''


def build(data):
    issues=check(data)
    if issues:raise ValueError('Quality gate not met:\n'+'\n'.join(issues))
    stats=json.loads((ROOT/'assets/stats/public-snapshot.json').read_text())
    dest=DRAFT/'rendered';dest.mkdir(parents=True,exist_ok=True)
    markup=['# Cinematic v2 — isolated review draft','Working README and Actions are unchanged.']
    for a in data['assets']:
        if not a.get('required',True) and not (ROOT/(a.get('source') or '__missing__')).is_file():continue
        for mobile in [False,True]:
            name=a['id']+('-mobile' if mobile else '')+'.svg'
            svg=draft_svg(a,stats,mobile);(dest/name).write_text(svg,encoding='utf-8')
        markup.append(f'![{a["scene"]}](./rendered/{a["id"]}.svg)')
    (DRAFT/'README.draft.md').write_text('\n\n'.join(markup)+'\n',encoding='utf-8')
    print('Isolated draft built:',DRAFT/'README.draft.md')
    print('No working profile or workflow was changed. Visually inspect compositions, seams, mobile and actual embedded-image behaviour before activation.')


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');parser.add_argument('--import',dest='import_id');parser.add_argument('--source');parser.add_argument('--provenance');parser.add_argument('--build-draft',action='store_true');args=parser.parse_args();data=load()
    if args.import_id:
        if not args.source or not args.provenance:parser.error('--import requires --source and --provenance')
        ingest(data,args.import_id,args.source,args.provenance)
    elif args.build_draft:build(data)
    else:
        issues=check(data)
        print('\n'.join(issues) if issues else 'All required sources are present, reviewed and provenance-recorded.')
        print('Working README remains untouched.')
        return 2 if issues else 0
    return 0


if __name__=='__main__':
    try:sys.exit(main())
    except (ValueError,StopIteration) as error:print(error,file=sys.stderr);sys.exit(2)
