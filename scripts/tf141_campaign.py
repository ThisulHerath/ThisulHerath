"""Task Force 141 fan-inspired cinematic layer over the connected bunker.

No official models, textures or logos. Operators are original layered vector fan art.
Daily rebuilds reuse all raster assets and only save SVG files whose bytes change.
"""
from pathlib import Path
import base64,json
import frozen_bunker as bunker
from frozen_bunker import t,p,path,rect,circle,ICE,WHITE,AMBER,MUTED

ROOT=bunker.ROOT
ASSETS=bunker.OUT
BASE_CONTENTS=bunker.contents
BASE_STYLE=bunker.STYLE
BASE_SECTIONS=list(bunker.SECTIONS)
CHARACTERS=['price','ghost','soap','gaz']


def operators_definition():
    return '''<defs><linearGradient id="cloth"><stop stop-color="#596449"/><stop offset=".45" stop-color="#303B33"/><stop offset="1" stop-color="#141E22"/></linearGradient><linearGradient id="armour"><stop stop-color="#4C5958"/><stop offset="1" stop-color="#19252C"/></linearGradient><linearGradient id="skin"><stop stop-color="#D3AE8D"/><stop offset="1" stop-color="#896B56"/></linearGradient><pattern id="weave" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 1H5M1 0V5" stroke="#B5C3B0" stroke-opacity=".08" stroke-width=".5"/></pattern></defs>'''


