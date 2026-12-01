"""Seasonal scene library. SVG images contain CSS animation, never JavaScript."""
from pathlib import Path
from html import escape
from random import Random
import re
from textwrap import wrap as wrap_words

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'christmas'
NAVY, PINE, MINT, RED, GOLD, SNOW = '#080F1C', '#112B26', '#65E8C5', '#E34D59', '#F4D58D', '#EAF7FF'
INK, MUTED, LINE = '#14283A', '#A7BFCD', '#335466'


def t(x,y,s,size=20,color=SNOW,bold=False,mono=False):
    return f'<text x="{x}" y="{y}" font-family="{("Consolas,monospace" if mono else "Arial,Helvetica,sans-serif")}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{escape(str(s))}</text>'


def r(x,y,w,h,c,rx=0,stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" stroke="{stroke}"/>'


def path(d,c='none',stroke=MINT,sw=2,cls=''):
    return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{sw}" class="{cls}"/>'


def circ(x,y,rad,c,cls=''):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" class="{cls}"/>'


def wrap(x,y,scale,body,cls=''):
    return f'<g transform="translate({x} {y}) scale({scale})"><g class="{cls}">{body}</g></g>'


CSS = '''
 .float{animation:float 7s ease-in-out infinite}.blink{animation:blink 7.7s infinite;transform-box:fill-box;transform-origin:center}
 .lights{animation:glow 4.7s ease-in-out infinite}.aurora{animation:aurora 16s ease-in-out infinite alternate}
 .aurora2{animation-delay:-7s}.snow{animation:fall linear infinite}.stars{animation:glow 6.3s ease-in-out infinite}
 .sleigh{animation:fly 32s linear infinite}.orbit{animation:orbit 52s linear infinite;transform-origin:840px 180px}
 .tail{animation:wag 4.3s ease-in-out infinite;transform-box:fill-box;transform-origin:left bottom}
 .peek{animation:peek 13s ease-in-out infinite}.typing{animation:type 1.3s ease-in-out infinite alternate}
 .steam{animation:steam 4s ease-out infinite}.scan{animation:scan 6s ease-in-out infinite alternate}
 .walk{animation:walk 20s ease-in-out infinite}.snooze{animation:sleep 12s ease-in-out infinite}
 .msg-a{animation:message 12s infinite}.msg-b{animation:message 12s -6s infinite;opacity:0}
 .signal{stroke-dasharray:5 10;animation:signal 5s linear infinite}.cursor{animation:glow 2s infinite}
 @keyframes float{50%{transform:translateY(-7px)}}@keyframes blink{0%,44%,48%,100%{transform:scaleY(1)}46%{transform:scaleY(.1)}}
 @keyframes glow{50%{opacity:.35}}@keyframes aurora{to{transform:translate(12px,22px);opacity:.6}}
 @keyframes fall{to{transform:translate(12px,var(--fall))}}@keyframes fly{0%,72%{transform:translateX(-340px);opacity:0}74%{opacity:1}97%{opacity:1}100%{transform:translateX(1220px);opacity:0}}
 @keyframes orbit{to{transform:rotate(360deg)}}@keyframes wag{50%{transform:rotate(-15deg)}}
 @keyframes peek{0%,20%,70%,100%{transform:translateY(0)}35%,55%{transform:translateY(19px)}}
 @keyframes type{to{transform:translateY(3px)}}@keyframes steam{0%{opacity:0;transform:translateY(0)}30%{opacity:.6}100%{opacity:0;transform:translateY(-20px)}}
 @keyframes scan{to{transform:translateY(38px)}}@keyframes walk{0%,100%{transform:translateX(0)}50%{transform:translateX(32px)}65%{transform:translate(32px,-9px)}70%{transform:translate(32px,7px)}80%{transform:translate(32px,0)}}
 @keyframes sleep{0%,65%,100%{transform:scaleY(1)}75%,85%{transform:scaleY(.85)}}
 @keyframes message{0%,40%{opacity:1}45%,100%{opacity:0}}@keyframes signal{to{stroke-dashoffset:-60}}
 @media(prefers-reduced-motion:reduce){*{animation:none!important}.snow,.sleigh,.steam,.msg-b{display:none}}
'''


def write(name,h,title,body,desc='',folder='christmas',width=1200,background=True):
    dest=ROOT/'assets'/folder
    dest.mkdir(parents=True,exist_ok=True)
    defs=f'''<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="{NAVY}"/><stop offset="1" stop-color="#142E40"/></linearGradient>
    <linearGradient id="aurora"><stop stop-color="{MINT}" stop-opacity="0"/><stop offset=".5" stop-color="{MINT}" stop-opacity=".45"/><stop offset="1" stop-color="#A8A2EC" stop-opacity="0"/></linearGradient>
    <clipPath id="frame"><rect width="{width}" height="{h}" rx="20"/></clipPath></defs>'''
    bg=r(0,0,width,h,'url(#sky)') if background else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{h}" viewBox="0 0 {width} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc or title)}</desc>{defs}<style>{CSS}</style><g clip-path="url(#frame)">{bg}{body}</g></svg>'
    light={NAVY:'#E4F1F8',INK:'#F5FAFC',PINE:'#D8E9DF',MINT:'#126957',GOLD:'#83551C',SNOW:'#183A4C',MUTED:'#406072',LINE:'#9CBBCB','#142E40':'#CEE2ED','#1E3D50':'#B9D3DF','#493B39':'#E5D7C6'}
    day=re.sub(r'#[0-9A-Fa-f]{6}',lambda m:light.get(m.group().upper(),m.group()),svg)
    # Literal whites belong to snow, fur and pixel highlights in both appearances.
    for suffix,data in [('',svg),('-day',day)]:
        (dest/f'{name}{suffix}.svg').write_text(data,encoding='utf-8')


