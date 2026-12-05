"""Compact tactical Christmas dossier. Original artwork; no game assets.

Run after update_seasonal.py, or rebuild offline from its public snapshot.
"""
from pathlib import Path
from datetime import datetime,date,timedelta,timezone
from html import escape
from random import Random
from textwrap import wrap
import json

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/winter-ops'
BG, PANEL, RULE, WHITE, SUB, OLIVE, GOLD, RED='#10120F','#191D17','#3D4434','#F0F0DF','#ACB3A0','#A7BA73','#E4B75D','#D3564D'


def text(x,y,s,size=18,c=WHITE,b=False):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="Bahnschrift,Arial Narrow,Arial,sans-serif" font-size="{size}" font-weight="{700 if b else 400}" letter-spacing=".5">{escape(str(s))}</text>'


def rect(x,y,w,h,c=PANEL,stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="{stroke}"/>'


def path(d,c='none',stroke=RULE,sw=1,cls=''):
    return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" class="{cls}"/>'


def circle(x,y,r,c,cls=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" class="{cls}"/>'


def paragraph(x,y,s,columns=68,size=21,colour=WHITE):
    return ''.join(text(x,y+i*(size+9),row,size,colour) for i,row in enumerate(wrap(s,columns)))


def tree(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})">'+path('M0-60L-22-24H-13L-33 8H-23L-44 40H44L23 8H33L13-24H22Z','#283321',OLIVE)+path('M-16-34L0-60L16-34L0-42M-33 28L-24 16L0 24L24 16L33 28','#DCE1D7','none')+rect(-5,40,10,14,'#887254')+circle(0,-67,4,GOLD,'pulse')+'</g>'


def pip(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="idle">'+path('M-24 6V-31L-16-44H16L24-31V6Z','#323C30',OLIVE)+rect(-14,-26,28,29,'#ECEBDD')+rect(-10,-22,20,7,BG)+circle(-6,-18,2,GOLD,'pulse')+circle(6,-18,2,GOLD,'pulse')+path('M-26-34L-11-65H9L25-36Z',RED,RED)+rect(-27,-37,54,7,'#ECEBDD')+circle(13,-62,7,'#ECEBDD')+path('M-30 4H30L24 26H-24Z',BG,OLIVE,2)+text(-11,19,'>_',11,OLIVE,True)+path('M-36 28H36','none',OLIVE,3)+'</g></g>'


def crate(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="idle">'+rect(-33,-20,66,44,'#303727',OLIVE)+path('M-33-7H33M-9-20V24M9-20V24','none',GOLD,3)+path('M0-20Q-36-48-27-20Q-12-8 0-20Q36-48 27-20Q12-8 0-20','none',RED,4)+'</g></g>'


def radar(x,y):
    b=''
    for r in [35,68,101]:b+=f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{RULE}"/>'
    b+=path('M-110 0H110M0-110V110','none',RULE)
    b+='<g class="radar">'+path('M0 0L88-50A101 101 0 0 1 101 0Z',OLIVE,'none')+'</g>'
    for dx,dy in [(-38,-30),(58,29),(-12,63)]:b+=circle(dx,dy,4,GOLD,'pulse')
    return f'<g transform="translate({x} {y})">'+b+'</g>'


def build(mobile=False):
    data=json.loads((ROOT/'assets/stats/public-snapshot.json').read_text())
    W=600 if mobile else 1200
    b='';y=0
    def heading(y,n,title,right=''):
        return rect(0,y,W,50,'#242A20')+rect(0,y,5,50,GOLD)+text(25,y+32,n,17,GOLD,True)+text(76,y+32,title,23,WHITE,True)+(text(W-260,y+32,right,13,SUB) if right and not mobile else '')
    def rule(y):return path(f'M25 {y}H{W-25}','none',RULE)
    # Title screen: snowstorm, winter hills and a recon radar.
    hero=410 if mobile else 370
    b+=text(28,34,'WINTER OPS / CHRISTMAS 2026',17,OLIVE,True)+text(28,62,'PERSONAL DOSSIER // SRI LANKA',13,SUB)
    b+=text(25,133,'THISUL HERATH',49 if mobile else 72,WHITE,True)
    b+=text(28,178 if mobile else 185,'AI / ML RESEARCH & ENGINEERING',20 if mobile else 24,GOLD,True)
    b+=text(28,218,'LLMs  /  RAG  /  AGENTIC AI',19,OLIVE,True)
    b+=text(28,251,'BUILDING INTELLIGENCE. SHIPPING USEFUL IDEAS.',13 if mobile else 17,SUB)
    if mobile:
        b+=pip(477,337,1.1)+tree(367,341,.55)
    else:
        b+=radar(984,180)+pip(827,304,1.1)+tree(1152,296,.7)
    b+=path(f'M0 {hero-46}L{W*.23} {hero-78}L{W*.52} {hero-43}L{W*.78} {hero-72}L{W} {hero-42}V{hero}H0Z','#252E23','none')
    b+=text(28,hero-20,'DECEMBER EDITION  /  KEEP LEARNING. KEEP BUILDING.',13,SUB)
    rng=Random(42)
    for i in range(35):
        x=rng.randrange(W);sy=rng.randrange(hero)
        b+=f'<g class="snow" style="animation-delay:-{i%17}s;--fall:{hero}px">'+circle(x,sy,1.4,'#ECEBDD')+circle(x,sy-hero,1.4,'#ECEBDD')+'</g>'
    y=hero
    # Compact daily countdown, integrated into the title frame.
    today=datetime.now(timezone(timedelta(hours=5,minutes=30))).date();target=date(today.year,12,25)
    if today>target:target=date(today.year+1,12,25)
    days=(target-today).days
    b+=rect(0,y,W,64,'#363221')+text(26,y+26,'CHRISTMAS OBJECTIVE',13,GOLD,True)
    b+=text(26,y+51,'MERRY CHRISTMAS' if days==0 else f'{days:02d} DAYS TO CHRISTMAS',21,WHITE,True)
    b+=text(W-220,y+26,'ASIA/COLOMBO',13,SUB)+text(W-220,y+51,today.isoformat()+' / DAILY',13,SUB);y+=64
    b+=heading(y,'01','OPERATOR PROFILE','AI FIRST / SOFTWARE ENABLED');y+=50
    bio=["IT undergraduate in Sri Lanka with a primary interest in AI and machine learning.","Exploring large language models, retrieval-augmented generation and agentic AI: how models use knowledge, tools and multi-step workflows to solve practical problems.","I build with Python and learn through experimentation. Full-stack web and mobile development help me connect models and APIs to usable interfaces. Java provides my software engineering foundation."]
    for s in bio:
        rows=wrap(s,43 if mobile else 92)
        b+=paragraph(28,y+36,s,43 if mobile else 92,21);y+=len(rows)*30+19
    b+=text(28,y+12,'PRIMARY: AI/ML · LLMs · RAG · AGENTIC AI',17,OLIVE,True);y+=48
    b+=text(28,y,'OPEN TO AI/ML COLLABORATION',16,GOLD,True);y+=28
    b+=heading(y,'02','PROJECT OPERATIONS','THREE REAL BUILDS');y+=50
    entries=[('01','TELCO CUSTOMER CHURN','Customer data → a prediction service.','Data preparation, feature engineering, experiment tracking and API serving, with a container build workflow.','Python / MLflow / FastAPI / Docker / GitHub Actions'),('02','UNIVAULT','A shared home for student knowledge.','Share study notes, review resources, organize collections and form study groups.','React Native / Expo / TypeScript / Node.js / MongoDB'),('03','SHAREBITE LK','Connecting surplus food with people nearby.','A team project for Sri Lankan businesses to list surplus food, with local discovery and reservations before collection deadlines.','React / Vite / Express / MongoDB / JWT')]
    for i,(n,title,tag,desc,stack) in enumerate(entries):
        b+=rect(0,y,W,5,OLIVE if i%2==0 else GOLD)
        b+=text(28,y+38,n+' / '+title,25,WHITE,True)+text(28,y+70,tag,19,GOLD)
        rows=wrap(desc,43 if mobile else 80);b+=paragraph(28,y+106,desc,43 if mobile else 80,20,SUB)
        sy=y+106+len(rows)*29
        stackrows=wrap(stack,49 if mobile else 90)
        b+=paragraph(28,sy,stack,49 if mobile else 90,16,OLIVE)
        if not mobile:
            if i==0:
                b+=path(f'M920 {y+80}H1130','none',OLIVE,2,'transmit')
                for j,name in enumerate(['DATA','MODEL','API']):b+=rect(910+j*76,y+94,66,30,'#293124')+text(917+j*76,y+114,name,12,OLIVE,True)
            elif i==1:
                for j in range(7):b+=rect(926+j*26,y+67+(j%2)*8,18,62-(j%2)*8,[RULE,RED,'#796A42'][j%3])
                b+=path(f'M915 {y+135}H1125','none',GOLD,3,'transmit')
            else:b+=crate(1010,y+110,1)+tree(1120,y+109,.4)
        y=sy+len(stackrows)*25+24
    b+=heading(y,'03','ENGINEERING LOADOUT','TOOLS / NOT RANKS');y+=50
    groups=[('DATA & AI',['Python / R / SQL / scikit-learn / TensorFlow','PyTorch / Keras / Pandas / NumPy / Jupyter','OpenCV / Matplotlib']),('WEB & MOBILE',['JavaScript / TypeScript / Java / C++','React / React Native / Node.js / Express','Spring Boot / HTML / CSS']),('DATABASES & INFRASTRUCTURE',['MongoDB / PostgreSQL / MySQL / Supabase','Docker / Ubuntu']),('DEVELOPER TOOLS',['Git / GitHub Actions / Postman'])]
    if mobile:
        for title,rows in groups:
            b+=text(28,y+32,title,16,GOLD,True);y+=66
            for s in rows:b+=text(28,y,s,17,WHITE);y+=26
            y+=5
    else:
        start=y
        for i,(title,rows) in enumerate(groups):
            x=28+(i%2)*585;sy=start+(i//2)*156
            b+=text(x,sy+32,title,16,GOLD,True)
            for j,s in enumerate(rows):b+=text(x,sy+67+j*27,s,18,WHITE)
        y+=310
    b+=heading(y,'04','LEARNING ROUTE','NO FINAL LEVEL');y+=50
    route=['JAVA FOUNDATIONS','PYTHON & MACHINE LEARNING','WEB & MOBILE','NLP & INTELLIGENT APPS']
    if mobile:
        b+=path(f'M42 {y+20}V{y+144}','none',OLIVE,2,'transmit')
        for i,s in enumerate(route):b+=circle(42,y+25+i*40,4,GOLD)+text(60,y+31+i*40,s,17,WHITE)
        y+=184
    else:
        b+=path(f'M40 {y+36}H1130','none',OLIVE,2,'transmit')
        for i,s in enumerate(route):b+=circle(40+i*285,y+36,4,GOLD)+text(28+i*285,y+73,s,14,WHITE)
        y+=105
    b+=heading(y,'05','MISSION TELEMETRY','REAL PUBLIC GITHUB DATA');y+=50
    for i,(label,n) in enumerate([('PUBLIC REPOS',data['public_repositories']),('STARS / ORIGINAL REPOS',data['stars_original_repos']),('FOLLOWERS',data['followers'])]):
        x=28+i*(W//3)
        b+=text(x,y+30,label,10 if mobile else 14,SUB,True)+text(x,y+74,n,38,GOLD,True)
    y+=105
    b+=text(28,y,'PRIMARY LANGUAGES / REPOSITORY COUNTS',15,OLIVE,True);y+=35
    langs=sorted(data['languages'].items(),key=lambda v:-v[1])[:6];maximum=max(data['languages'].values(),default=1)
    for i,(lang,n) in enumerate(langs):
        x=28 if mobile else 28+(i%2)*585;sy=y+(i if mobile else i//2)*32
        b+=text(x,sy,lang,17,WHITE)+rect(x+192,sy-11,240,6,RULE)+rect(x+192,sy-11,240*n/maximum,6,OLIVE)+text(x+452,sy,n,14,GOLD)
    y+=(6 if mobile else 3)*32
    b+=text(28,y,'Original public repos; detected languages. Not code percentages.',13,SUB);y+=34
    total=sum(d['count'] for d in data['days']);b+=text(28,y,f'{total:,} CONTRIBUTIONS / THE PUBLIC CALENDAR',18,WHITE,True);y+=24
    daysdata=data['days'];start=date.fromisoformat(daysdata[0]['date']);start-=timedelta(days=(start.weekday()+1)%7)
    size=9 if mobile else 20;offset=28
    for d in daysdata:
        delta=(date.fromisoformat(d['date'])-start).days;x=offset+(delta//7)*size;cy=y+(delta%7)*size
        c=['#272F24','#455738','#687D49','#93AB62','#CADB94'][d['level']]
        b+=f'<g><title>{d["date"]}: {d["count"]} contributions</title>'+rect(x,cy,size-3,size-3,c)+'</g>'
    y+=size*7+24
    b+=text(28,y,'LOW '+('— '*4)+' HIGH / EACH SQUARE = ONE DAY',12,SUB);y+=23
    b+=text(28,y,daysdata[0]['date']+' → '+daysdata[-1]['date'],13,SUB);y+=23
    b+=text(28,y,'SNAPSHOT '+data['updated_at'][:16].replace('T',' ')+' UTC',13,SUB);y+=28
    b+=heading(y,'06','ESTABLISH COMMS','COLLABORATION WELCOME');y+=50
    b+=text(28,y+45,'HAVE A CURIOUS PROBLEM?',28,WHITE,True)
    b+=text(28,y+82,"LET'S BUILD SOMETHING USEFUL.",22,GOLD,True)
    b+=text(28,y+117,'THISULH@GMAIL.COM / SRI LANKA',16,OLIVE,True)
    if not mobile:b+=pip(1040,y+95,1)+crate(1135,y+109,.65)
    y+=153
    b+=rect(0,y,W,34,'#2D3226')+text(28,y+22,'WINTER OPS / 2026 / STAY CURIOUS',12,SUB);y+=34
    # Tactical background, faint cartographic grid, and recreated motion system.
    css='''.pulse{animation:pulse 4s ease-in-out infinite}.idle{animation:idle 6s ease-in-out infinite}.radar{opacity:.2;animation:radar 12s linear infinite}.snow{animation:snow 18s linear infinite;opacity:.4}.transmit{stroke-dasharray:7 9;animation:transmit 6s linear infinite}@keyframes pulse{50%{opacity:.35}}@keyframes idle{50%{transform:translateY(-4px)}}@keyframes radar{to{transform:rotate(360deg)}}@keyframes snow{to{transform:translateY(var(--fall))}}@keyframes transmit{to{stroke-dashoffset:-80}}@media(prefers-reduced-motion:reduce){*{animation:none!important}.snow{display:none}}'''
    grid=f'<defs><pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" stroke="{RULE}" stroke-opacity=".13" fill="none"/></pattern><clipPath id="frame"><rect width="{W}" height="{y}"/></clipPath></defs>'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" viewBox="0 0 {W} {y}" role="img" aria-labelledby="title desc"><title id="title">Thisul Herath — Winter Ops dossier</title><desc id="desc">Christmas tactical portfolio. AI/ML, LLMs, RAG and agentic AI first; web and mobile supporting skills. Three projects, engineering toolkit, real GitHub activity and contact information. Expanded accessible text and project links follow the image.</desc>{grid}<style>{css}</style><g clip-path="url(#frame)">{rect(0,0,W,y,BG)}{rect(0,0,W,y,"url(#grid)")}{b}</g></svg>'
    OUT.mkdir(exist_ok=True,parents=True)
    name='dossier-mobile' if mobile else 'dossier'
    (OUT/f'{name}.svg').write_text(svg,encoding='utf-8')
    print(name,W,y)


def generate():build();build(True)
if __name__=='__main__':generate()