def operator(name,x,y,h=280,action='idle',santa=False):
    scale=h/460
    # Anatomical path silhouettes, independent limbs, heads and layered equipment.
    legs=path('M49 243Q85 228 125 244L134 305L121 375L118 435L94 438L89 370L91 317L78 285L72 355L64 435L39 435L38 373L43 314Z','#24302F',1,'url(#cloth)')
    legs+=path('M45 293L65 298M106 295L129 290M47 322L63 326M106 322L123 318M50 364L63 369M102 366L120 361','#66746A',2)
    legs+=path('M38 430L63 431L65 451L53 458L23 457Q21 447 38 442ZM94 432L118 430L133 446L135 457H96Z','#0B141A',1,'#152127')
    torso=path('M59 83Q40 86 25 102L35 161L40 230Q81 253 130 229L134 161L143 105Q125 88 108 83L99 105H72Z','#536354',1.4,'url(#cloth)')
    torso+=path('M53 103L69 121H108L126 105L121 230Q83 242 46 228Z','#65736A',1,'url(#armour)')
    torso+=path('M53 106L65 116L58 191L47 183ZM120 105L109 116L118 192L129 180Z','#111F25',1,'#6C7562')
    for px in [57,80,103]:
        torso+=path(f'M{px} 152q8-4 17 0v39q-8 5-17 0Z','#17252A',1,'#465443')+path(f'M{px+2} 160h13M{px+3} 179h11','#A69B7C',1)
    torso+=path('M49 207H123V224H46Z','#111D22',2,'#64705A')+path('M75 208H95V223H75Z','#A69B7C',2,'#26362F')
    torso+=path('M75 110H102V135H75Z','#6F7D70',1,'#283832')+path('M79 116H97M79 122H91','#91A391',1)
    torso+=path('M39 102Q57 93 63 89M113 91L133 105M46 228Q85 242 125 227','#8C9A8B',1)
    torso+=path('M59 83Q40 86 25 102L35 161L40 230Q81 253 130 229L134 161L143 105Q125 88 108 83L99 105H72Z','none',0,'url(#weave)')
    # Arms are separate articulated groups with fabric folds and glove contours.
    left=path('M29 101Q13 112 13 143L22 186L37 212L54 203L40 173L39 124Z','#566557',1.3,'url(#cloth)')+path('M18 139L35 145M24 166L39 161','#859180',1)
    left+=path('M38 198L55 201L63 211L60 220L50 221L36 209Z','#152328',1,'#566455')
    right=path('M137 104Q154 109 159 136L164 172L153 199L136 190L139 162L126 132Z','#536354',1.3,'url(#cloth)')
    if name in ['ghost','price','gaz']:
        right=path('M139 107Q155 110 160 131L148 162L124 147L110 111L124 100L137 131L142 125Z','#65715F',1.3,'url(#cloth)')
        right+=path('M111 115L104 96L109 78L119 73L126 81L124 100L126 109Z','#152328',1,'#5B6658')
        right+=path('M113 83L110 76M116 87L114 78M120 89L119 79','#9BA28D',1)
    else:
        right+=path('M138 187L154 196L149 214L135 219L128 210Z','#152328',1,'#566455')
    head=path('M69 77L69 97L99 101L110 77L101 53H75Z','#33413A',1,'#92745F')
    skin='#88644D' if name=='gaz' else 'url(#skin)'
    head+=path('M63 34Q65 10 89 9Q113 11 116 36L110 66L97 83L79 82L64 66Z','#4A4B43',1,skin)
    head+=path('M67 44L78 41M96 41L107 44M85 42L80 57L88 60M76 66Q89 72 102 64','#6C5645',1.3)
    head+=path('M69 45L79 44M96 44L106 46','#151F21',2)
    if name=='ghost':
        head=path('M61 85L55 46Q52 8 84 4Q124 0 125 44L117 91Z','#68716D',1,'#1B272F')
        head+=path('M70 26Q89 14 109 30L111 50L105 57L100 78L77 78L74 60L65 48Z','#C7CCBF',1,'#D9DBCE')
        head+=path('M68 39Q78 30 85 40L80 52L68 49ZM94 40Q107 31 110 44L107 52L96 51ZM84 54L91 47L96 58L91 63Z','#142229',1,'#142229')
        head+=path('M77 65H102M80 62V75M86 62V77M93 63V76M99 62V73','#273333',2)
        head+=path('M57 38Q84-1 118 31M60 26Q59 0 87 1Q118-2 123 27','#87908B',2)
        head+=path('M49 37L61 33L65 61L51 64ZM116 33L129 38L126 64L115 59Z','#485957',1,'#293D42')
        head+=path('M124 59L112 70L100 69','#9BA69D',2)+circle(99,69,3,'#15262A')
        head+=path('M96 74Q110 68 120 52','#D8E2E6',2,'none','breath')
    elif name=='price':
        head+=path('M64 53L77 61L87 60L102 57L113 48L109 70L98 87L79 87L65 71Z','#413C30',1,'#5E5340')
        head+=path('M68 59L78 68M73 70L83 80M101 65L95 79M88 67V81','#A39170',1)
        head+=path('M45 27Q59 20 64 12Q84 3 108 15L116 28L134 35Q93 52 45 38Z','#6E785F',1,'#596449')
        head+=path('M61 22Q89 14 114 29M47 32Q86 44 131 34','#A69B7C',2)
    elif name=='soap':
        head+=path('M75 20L79 4L85 0L94 3L102 24L92 19L84 14Z','#18282E',1,'#26383B')
        head+=path('M66 23L63 38M109 25L115 37M69 61L76 70M101 62L97 73','#5B5C4B',1)
    else:
        head+=path('M62 28L69 9Q94 0 112 17L116 33L132 42L96 39Z','#26373B',1,'#293B3F')
        head+=path('M59 33L54 51L61 64M114 34L123 43L119 65L104 70','#8B9B93',3)
    # Neck scarf, weathered straps, chest communications radio and cables.
    torso+=path('M65 85Q83 103 110 83L113 103Q86 119 62 103Z','#444F46',1,'#6E7563')
    torso+=path('M43 117L57 114L61 146L46 150Z','#192B31',1,'#263A3E')+path('M48 116L45 97M57 138Q69 136 75 123','#889B8D',1)
    extra=''
    if name=='soap':
        extra+=path('M44 198L129 191L143 230L55 239Z','#738B90',1,'#15282F')+path('M53 203L122 198L131 222L61 231Z','#A4C5D8',1,'#213D47')+path('M49 239L145 230L150 238L53 247Z','#71878A',1,'#3E5358')
    if action=='lounge' and name=='price':
        extra+=path('M103 83H124V108Q113 119 103 108Z','#A69B7C',2,'#A69B7C')+path('M123 87Q143 85 131 102H124','#A69B7C',3)
        extra+=path('M108 80Q96 66 109 57','#D2DFE2',2,'none','steam')
    if santa:
        head+=path('M51 18Q76-31 113-4L128 23L87 15Z','#A82C35',1,'#A82C35')+path('M53 19Q91 31 122 25','#EDF4F6',7)+circle(127,23,7,'#EDF4F6')
    shadow='<ellipse cx="83" cy="459" rx="66" ry="9" fill="#000" opacity=".4"/>'
    figure=legs+left+torso+f'<g class="radio-arm">{right}</g><g class="operator-head">'+head+'</g>'+extra
    return f'<g data-operator="{name}" transform="translate({x} {y}) scale({scale})">{shadow}<g class="operator-{action}">{figure}</g></g>'


