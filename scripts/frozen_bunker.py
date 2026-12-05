"""The Frozen Bunker: matching self-contained SVG environmental floor segments.

Original generated architecture is embedded as compressed JPEG. SVG-native
motion, text, metal structures and data remain deterministic and editable.
"""
from pathlib import Path
from html import escape
from textwrap import wrap
from datetime import date,datetime,timedelta,timezone
from random import Random
import base64,json,re,xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/frozen-bunker'
WHITE,ICE,AMBER,MUTED='#EDF1EA','#A8DDE5','#F0C17C','#BCC9CB'
SECTIONS=[('00-surface',0,320,480),('01-dossier',320,250,460),('02-laboratories',570,225,600),('03-equipment',795,225,420),('04-telemetry',1020,220,540),('05-comms',1240,296,300)]


def t(x,y,s,size=18,c=WHITE,b=False):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{700 if b else 400}">{escape(str(s))}</text>'


def p(x,y,s,columns=49,size=19,c=WHITE):
    return ''.join(t(x,y+i*(size+8),v,size,c) for i,v in enumerate(wrap(s,columns)))


def path(d,stroke=ICE,width=2,fill='none',cls=''):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" class="{cls}"/>'


def rect(x,y,w,h,fill,rx=0,opacity=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" opacity="{opacity}"/>'


def circle(x,y,r,fill,cls=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" class="{cls}"/>'


STYLE='''
.glow{animation:glow 6s ease-in-out infinite}.steam{animation:steam 8s ease-out infinite}.beam{animation:beam 20s ease-in-out infinite alternate;transform-origin:900px 80px}.lights{animation:glow 7s ease-in-out infinite}.ornament{animation:sway 9s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center top}.signal{stroke-dasharray:4 12;animation:signal 6s linear infinite}.fox{animation:fox 22s ease-in-out infinite}.bear{animation:bear 24s ease-in-out infinite}.blink{animation:blink 8s infinite}.snow{animation:snow linear infinite}.footprints{animation:glow 12s ease-in-out infinite}.tree-light{animation:tree 14s ease-in-out infinite}
@keyframes glow{50%{opacity:.35}}@keyframes steam{0%{opacity:0;transform:translateY(0)}30%{opacity:.35}100%{opacity:0;transform:translateY(-36px)}}@keyframes beam{to{transform:rotate(16deg)}}@keyframes sway{to{transform:rotate(8deg)}}@keyframes signal{to{stroke-dashoffset:-96}}@keyframes fox{0%,15%,100%{transform:translateX(0)}60%,70%{transform:translateX(115px)}}@keyframes bear{0%,10%,75%,100%{opacity:0}25%,55%{opacity:.7}}@keyframes blink{0%,40%,45%,100%{opacity:1}42%{opacity:.2}}@keyframes snow{to{transform:translate(10px,var(--fall))}}@keyframes tree{0%,100%{opacity:.2}60%,80%{opacity:1}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.snow,.beam,.steam,.car{display:none}}
'''


def heading(n,title,sub):
    return t(214,50,n+' / '+sub,13,ICE,True)+t(211,86,title,29,WHITE,True)


def elevator(start,h,total):
    # Shared absolute shaft coordinates align across all floor boundaries.
    b=rect(85,0,81,h,'#101A21',24,.75)
    b+=path(f'M94 0V{h}M155 0V{h}','#74868D',2)+path(f'M124 0V{h}','#A3B4BA',1)
    for y in range(0,h,36):b+=path(f'M87 {y}H94M155 {y}H162','#667A85',1)
    car=rect(99,0,50,75,'url(#metal)',10)+rect(104,10,40,48,'#102D3A',8)+circle(124,65,3,AMBER,'glow')
    car+='<g>'+rect(105,12,19,44,'#6E858F',4,.8)+'<animateTransform attributeName="transform" type="translate" values="0 0;-12 0;-12 0;0 0" keyTimes="0;.25;.65;1" dur="12s" repeatCount="indefinite"/></g>'
    car+='<g>'+rect(125,12,19,44,'#6E858F',4,.8)+'<animateTransform attributeName="transform" type="translate" values="0 0;12 0;12 0;0 0" keyTimes="0;.25;.65;1" dur="12s" repeatCount="indefinite"/></g>'
    b+=f'<g transform="translate(0 {-start})"><g class="car">{car}<animateTransform attributeName="transform" type="translate" values="0 50;0 {total-110};0 50" dur="64s" repeatCount="indefinite"/></g></g>'
    return b


def fox(x,y):
    b='<ellipse cx="-9" cy="17" rx="35" ry="5" fill="#10171B" opacity=".4"/>'
    b+=path('M-19 7C-37 3-47-10-56-3C-52 15-32 19-17 12M-23 6C-24-8-6-9 4-3L13-7L17-19L23-10L29-16L29-3L37 3L29 8L16 7L7 13H-13Z','none',0,'#B8C3BA')
    b+=path('M-13 8L-15 18M4 9L7 18M22 6L20 16','#9CA99F',3)+circle(29,-1,1.2,'#21333A')+circle(37,3,1.5,'#21333A')
    return f'<g transform="translate({x} {y})"><g class="fox">{b}</g></g>'


def contents(name,data,h):
    b=''
    if name=='00-surface':
        b+=path('M900 75L410 320L1180 305Z','none',0,'url(#search)','beam')
        b+=rect(0,0,810,480,'url(#surfaceShade)')
        b+=t(45,48,'CHRISTMAS 2026 / A FIELD STATION BELOW THE SNOW',14,ICE,True)
        b+=t(42,112,'THE FROZEN',55,WHITE,True)+t(42,172,'BUNKER',55,WHITE,True)
        b+=t(46,221,'THISUL HERATH',29,AMBER,True)
        b+=t(46,257,'AI/ML · LLMs · RAG · AGENTIC AI',20,WHITE,True)
        b+=t(46,290,'Intelligent ideas. Real software. Deeper exploration.',17,MUTED)
        today=datetime.now(timezone(timedelta(hours=5,minutes=30))).date();target=date(today.year,12,25)
        if target<today:target=date(today.year+1,12,25)
        s='MERRY CHRISTMAS' if today==target else f'{(target-today).days} DAYS UNTIL CHRISTMAS'
        b+=t(46,337,s,20,AMBER,True)+t(46,367,f'ASIA/COLOMBO · {today} · DAILY UPDATE',12,MUTED)
        rng=Random(10)
        for i in range(58):
            x=rng.randrange(1200);y=rng.randrange(480);r=1+i%3*.6;dur=15+i%3*8
            b+=f'<g class="snow" style="--fall:480px;animation-duration:{dur}s;animation-delay:-{i%15}s">'+circle(x,y,r,'#EDF7FF')+circle(x,y-480,r,'#EDF7FF')+'</g>'
        for i in range(7):b+=f'<ellipse cx="{720+i*29}" cy="{418+(i%2)*7}" rx="3" ry="5" fill="#8EADB9" class="footprints" style="animation-delay:-{i}s"/>'
    elif name=='01-dossier':
        b+=heading('−01','The operator dossier','IDENTITY / RESEARCH INTERESTS')
        b+=p(214,125,"I'm Thisul Herath, an IT undergraduate in Sri Lanka focused on AI and machine learning.",48,20)
        b+=p(214,212,'My main interests are LLMs, RAG and agentic AI: connecting knowledge, tools and multi-step reasoning to practical problems.',49,19)
        b+=p(214,320,'Python experimentation comes first. Full-stack web and mobile skills help me turn AI ideas into usable applications; Java underpins that software work.',49,18)
        # Frosted observation glass, with an occasional polar-bear visitor.
        b+=f'<g class="bear"><ellipse cx="1020" cy="190" rx="45" ry="70" fill="#D8E7EA"/><ellipse cx="994" cy="130" rx="40" ry="28" fill="#D8E7EA"/>{circle(966,132,5,"#425764")}{circle(1014,110,9,"#D8E7EA")}</g>'
    elif name=='02-laboratories':
        b+=heading('−02','Project laboratories','THREE CONNECTED EXPERIMENTS')
        entries=[('Telco Customer Churn','Data preparation, feature engineering, experiment tracking and API serving, with a container workflow.','Python · MLflow · FastAPI · Docker · GitHub Actions'),('UniVault','A mobile home for study notes, resource reviews, collections and study groups.','React Native · Expo · TypeScript · Node.js · MongoDB'),('ShareBite LK','A Sri Lankan team project for surplus food listings, local discovery and reservations before collection deadlines.','React · Vite · Express · MongoDB · JWT')]
        for i,(title,desc,stack) in enumerate(entries):
            y=123+i*154;b+=t(214,y,title,23,AMBER,True)+p(214,y+29,desc,53,17)+p(214,y+109,stack,63,13,ICE)
        # Three different physical instrument systems, not project cards.
        b+=path('M862 174L978 209L1120 160',ICE,2,'none','signal')
        for x,y in [(862,174),(978,209),(1120,160)]:b+=circle(x,y,4,ICE,'glow')
        for i in range(4):
            b+=f'<g transform="translate({860+i*55} 296)"><g class="ornament">'+rect(0,0,17,23,'#BDD5CB',2,.65)+path('M3 7H13M3 12H11','#264954',1)+'</g></g>'
        b+=path('M855 462Q945 390 1114 446M861 400Q990 497 1123 396',AMBER,2,'none','signal')
        b+=fox(924,518)
    elif name=='03-equipment':
        b+=heading('−03','Engineering stores','TOOLS / PLATFORMS / FOUNDATIONS')
        groups=[('DATA & AI',['Python · R · SQL · scikit-learn · TensorFlow','PyTorch · Keras · Pandas · NumPy · Jupyter','OpenCV · Matplotlib']),('WEB & MOBILE',['JavaScript · TypeScript · Java · C++','React · React Native · Node.js · Express','Spring Boot · HTML · CSS']),('STORAGE & DELIVERY',['MongoDB · PostgreSQL · MySQL · Supabase','Docker · Ubuntu · Git · GitHub Actions · Postman'])]
        for i,(title,rows) in enumerate(groups):
            y=119+i*96;b+=t(214,y,title,13,AMBER,True)
            for j,s in enumerate(rows):b+=t(214,y+25+j*23,s,16,WHITE)
        b+=fox(769,365)
        for i in range(3):b+=path(f'M{953+i*28} 252Q{940+i*28} 236 {955+i*28} 215','#E0E5DF',3,'none','steam')
    elif name=='04-telemetry':
        b+=heading('−04','The server control room','REAL PUBLIC GITHUB ACTIVITY')
        for i,(label,value) in enumerate([('PUBLIC REPOS',data['public_repositories']),('STARS / ORIGINAL REPOS',data['stars_original_repos']),('FOLLOWERS',data['followers'])]):
            x=214+i*246;b+=t(x,121,label,12,MUTED,True)+t(x,161,value,31,AMBER,True)
        langs=sorted(data['languages'].items(),key=lambda v:-v[1])[:6]
        for i,(lang,value) in enumerate(langs):b+=t(214+(i%3)*246,204+(i//3)*27,f'{lang} / {value} repos',16,WHITE)
        b+=t(214,263,'PRIMARY LANGUAGES: ORIGINAL PUBLIC REPO COUNTS, NOT CODE SHARE.',11,MUTED)
        b+=t(214,299,f'{sum(d["count"] for d in data["days"]):,} contributions in the displayed calendar',20,AMBER,True)
        start=date.fromisoformat(data['days'][0]['date']);start-=timedelta(days=(start.weekday()+1)%7)
        colours=['#1D3540','#37626A','#5A9095','#85BDB7','#C9E7D4']
        for day in data['days']:
            n=(date.fromisoformat(day['date'])-start).days;x=214+(n//7)*17.3;y=317+(n%7)*17
            b+=f'<g><title>{day["date"]}: {day["count"]} contributions</title>'+rect(x,y,13,13,colours[day['level']],2)+'</g>'
        b+=t(214,464,'One square = one day · GitHub intensity: low → high',12,MUTED)
        b+=t(214,487,data['days'][0]['date']+' → '+data['days'][-1]['date']+' / '+data['updated_at'][:16].replace('T',' ')+' UTC',12,MUTED)
        for i in range(3):b+=path(f'M{900+i*64} 95V267',ICE,2,'none','signal')
    else:
        b+=heading('−05','The Christmas comms lounge','COLLABORATION / CONVERSATION')
        b+=t(214,131,'Have a curious problem?',28,WHITE,True)+t(214,170,"Let's build something useful.",26,AMBER,True)
        b+=t(214,214,'AI/ML collaborations · Practical intelligent applications',16,WHITE)
        b+=t(214,251,'THISULH@GMAIL.COM / SRI LANKA',15,ICE,True)
        for i in range(7):b+=circle(821+(i%3)*16,72+i*19,3,AMBER,'tree-light')
        b+=f'<g transform="translate(1020 62)"><g class="ornament">{path("M0 0V21",AMBER,1)}{circle(0,25,5,"#C76257")}</g></g>'
    return b


def generate():
    OUT.mkdir(exist_ok=True,parents=True)
    data=json.loads((ROOT/'assets/stats/public-snapshot.json').read_text())
    art=base64.b64encode((OUT/'environment.jpg').read_bytes()).decode()
    total=sum(s[3] for s in SECTIONS[1:]);start=0
    for index,(name,source_y,source_h,h) in enumerate(SECTIONS):
        image=f'<svg x="0" y="0" width="1200" height="{h}" viewBox="0 {source_y} 1024 {source_h}" preserveAspectRatio="none"><image width="1024" height="1536" href="data:image/jpeg;base64,{art}"/></svg>'
        defs='''<defs><linearGradient id="surfaceShade"><stop stop-color="#081423" stop-opacity=".92"/><stop offset=".65" stop-color="#081423" stop-opacity=".5"/><stop offset="1" stop-color="#081423" stop-opacity="0"/></linearGradient><linearGradient id="wallShade"><stop stop-color="#08111A" stop-opacity=".2"/><stop offset=".16" stop-color="#08111A" stop-opacity=".84"/><stop offset=".57" stop-color="#08111A" stop-opacity=".84"/><stop offset=".76" stop-color="#08111A" stop-opacity=".05"/></linearGradient><linearGradient id="metal"><stop stop-color="#22333F"/><stop offset=".5" stop-color="#7C9198"/><stop offset="1" stop-color="#1D2C35"/></linearGradient><linearGradient id="search"><stop stop-color="#E8E6D6" stop-opacity=".18"/><stop offset="1" stop-color="#E8E6D6" stop-opacity="0"/></linearGradient></defs>'''
        body=image
        if index:
            body+=rect(0,0,1200,h,'url(#wallShade)')
            # Matching physical structural joins, cabling and ventilation edges.
            body+=path(f'M53 0Q165 28 211 0H1160M52 {h}Q166 {h-25} 211 {h}H1160','#53656D',5)
            body+=path(f'M183 0V{h}','#A2B3AF',2)+path(f'M174 0V{h}','#243740',5)
            body+=elevator(start,h,total);start+=h
        body+=contents(name,data,h)
        outline=f'M0 0H1200V{h}H0Z'
        if index==0:outline=f'M28 0H1172Q1200 0 1200 28V{h}H0V28Q0 0 28 0Z'
        if index==len(SECTIONS)-1:outline=f'M0 0H1200V{h-28}Q1200 {h} 1172 {h}H28Q0 {h} 0 {h-28}Z'
        clipping=f'<defs><clipPath id="outer"><path d="{outline}"/></clipPath></defs>'
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}" role="img" aria-labelledby="title desc"><title id="title">The Frozen Bunker / {name}</title><desc id="desc">Original cinematic cutaway architecture with animated physical equipment. Full professional text and working links are in the README text edition.</desc>{defs}{clipping}<style>{STYLE}</style><g clip-path="url(#outer)">{body}</g></svg>'
        destination=OUT/f'{name}.svg'
        if not destination.exists() or destination.read_text(encoding='utf-8')!=svg:
            destination.write_text(svg,encoding='utf-8')
        # Preserve the scene geometry at half-width, but keep the type full-size.
        # This provides a genuinely readable narrow edition without site CSS.
        texts=re.findall(r'<text\b[^>]*>.*?</text>',body,flags=re.S)
        graphics=re.sub(r'<text\b[^>]*>.*?</text>','',body,flags=re.S)
        # Counter horizontal scene compression for anatomically proportioned operators.
        graphics=re.sub(r'(data-operator="[^"]+" transform="translate\()([\d.]+)( [\d.]+\) scale\()([\d.]+)(\)")',lambda m:m[1]+str(float(m[2])-40)+m[3]+f'{float(m[4])*1.6:g} {float(m[4]):g}'+m[5],graphics)
        mobile_text=[]
        for node in texts:
            node=re.sub(r'x="([\d.]+)"',lambda m:f'x="{float(m[1])/2:g}"',node,count=1)
            node=re.sub(r'font-size="([\d.]+)"',lambda m:f'font-size="{min(float(m[1]),28):g}"',node)
            if name=='04-telemetry':
                node=node.replace('Jupyter Notebook /','Notebook /').replace('JavaScript /','JS /').replace('TypeScript /','TS /')
                node=node.replace('font-size="16"','font-size="13"').replace('font-size="12"','font-size="10"').replace('font-size="11"','font-size="9"')
            if name=='04-road-ahead':
                node=node.replace('LLMs / RAG / AGENTS','LLMs / RAG').replace('CURRENT EXPLORATION','EXPLORING AGENTS')
            mobile_text.append(node)
        mobbody=f'<g transform="scale(.5 1)">{graphics}</g>'+''.join(mobile_text)
        mobclip=f'<defs><clipPath id="mobileOuter"><path d="{outline}" transform="scale(.5 1)"/></clipPath></defs>'
        mob=f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="{h}" viewBox="0 0 600 {h}" role="img" aria-labelledby="title desc"><title id="title">The Frozen Bunker narrow edition / {name}</title><desc id="desc">Readable portrait edition; full selectable professional text follows.</desc>{defs}{mobclip}<style>{STYLE}</style><g clip-path="url(#mobileOuter)">{mobbody}</g></svg>'
        destination=OUT/f'{name}-mobile.svg'
        if not destination.exists() or destination.read_text(encoding='utf-8')!=mob:
            destination.write_text(mob,encoding='utf-8')
    print('Built',len(SECTIONS),'connected Frozen Bunker scenes from snapshot',data['updated_at'])


if __name__=='__main__':generate()