def sky(h,land=True):
    b=path('M-80 95Q230-35 480 99T1280 40','none','url(#aurora)',85,'aurora')
    b+=path('M-50 150Q350 4 670 148T1280 105','none','url(#aurora)',42,'aurora aurora2')
    rng=Random(26)
    for i in range(40): b+=circ(rng.randrange(20,1180),rng.randrange(20,max(21,h-90)),rng.choice([1,1.5,2]),'#D1E9F6','stars' if i%3==0 else '')
    b+=circ(1090,82,34,'#F3E9C9')+circ(1099,73,31,'#142E40')
    if land:
        b+=path(f'M0 {h-100}L160 {h-220}L320 {h-105}L510 {h-190}L760 {h-90}L950 {h-200}L1200 {h-100}V{h}H0Z','#1E3D50','none')
        b+=path(f'M0 {h-55}Q200 {h-100} 430 {h-42}T1200 {h-60}V{h}H0Z','#D8EAF2','none')
    return b


def snow(h):
    rng=Random(h)
    b=''
    for i in range(60):
        x=rng.randrange(1200);y=rng.randrange(h);dur=14+(i%3)*9;rad=[1,1.7,2.5][i%3]
        b+=f'<g class="snow" style="--fall:{h}px;animation-duration:{dur}s;animation-delay:-{rng.randrange(dur)}s" opacity="{.25+(i%3)*.15}">{circ(x,y,rad,"#FFFFFF")}{circ(x,y-h,rad,"#FFFFFF")}</g>'
    return '<g aria-hidden="true">'+b+'</g>'


def tree(x,y,s=1):
    b=r(-5,20,10,20,'#8D654C')+path('M0-80L-23-41H-13L-36 0H-24L-47 29H47L24 0H36L13-41H23Z',PINE,'#4B896D')
    b+=path('M-17-51L0-80L17-51L0-57ZM-27-14L-20-27L0-20L20-27L27-14L0-8ZM-38 16L-30 5L0 14L30 5L38 16L0 24Z','#F1FAFF','none')
    for a,c in [(-10,-35),(16,-5),(-23,12),(21,21)]:b+=circ(a,c,3,RED if a<0 else '#F4D58D','lights')
    b+=path('M0-96L4-86L14-85L6-78L9-68L0-73L-9-68L-6-78L-14-85L-4-86Z','#F4D58D','none','stars')
    return wrap(x,y,s,b)