def helicopter():
    b=path('M5 12Q27-12 72-5L94 8L140-2L143 8L98 24L85 26Q48 40 15 29Z','#151E24',2,'#151E24')
    b+=path('M18 3Q48-7 64 3L67 16H18Z','#445A64',1,'#445A64')
    b+=path('M50-7V-18M4-18H125M135-5V-19M128-12H147M22 34L18 44M76 33L82 42M9 44H92','#263A43',3)
    b+=path('M-20-18H149','#BDCCCE',2,'none','rotor')+circle(90,23,2,'#C35350','glow')
    b+=path('M70 28L15 130L170 114Z','none',0,'url(#search)','beam')
    return '<g transform="translate(800 120)"><g class="insertion">'+b+'</g></g>'


def scene(name,data,h):
    body=operators_definition()
    if name=='00-surface':
        # Keep identity visible throughout the timed environmental sequence.
        original=BASE_CONTENTS(name,data,h)
        import re
        original=re.sub(r'<text\b[^>]*>.*?</text>','',original,flags=re.S)
        body+=original+helicopter()
        body+=t(43,42,'TASK FORCE 141',22,ICE,True)+t(43,70,'SPECIAL OPERATION // DECEMBER 2026',13,MUTED,True)
        body+=t(40,143,'THE FROZEN',53,WHITE,True)+t(40,203,'BUNKER',53,WHITE,True)
        body+=t(44,253,'THISUL HERATH',31,AMBER,True)
        body+=t(44,291,'AI / ML RESEARCH & ENGINEERING',21,WHITE,True)
        body+=t(44,322,'LLMs / RAG / AGENTIC AI',19,ICE,True)
        body+=t(44,352,'SRI LANKA / IT UNDERGRADUATE',15,MUTED,True)
        body+=t(44,386,'OPEN TO INTERNSHIP OPPORTUNITIES',18,AMBER,True)
        body+=p(44,432,'Welcome to the operation. Our objective: build intelligence that solves real-world problems.',53,18)
        from datetime import datetime,date,timedelta,timezone
        today=datetime.now(timezone(timedelta(hours=5,minutes=30))).date();target=date(today.year,12,25)
        if target<today:target=date(today.year+1,12,25)
        body+=t(44,522,'MERRY CHRISTMAS' if target==today else f'{(target-today).days} DAYS TO CHRISTMAS',19,AMBER,True)
        body+=t(44,551,f'ASIA/COLOMBO / {today} / DAILY SNAPSHOT',12,MUTED)
        body+=t(44,601,'FAN-INSPIRED PERSONAL PORTFOLIO / NOT AN OFFICIAL GAME PROJECT',11,MUTED)
        
        body+=rect(0,0,1200,9,'#080D10')
        # Reusable smooth steel entrance leaves: reveal, pause, close.
        door=path('M0 0Q8-45 46-45H90V110H0Z','#5E6D70',2,'#242C30')
        body+='<g transform="translate(510 420) scale(.85)" opacity=".65"><g class="blast-left">'+door+'</g><g transform="translate(180 0) scale(-1 1)"><g class="blast-left">'+door+'</g></g></g>'
        body+=operator('price',775,295,315,'briefing')+operator('ghost',1010,302,310,'reveal')
    elif name=='01-dossier':
        body+=BASE_CONTENTS(name,data,h).replace('The operator dossier','Classified identity')
        body+=operator('price',922,135,305,'briefing')
        body+=t(214,427,'PRICE / BRIEFING CHANNEL: KEEP THE WORK PRACTICAL.',12,AMBER,True)
    elif name=='02-laboratories':
        body+=BASE_CONTENTS(name,data,h).replace('Project laboratories','Intelligence operations')
        body+=operator('ghost',1018,220,300,'reveal')
        body+=path('M912 120Q1000 100 1151 125','#A4C5D8',8,'none','corridor-light')
        body+=rect(880,123,258,150,'#8CBF73',8,.05).replace('/>',' class="night-vision"/>')
    elif name=='03-equipment':
        body+=BASE_CONTENTS(name,data,h).replace('Engineering stores','Weapons of intelligence')+operator('soap',940,117,285,'engineer')
        body+=path('M1001 310Q1100 325 1130 268','#A69B7C',3,'none','signal')
        body+=t(214,397,'SOAP / ENGINEERING CHECK: CONNECT. TEST. LEARN.',12,AMBER,True)
    elif name=='04-road-ahead':
        body+=bunker.heading('−04','The road ahead','EXPERIENCE → NEXT LEARNING OBJECTIVES')
        # A physical curved terrain/map surface, rather than a progress bar.
        body+=path('M210 132Q420 94 610 136L1115 123Q1141 210 1081 292L252 305Q213 241 210 132Z','#788894',2,'#172C35')
        for i in range(5):body+=path(f'M235 {165+i*22}Q462 {113+i*24} 681 {171+i*19}T1102 {147+i*24}','#42616C',1)
        body+=path('M272 256Q431 162 542 226T800 195T1055 245','#E0B16A',3,'none','signal')
        points=[(272,256,'JAVA','FOUNDATIONS'),(505,215,'PYTHON + ML','PROJECT EXPERIENCE'),(747,218,'WEB + MOBILE','SUPPORTING SKILLS'),(969,231,'LLMs / RAG / AGENTS','CURRENT EXPLORATION')]
        for x,y,a,b in points:
            body+=circle(x,y,5,AMBER,'glow')+t(x-35,y-48,a,15,WHITE,True)+t(x-35,y+37,b,10,MUTED)
        body+=p(214,329,'Experience: Java, Python/ML, web and mobile. Next: deeper NLP and agentic systems.',52,15,WHITE)
    elif name=='04-telemetry':
        body+=BASE_CONTENTS(name,data,h).replace('−04','−05').replace('The server control room','Signals intelligence')+operator('gaz',1030,65,242,'comms')
        body+=path('M1000 122L1032 112L1013 96M1001 143L1049 128L1024 102','#8CBF73',2,'none','signal')
    elif name=='06-extraction':
        body+=bunker.heading('−06','Extraction point','COMMUNICATIONS / NEXT OPPORTUNITY')
        body+=t(214,134,'Have a curious problem?',28,WHITE,True)+t(214,174,"Let's build something useful.",25,AMBER,True)
        body+=t(214,218,'AI/ML internships · Collaboration · Practical intelligent applications',15,WHITE)
        body+=t(214,253,'THISULH@GMAIL.COM / SRI LANKA',16,ICE,True)
        body+=operator('gaz',962,83,252,'comms')
        body+=path('M832 174Q861 135 909 156Q892 196 851 196Z','#A4C5D8',3,'#242C30')+path('M872 182V264M844 264H910','#A4C5D8',3)
        body+=path('M896 124Q937 104 964 128M904 108Q947 85 981 119',ICE,2,'none','signal')
    else:
        # The Christmas epilogue has a different warm-room composition and no bio duplication.
        body+=t(214,46,'EPILOGUE / CHRISTMAS CEASEFIRE',13,AMBER,True)
        body+=t(214,85,'MISSION COMPLETE',30,WHITE,True)
        body+=t(214,121,'MERRY CHRISTMAS FROM TASK FORCE 141',20,AMBER,True)
        body+=t(214,151,'STAY FROSTY. KEEP BUILDING.',17,WHITE,True)
        for i,n in enumerate(CHARACTERS):body+=operator(n,650+i*118,188,213,'lounge',santa=n=='ghost')
        body+=bunker.fox(470,356)
        body+=rect(274,259,126,34,'#242C30',5)+path('M282 270H391M282 279H360',ICE,1,'none','signal')
        body+=path('M314 229Q302 214 315 198M340 228Q327 209 339 193','#D0DFE4',2,'none','steam')
        body+=rect(310,232,18,25,'#A69B7C',4)
        # A small penguin is physically beside the research laptop, not a badge.
        bird=path('M-19 19Q-29-5-13-25Q0-36 13-24Q29-4 18 20Z','#202F34',1,'#263A42')+path('M-12 16Q-18-6-7-18Q4-23 12-10L13 18Z','#EDF4F6',1,'#EDF4F6')+circle(4,-18,2,'#15252A')+path('M8-14L24-9L10-5Z','#A69B7C',1,'#A69B7C')+path('M-20 0L-30 11M-19 20H-4M6 20H21','#A69B7C',3)
        body+='<g transform="translate(574 361)"><g class="operator-lounge">'+bird+'</g></g>'
        # Local fireplace glow: no full-page flashing.
        body+=path('M1075 335Q1050 318 1077 296Q1096 317 1093 335Z','#E0B16A',1,'#E0B16A','firelight')
        for i in range(10):body+=circle(826+(i%3)*17,85+i*18,3,AMBER,'tree-light')
    return body


