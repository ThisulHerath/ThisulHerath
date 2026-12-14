"""Frozen Bunker campaign: clean environments pending approved static raster operators.

Environment-only fallback. No operator rendering or vector human substitutes.
Daily rebuilds reuse all raster assets and only save SVG files whose bytes change.
"""
import frozen_bunker as bunker
from frozen_bunker import t,p,path,rect,circle,ICE,WHITE,AMBER,MUTED
from contribution_streak import snapshot_streaks

ROOT=bunker.ROOT
ASSETS=bunker.OUT
BASE_CONTENTS=bunker.contents
BASE_STYLE=bunker.STYLE
BASE_SECTIONS=list(bunker.SECTIONS)



def scene(name,data,h):
    body=''
    if name=='00-surface':
        # Keep identity visible throughout the timed environmental sequence.
        original=BASE_CONTENTS(name,data,h)
        import re
        original=re.sub(r'<text\b[^>]*>.*?</text>','',original,flags=re.S)
        body+=original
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

        streak=snapshot_streaks(data)
        if streak:
            body+=rect(824,22,326,118,'#09141C',4,.84)
            body+=path('M824 22V140',AMBER,3)
            body+=t(850,49,'CONTRIBUTION STREAK',13,ICE,True)
            body+=t(850,94,f'{streak["current"]} {"DAY" if streak["current"]==1 else "DAYS"}',36,AMBER,True)
            body+=t(850,121,f'PROFILE CALENDAR / BEST {streak["best"]} DAYS',11,MUTED)
            body+=circle(1130,43,3,AMBER,'glow')

        body+=rect(0,0,1200,9,'#080D10')
    elif name=='01-dossier':
        body+=BASE_CONTENTS(name,data,h).replace('The operator dossier','Classified identity')
    elif name=='02-laboratories':
        body+=BASE_CONTENTS(name,data,h).replace('Project laboratories','Intelligence operations')
        body+=path('M912 120Q1000 100 1151 125','#A4C5D8',8,'none','corridor-light')
        body+=rect(880,123,258,150,'#8CBF73',8,.05).replace('/>',' class="night-vision"/>')
    elif name=='03-equipment':
        body+=BASE_CONTENTS(name,data,h).replace('Engineering stores','Weapons of intelligence')
        body+=path('M1001 310Q1100 325 1130 268','#A69B7C',3,'none','signal')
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
        body+=BASE_CONTENTS(name,data,h).replace('−04','−05').replace('The server control room','Signals intelligence')
        body+=path('M1000 122L1032 112L1013 96M1001 143L1049 128L1024 102','#8CBF73',2,'none','signal')
    elif name=='06-extraction':
        body+=bunker.heading('−06','Extraction point','COMMUNICATIONS / NEXT OPPORTUNITY')
        body+=t(214,134,'Have a curious problem?',28,WHITE,True)+t(214,174,"Let's build something useful.",25,AMBER,True)
        body+=t(214,218,'AI/ML internships · Collaboration · Practical intelligent applications',15,WHITE)
        body+=t(214,253,'THISULH@GMAIL.COM / SRI LANKA',16,ICE,True)
    else:
        # The Christmas epilogue has a different warm-room composition and no bio duplication.
        body+=t(214,46,'EPILOGUE / CHRISTMAS CEASEFIRE',13,AMBER,True)
        body+=t(214,85,'MISSION COMPLETE',30,WHITE,True)
        body+=t(214,121,'MERRY CHRISTMAS FROM TASK FORCE 141',20,AMBER,True)
        body+=t(214,151,'STAY FROSTY. KEEP BUILDING.',17,WHITE,True)
        for i in range(10):body+=circle(826+(i%3)*17,85+i*18,3,AMBER,'tree-light')
    return body


MOTION = """
.corridor-light{animation:corridor 26s ease-in-out infinite}
.night-vision{animation:nv 21s ease-in-out infinite}
@keyframes corridor{0%,100%{opacity:.1}20%,55%{opacity:.65}75%{opacity:.15}}
@keyframes nv{0%,45%,100%{opacity:.03}60%,85%{opacity:.22}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def generate():
    bunker.SECTIONS=[('00-surface',0,320,640),('01-dossier',320,250,460),('02-laboratories',570,225,600),('03-equipment',795,225,420),('04-road-ahead',795,225,380),('04-telemetry',1020,220,540),('06-extraction',1020,220,320),('07-ceasefire',1240,296,430)]
    distinct_rooms=(ASSETS/'rooms/briefing.jpg').is_file()
    old_filter=bunker.SCENE_FILTER
    if distinct_rooms:bunker.SCENE_FILTER={'00-surface'}
    bunker.contents=scene;bunker.STYLE=BASE_STYLE+MOTION
    try:bunker.generate()
    finally:
        bunker.contents=BASE_CONTENTS;bunker.STYLE=BASE_STYLE;bunker.SECTIONS=BASE_SECTIONS;bunker.SCENE_FILTER=old_filter
    if distinct_rooms:
        from bunker_rooms import generate as generate_rooms
        generate_rooms()


if __name__=='__main__':generate()