def lights(x,y,w):
    b=path(f'M0 0Q{w/4} 27 {w/2} 0T{w} 0','none','#5E8C78')
    for i in range(0,w,30):b+=circ(i,8+(i//30%2)*5,3,[RED,'#F4D58D',MINT][i//30%3],'lights').replace('class="lights"',f'class="lights" style="animation-delay:-{i/43:.2f}s"')
    return wrap(x,y,1,b)


def pip(x,y,s=1):
    b=path('M-21-8V-35H-16V-44H-7V-49H8V-44H18V-34H23V-7Z','#253747','none')
    b+=r(-13,-35,27,35,'#F1FAFF')+r(-25,-7,18,6,'#F4D58D')+r(9,-7,18,6,'#F4D58D')
    b+='<g class="blink">'+r(-10,-33,4,5,'#102131')+r(7,-33,4,5,'#102131')+'</g>'
    b+=r(-4,-25,11,5,'#F4D58D')+r(-19,-20,39,6,RED)+r(12,-14,6,15,RED)
    b+=path('M-22-48H18L8-66H-3L-13-55H-22Z',RED,'none')+r(-23,-49,43,6,'#F1FAFF')+r(16,-54,9,9,'#F1FAFF')
    b+='<g class="typing">'+r(-24,-13,13,6,'#253747')+r(14,-13,13,6,'#253747')+'</g>'
    b+=path('M-24-8H24L20 12H-20Z','#335466',MINT)+r(-30,12,60,4,LINE)+t(-8,6,'>_',9,MINT,True,True)
    b+=r(32,-6,13,15,RED,2)+path('M45-3Q57-4 51 5H45','none',GOLD,2)+path('M37-10Q29-18 38-23','none','#FFFFFF',2,'steam')
    return wrap(x,y,s,b,'peek')


def nova(x,y,s=1):
    b='<g class="tail">'+path('M13 0L40-20L47-17L45-3L25 12Z','#F1FAFF','none')+path('M38-18L47-17L45-3L36 1Z','#AAC8D8','none')+'</g>'
    b+=path('M-22 4L-26-15L-21-36L-10-23H4L14-37L18-14L11 5Z','#F1FAFF','none')
    b+=path('M-22-16L-19-27L-13-19ZM6-20L12-29L14-17Z','#E2A4A6','none')
    b+='<g class="blink">'+r(-17,-12,4,4,'#102131')+r(4,-12,4,4,'#102131')+'</g>'+r(-7,-5,5,4,'#102131')
    b+=r(-20,6,38,12,'#F1FAFF')+r(-18,18,8,7,'#F1FAFF')+r(6,18,8,7,'#F1FAFF')+r(-22,3,37,6,RED)+r(7,7,6,15,RED)
    return wrap(x,y,s,b,'walk')


def byte_cat(x,y,s=1):
    b=path('M-30 14Q-48 12-41-6Q-34-17-25-8','none',GOLD,7)
    b+=path('M-28 16V-8L-22-24L-11-13H9L20-24L25-5V17Z','#B9C7D6','none')
    b+='<g class="msg-a">'+r(-18,-2,7,3,'#102131')+r(6,-2,7,3,'#102131')+'</g><g class="msg-b">'+r(-17,-5,5,7,'#102131')+r(7,-5,5,7,'#102131')+'</g>'+r(-3,5,4,3,RED)
    b+=t(26,-20,'z z',16,GOLD,False,True)
    return wrap(x,y,s,b,'snooze')


def orbit_robot(x,y,s=1):
    b=path('M0-30V-44','none',MINT,3)+circ(0,-45,4,RED,'lights')+r(-25,-28,50,42,'#B4D8E1',5)+r(-20,-20,40,22,NAVY,3)
    b+='<g class="blink">'+r(-13,-14,8,8,MINT)+r(6,-14,8,8,MINT)+'</g>'+r(-17,18,34,22,LINE,4)
    b+=path('M-23 23L-36 32M23 23L36 13','none',MINT,5)+r(-21,9,43,6,RED)+r(13,14,5,12,RED)
    return wrap(x,y,s,b,'float')


def rudy(x,y,s=1):
    b=path('M-25 12V-8H7V-25H25V4L15 10H-8V26H-15V12M9 10V26H16V10','#B98D68','none')
    b+=path('M11-23L5-36V-44M5-35L-3-40M21-23L29-37V-44M29-36L37-42','none','#CDA77D',4)+circ(25,-17,4,RED,'lights')+r(16,-23,3,3,'#102131')
    b+=r(-26,-25,29,20,RED)+path('M-12-25V-5M-26-15H3','none',GOLD,3)
    return wrap(x,y,s,b,'walk')


def header(k,title,sub=''):
    return t(38,42,k,14,MINT,True,True)+t(36,88,title,34,SNOW,True)+(t(38,121,sub,18,MUTED) if sub else '')


def hero():
    b=sky(650)
    b+=t(38,53,'CHRISTMAS 2026 / FIELD STATION 05:30',15,MINT,True,True)
    b+=t(34,116,'THE NORTH POLE',48,SNOW,True)+t(34,167,'ORBITAL LAB',48,SNOW,True)
    b+=t(38,229,'THISUL HERATH',37,GOLD,True)
    b+=t(38,271,'Building intelligence.',27,SNOW,True)+t(38,306,'Spreading Christmas magic.',27,SNOW,True)
    b+=t(38,348,'AI/ML · Python · Full-stack · Mobile',21,MUTED)
    b+=r(38,379,492,119,PINE,9,LINE)
    for i,s in enumerate(['CHRISTMAS MODE: ONLINE','AI LAB: OPERATIONAL','CURIOSITY: UNLIMITED']):b+=circ(58,405+i*30,3,MINT,'lights')+t(72,411+i*30,s,17,MINT,False,True)
    b+=t(38,535,'SRI LANKA / IT UNDERGRADUATE',15,MUTED,False,True)
    # Observatory: a dome, warm windows, landing platform and instrument mast.
    b+=path('M635 440V383Q635 297 737 297Q839 297 839 383V440Z',INK,LINE,3)
    b+=path('M640 376Q737 228 834 376Z',PINE,MINT,2)+path('M737 297V372M662 346H812','none',LINE)
    for x in [659,711,763]:b+=r(x,388,37,36,'#F4D58D',3)+path(f'M{x+18} 388V424','none',INK)
    b+=r(614,440,246,18,LINE,5)+r(884,376,144,85,INK,7,LINE)+r(902,394,43,38,'#F4D58D',2)+r(961,394,43,38,MINT,2)
    b+=path('M1016 375V294L1052 274M1015 318L993 303','none',MINT,4)+circ(1053,273,8,MINT,'lights')+lights(640,376,180)
    b+=tree(1115,499,.9)+tree(595,477,.65)+pip(840,541,1.3)+nova(1054,558,1.1)
    b+=path('M0 609Q210 565 410 608T780 602T1200 606V650H0Z','#EAF5FC','none')
    b+=t(44,625,'PIP / AI ENGINEER',13,'#244857',True,True)+t(818,625,'NOVA / FIELD EXPLORER',13,'#244857',True,True)
    b+='<g class="orbit">'+r(827,98,26,25,LINE,2)+r(790,101,31,19,MINT)+r(859,101,31,19,MINT)+'</g>'
    santa=r(16,-34,25,26,RED,3)+circ(28,-45,10,'#E4B897')+path('M19-43L28-27L38-43Z','#F1FAFF','none')+path('M16-53L28-69L41-53Z',RED,'none')+r(16,-54,25,4,'#F1FAFF')
    b+='<defs><clipPath id="flight-lane"><rect x="560" y="95" width="640" height="160"/></clipPath></defs><g clip-path="url(#flight-lane)"><g transform="translate(0 195)"><g class="sleigh">'+wrap(60,0,.65,path('M0 0H50V-25H60V10H10Q0 10-8 20H65','none',RED,8)+santa)+rudy(170,5,.7)+rudy(245,5,.7)+'</g></g></g>'
    write('hero',650,'Thisul Herath — The North Pole Orbital Lab',b+snow(650),'Christmas 2026. Building intelligence. Spreading Christmas magic. AI/ML, Python, full-stack and mobile development. Penguins, foxes, a research station and Santa in an animated winter world.')


def station():
    b=header('01 / INSIDE THE LAB','The Research Station.','From an experiment to something people can use.')
    b+=path('M22 160H1178V465Q940 445 790 470T22 470Z',PINE,LINE)
    b+=r(46,180,669,249,NAVY,8,LINE)+t(66,211,'thisul@north-pole:~$',17,MINT,True,True)
    for i,s in enumerate(['IT undergraduate based in Sri Lanka.','Primary focus: AI/ML and Python.','Exploring LLMs, RAG and agentic AI.','Also building web and mobile apps.']):b+=t(66,252+i*36,s,21,SNOW)
    b+=t(66,407,'> experiment → API → interface _',18,GOLD,False,True)
    b+='<g class="cursor">'+r(421,393,9,17,MINT)+'</g>'
    b+=r(755,180,394,175,NAVY,42,LINE)+path('M768 245Q880 198 1135 250','none','url(#aurora)',42,'aurora')
    for i in range(12):b+=circ(779+i*30,210+(i*29)%100,1.8,'#FFFFFF','stars')
    b+=r(749,391,259,14,'#8D654C',3)+r(766,405,12,61,LINE)+r(976,405,12,61,LINE)+pip(857,375,1.1)+tree(1095,424,.55)
    b+=r(941,285,77,67,INK,5,LINE)+path('M948 338L961 324L975 331L988 307L1008 300','none',MINT,2,'signal')
    b+='<g class="msg-a">'+t(768,452,'PIP: print("hello, winter")',14,MINT,False,True)+'</g><g class="msg-b">'+t(768,452,'PIP: model.fit(curiosity)',14,GOLD,False,True)+'</g>'
    write('station',490,'The Research Station — about Thisul',b+snow(490))


def workshop():
    b=header('02 / SANTA\'S PROJECT WORKSHOP','Three problems. One builder\'s instinct.','Real projects, wrapped in a little winter imagination.')+rudy(1058,96,1.1)
    write('workshop',155,"Santa's Project Workshop",b)
    b=header('WORKSHOP / 01','Telco Customer Churn','From customer data to a prediction service.')
    b+=t(38,164,'Data preparation · Feature engineering',20,MUTED)+t(38,195,'Experiment tracking · API serving',20,MUTED)
    b+=t(38,242,'Python · MLflow · FastAPI',19,GOLD)+t(38,272,'Docker · GitHub Actions',19,GOLD)
    b+=path('M605 175H1120','none',MINT,3,'signal')
    for x,label in [(630,'DATA'),(821,'MODEL'),(1012,'API')]:
        b+=r(x-22,140,117,76,PINE,12,LINE)+t(x-6,185,label,17,MINT,True,True)
    b+=orbit_robot(867,297,.8)+path('M670 256V303H785M961 302H1100V254','none',LINE,2,'signal')
    b+=t(38,324,'A pipeline built for the next step.',18,SNOW)+path('M0 362Q180 332 380 362T800 361T1200 361V390H0Z','#D8EAF2','none')
    write('project-churn',390,'Telco Customer Churn — AI pipeline',b+snow(390),folder='projects')
    b=header('WORKSHOP / 02','UniVault','A shared home for student knowledge.')
    b+=t(38,164,'Study notes · Resource reviews',20,MUTED)+t(38,195,'Collections · Study groups',20,MUTED)+t(38,242,'React Native · Expo · TypeScript',19,GOLD)+t(38,272,'Node.js · MongoDB',19,GOLD)
    b+=path('M620 326V130Q864 66 1130 130V326Z','#493B39',LINE)
    for y in [147,213,280]:
        b+=r(641,y+44,467,8,'#94765A')
        for i in range(12):
            x=650+i*38;b+=r(x,y,23,43,[PINE,RED,LINE][i%3],2)+r(x+5,y+8,13,2,'#F4D58D')
    b+=pip(1008,307,1.15)+path('M846 278V243Q879 233 904 247Q930 233 963 243V278Q930 268 904 283Q879 268 846 278Z','#F4D58D','none','float')
    b+=t(38,324,'Learn together. Keep knowledge moving.',18,SNOW)+nova(728,337,.7)
    write('project-univault',390,'UniVault — the digital library',b+snow(390),folder='projects')
    b=sky(390,False)+header('WORKSHOP / 03','ShareBite LK','Good food deserves another destination.')
    b+=t(38,164,'Surplus listings · Local discovery',20,MUTED)+t(38,195,'Reservations · A team project',20,MUTED)+t(38,242,'React · Vite · Express',19,GOLD)+t(38,272,'MongoDB · JWT',19,GOLD)
    for x,y,s in [(670,183,1),(864,126,.9),(1039,200,.8)]:
        house=r(-48,0,96,80,PINE,3,LINE)+path('M-65 0L0-48L65 0Z','#EAF5FC','none')+r(-27,18,23,26,'#F4D58D')+r(12,28,20,52,RED)
        b+=wrap(x,y,s,house)
    b+=path('M655 296Q769 342 869 255T1114 297','none',MINT,3,'signal')+rudy(956,302,.85)
    b+=r(789,289,34,27,RED,2)+path('M806 289V316M789 302H823','none',GOLD,3)
    b+=t(38,324,'Connecting surplus food with people nearby.',18,SNOW)+path('M0 366Q180 343 400 370T850 369T1200 356V390H0Z','#D8EAF2','none')
    write('project-sharebite',390,'ShareBite LK — community food village',b+snow(390),folder='projects')


def equipment():
    b=header('03 / ELF ENGINEERING LABORATORY','The tools behind the experiments.','Data, software and the connections between them.')+lights(785,51,345)
    groups=[('DATA & AI',['Python · R · SQL · scikit-learn','TensorFlow · PyTorch · Keras','Pandas · NumPy · Jupyter','OpenCV · Matplotlib']),('WEB & MOBILE',['JavaScript · TypeScript · Java · C++','React · React Native · Node.js','Express · Spring Boot','HTML · CSS']),('DATABASES & INFRASTRUCTURE',['MongoDB · PostgreSQL · MySQL','Supabase · Docker · Ubuntu']),('DEVELOPER TOOLS',['Git · GitHub Actions · Postman'])]
    for i,(label,rows) in enumerate(groups):
        x=38+(i%2)*585;y=168+(i//2)*214
        b+=path(f'M{x} {y+18}H{x+515}', 'none',LINE)+t(x,y,label,16,MINT,True,True)
        for j,row in enumerate(rows):b+=t(x,y+51+j*30,row,20,SNOW)
    b+=orbit_robot(1073,480,.9)+path('M978 428H1150','none',MINT,2,'scan')+byte_cat(495,501,1.2)
    b+='<g class="msg-a">'+t(336,478,'Tests passed!',16,GOLD,False,True)+'</g><g class="msg-b">'+t(336,478,'Bug detected!',16,GOLD,False,True)+'</g>'
    b+=path('M0 558Q230 529 540 563T1200 551V580H0Z','#D8EAF2','none')
    write('equipment',580,'Elf Engineering Laboratory — technology toolkit',b+snow(580))


def expedition():
    b=sky(390,False)+header('04 / THE SNOWY EXPEDITION','Keep following curiosity.')
    b+=path('M0 360L180 170L350 310L600 130L800 292L1055 151L1200 318V390H0Z','#1E3D50','none')
    b+=path('M130 226L180 170L230 222L185 210ZM545 180L600 130L660 185L606 164ZM1000 204L1055 151L1105 208L1058 188Z','#EAF5FC','none')
    b+=path('M80 261Q270 310 394 246T730 252T1090 227','none',GOLD,3,'signal')
    for x,y,n,title in [(65,253,'01','Java foundations'),(340,247,'02','Python & ML'),(627,247,'03','Web & mobile'),(906,228,'04','NLP & intelligent apps')]:
        b+=circ(x+13,y,17,PINE)+t(x+3,y+6,n,15,MINT,True,True)+t(x,y+64,title,20,SNOW,True)
    b+=nova(173,341,.7)+t(38,370,'No final level. Just better questions and more useful builds.',18,GOLD)
    write('expedition',390,'Learning journey — a snowy expedition',b+snow(390))


def contact():
    b=header('06 / LETTERS TO THE RESEARCH STATION','Have a curious problem?',"Let's build something useful.")
    b+=t(38,172,'AI/ML collaborations · Data questions',22,MUTED)+t(38,205,'Web & mobile ideas · Open conversations',22,MUTED)
    b+=path('M880 298V191','none','#94765A',14)+path('M826 189V130Q868 91 912 130V189Z',RED,GOLD,3)+r(842,143,55,8,NAVY)+path('M912 129V192','none',GOLD,3)
    b+=wrap(794,144,1,r(-17,-11,34,22,'#F1FAFF')+path('M-17-11L0 2L17-11','none',RED),'float')
    b+=nova(817,279,1.2)+tree(1086,260,.8)+path('M1010 295V109H1040V140','none',LINE,4)+r(1026,135,28,38,'#F4D58D',4)+circ(1040,154,33,'#F4D58D','lights')
    b+=path('M0 330Q250 303 540 331T1200 329V370H0Z','#D8EAF2','none')+t(38,354,'THISUL HERATH / SRI LANKA / STAY CURIOUS',16,'#244857',True,True)
    write('contact',370,'Letters to the Research Station',b+snow(370))


def characters():
    funcs=[('pip',pip,'PIP · AI engineer'),('nova',nova,'NOVA · Arctic explorer'),('byte',byte_cat,'BYTE · Debugging cat'),('orbit',orbit_robot,'ORBIT · Research robot'),('rudy',rudy,'RUDY · Delivery agent')]
    for name,fn,title in funcs:write(name,190,title,fn(600,100,1.5)+t(38,48,title,24,GOLD,True),folder='characters')
    b=header('THE STATION CREW','Small inhabitants. Big Christmas energy.')
    for i,(name,fn,title) in enumerate(funcs): b+=fn(100+i*242,210,1.1)+t(47+i*242,285,name.upper(),19,MINT,True,True)
    b+=path('M0 253Q250 238 500 259T1200 253V269H0Z','#D8EAF2','none')
    write('crew',310,'Meet PIP, NOVA, BYTE, ORBIT and RUDY',b)


def side_scenes():
    """Transparent, compact companions that float beside real Markdown text."""
    base=path('M16 189Q85 174 159 186T284 184L284 197Q160 209 16 199Z','#D8EAF2','none')
    b=tree(239,163,.4)+pip(103,152,1.3)
    b+=path('M165 76Q181 57 210 67M170 92Q196 72 219 87','none',MINT,2,'signal')
    b+=base+wrap(42,42,1,circ(0,0,2,GOLD)+path('M0-8V8M-8 0H8','none',GOLD,1),'stars')
    write('aside-pip',220,'PIP types Python and sips hot chocolate in the snow',b,folder='characters',width=300,background=False)
    b=r(65,76,135,79,PINE,8,LINE)+t(80,103,'> debug()',14,MINT,False,True)
    b+='<g class="msg-a">'+t(80,128,'tests passed',12,GOLD,False,True)+'</g><g class="msg-b">'+t(80,128,'bug spotted',12,GOLD,False,True)+'</g>'
    b+=path('M132 155V169M103 169H161','none',LINE,3)+byte_cat(147,171,1.1)+base
    b+=circ(226,60,3,MINT,'lights')+circ(246,79,2,GOLD,'stars')
    write('aside-byte',220,'BYTE naps beside a tiny animated debugging terminal',b,folder='characters',width=300,background=False)
    b=orbit_robot(79,105,1)+rudy(196,162,.9)+tree(253,158,.32)
    b+=path('M101 54Q137 34 164 57M107 72Q138 56 157 74','none',MINT,2,'signal')
    b+=base+circ(196,33,2,GOLD,'stars')+circ(222,44,3,MINT,'lights')
    write('aside-patrol',220,'ORBIT sends a signal while RUDY carries a Christmas gift',b,folder='characters',width=300,background=False)


def profile_ui():
    """A responsive illustrated biography; prose remains available in Markdown."""
    paragraphs=[
        "I'm Thisul Herath, an IT undergraduate in Sri Lanka with a primary interest in AI and machine learning.",
        "I'm especially interested in large language models (LLMs), retrieval-augmented generation (RAG), and agentic AI workflows: exploring how models can work with knowledge, tools, and multi-step tasks to solve practical problems.",
        "I build with Python and learn through hands-on experimentation. My full-stack web and mobile development skills help me bring AI ideas into usable applications. My foundations in Java support that broader software engineering work."]
    for mobile in [False,True]:
        w,h=(600,1040) if mobile else (1200,650)
        b=r(1,1,w-2,h-2,'url(#sky)',20,LINE)
        b+=path(f'M{w-230} 0Q{w-80} 100 {w} 30','none','url(#aurora)',80,'aurora')
        for x in range(24,w,32):
            for y in range(24,h,32):b+=circ(x,y,.7,LINE)
        # Inset glass-like text surface and gold upper rule.
        b+=r(20,20,w-40,h-40,NAVY,16,LINE)+path(f'M42 21H{w-42}','none',GOLD,3)
        b+=circ(44,49,4,MINT,'lights')+t(58,55,'RESEARCHER PROFILE / THISUL HERATH',13,MINT,True,True)
        b+=t(40,108,'Building intelligence.',32 if mobile else 35,GOLD,True)
        b+=t(40,149,'Bringing ideas to life.',32 if mobile else 35,SNOW,True)
        y=199
        for index,para in enumerate(paragraphs):
            for row in wrap_words(para, width=40 if mobile else 65):
                b+=t(40,y,row,23 if mobile else 21,SNOW,index==0)
                y+=31 if mobile else 30
            y+=16
        # The active signal travels between knowledge, language and tools.
        if not mobile:
            b+=path('M875 238L1045 291L900 352Z','none',MINT,2,'signal')
            for x,cy,label in [(875,238,'KNOWLEDGE'),(1045,291,'LLM'),(900,352,'TOOLS')]:
                b+=circ(x,cy,25,PINE)+circ(x,cy,5,MINT,'lights')+t(x-37,cy+48,label,12,MUTED,True,True)
            b+=pip(1012,489,1.7)+path('M870 536Q988 515 1147 535','none',LINE,2)
        else:
            b+=path('M83 801H323','none',MINT,2,'signal')
            for x,label in [(83,'KNOWLEDGE'),(203,'LLM'),(323,'TOOLS')]:
                b+=circ(x,801,19,PINE)+circ(x,801,4,MINT,'lights')+t(x-33,840,label,11,MUTED,True,True)
            b+=pip(486,844,1.15)
        bottom=h-112
        b+=path(f'M40 {bottom-18}H{w-40}','none',LINE)
        b+=t(40,bottom+12,'AI/ML  /  LLMs  /  RAG  /  AGENTIC AI',17 if mobile else 20,MINT,True,True)
        b+=t(40,bottom+45,'Also building: full-stack web & mobile apps.',17 if mobile else 20,SNOW)
        b+=t(40,bottom+76,'Open to AI/ML collaborations.',17 if mobile else 20,GOLD)
        write('profile-mobile' if mobile else 'profile',h,'Thisul Herath — AI/ML, LLMs, RAG and agentic AI',b,desc='AI/ML is my primary interest. LLMs, RAG and agentic AI workflows; Python experimentation, supported by full-stack and mobile development. Full selectable biography follows the image.',width=w,background=False)


def generate():
    hero();station();workshop();equipment();expedition();contact();characters();side_scenes();profile_ui()


if __name__=='__main__':generate()