MOTION='''
.operator-idle,.operator-briefing,.operator-engineer,.operator-comms,.operator-lounge{animation:operator-breath 7s ease-in-out infinite}.operator-head{transform-box:fill-box;transform-origin:50% 80%;animation:operator-head 13s ease-in-out infinite}.operator-reveal{animation:ghost-reveal 26s ease-in-out infinite}.breath{animation:breath 9s ease-out infinite}.corridor-light{animation:corridor 26s ease-in-out infinite}.night-vision{animation:nv 21s ease-in-out infinite}.insertion{animation:insertion 34s ease-in-out infinite}.rotor{animation:rotor .4s linear infinite;transform-box:fill-box;transform-origin:center}.blast-left{animation:blast 30s ease-in-out infinite}.firelight{animation:fire 5s ease-in-out infinite}.operator-engineer{animation-delay:-3s}.operator-comms{animation-delay:-4s}.operator-lounge{animation-duration:11s}
.radio-arm{transform-box:fill-box;transform-origin:60% 15%;animation:radio 12s ease-in-out infinite}@keyframes radio{0%,100%{transform:rotate(0)}40%,60%{transform:rotate(-4deg)}}
@keyframes operator-breath{50%{transform:translateY(-1.5px)}}@keyframes operator-head{0%,100%{transform:rotate(0)}40%,60%{transform:rotate(2deg)}}@keyframes ghost-reveal{0%,100%{opacity:.72}20%,55%{opacity:1}75%{opacity:.55}}@keyframes breath{0%,100%{opacity:0;transform:translate(0,0)}20%{opacity:.4}70%{opacity:0;transform:translate(10px,-15px)}}@keyframes corridor{0%,100%{opacity:.1}20%,55%{opacity:.65}75%{opacity:.15}}@keyframes nv{0%,45%,100%{opacity:.03}60%,85%{opacity:.22}}@keyframes insertion{0%,100%{transform:translate(225px,-22px) scale(.6);opacity:.15}22%,60%{transform:translate(-80px,12px) scale(1);opacity:1}}@keyframes rotor{50%{transform:scaleX(.7)}}@keyframes blast{0%,100%{transform:translateX(0)}20%,70%{transform:translateX(-68px)}}@keyframes fire{50%{opacity:.5;transform:translateY(-3px)}}
@media(prefers-reduced-motion:reduce){.insertion,.breath{display:none}.operator-reveal{opacity:1}*{animation:none!important}}
'''


def generate():
    art_dir=ASSETS/'operator-art';art_dir.mkdir(exist_ok=True)
    for name in CHARACTERS:
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="260" height="520" viewBox="0 0 260 520" role="img"><title>{name} — original vector fan art</title><style>{BASE_STYLE}{MOTION}</style>{operators_definition()}{operator(name,40,35,450)}</svg>'
        destination=art_dir/(name+'.svg')
        if not destination.exists() or destination.read_text(encoding='utf-8')!=svg:
            destination.write_text(svg,encoding='utf-8')
    bunker.SECTIONS=[('00-surface',0,320,640),('01-dossier',320,250,460),('02-laboratories',570,225,600),('03-equipment',795,225,420),('04-road-ahead',795,225,380),('04-telemetry',1020,220,540),('06-extraction',1020,220,320),('07-ceasefire',1240,296,430)]
    bunker.contents=scene;bunker.STYLE=BASE_STYLE+MOTION
    try:bunker.generate()
    finally:bunker.contents=BASE_CONTENTS;bunker.STYLE=BASE_STYLE;bunker.SECTIONS=BASE_SECTIONS


if __name__=='__main__':generate()
