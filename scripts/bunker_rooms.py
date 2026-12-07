"""Distinct cinematic locations for lower floors. The approved hero is untouched.

Art is generated once; this module only composes existing raster plates, factual
text, current GitHub data and restrained environmental effects into local SVGs.
"""
from pathlib import Path
from html import escape
from textwrap import wrap
from datetime import date,timedelta
import base64,json,re
from bunker_typography import outline_text
from contribution_streak import snapshot_streaks, snapshot_commit_streaks

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'assets/frozen-bunker'
WHITE,BLUE,AMBER,SUB='#EDF4F6','#9FCCD9','#E0B16A','#C0C9CD'
ROOMS=[('01-dossier','briefing',480),('02-laboratories','intelligence',650),('03-equipment','workshop',470),('04-road-ahead','recon',390),('04-telemetry','signals',530),('06-extraction','radio',320),('07-ceasefire','lounge',370)]


def txt(x,y,s,size=19,c=WHITE,b=False):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="{("Bahnschrift,Arial Narrow,Arial,sans-serif" if b else "Arial,Helvetica,sans-serif")}" font-size="{size}" font-weight="{700 if b else 400}">{escape(str(s))}</text>'


def para(x,y,s,cols=48,size=19,c=WHITE):
    return ''.join(txt(x,y+i*(size+8),line,size,c) for i,line in enumerate(wrap(s,cols)))


def path(d,c=BLUE,sw=2,cls=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" class="{cls}"/>'


def title(number,heading,x=65,y=42):
    return txt(x,y,'MISSION '+number+' / FROZEN BUNKER',12,BLUE,True)+txt(x,y+39,heading,31,WHITE,True)


STYLE='''<style>.signal{stroke-dasharray:4 14;animation:signal 8s linear infinite}.glow{animation:glow 8s ease-in-out infinite}.sweep{animation:sweep 16s ease-in-out infinite alternate}.steam{animation:steam 7s ease-out infinite}.warm{animation:glow 11s ease-in-out infinite}@keyframes signal{to{stroke-dashoffset:-108}}@keyframes glow{50%{opacity:.3}}@keyframes sweep{to{transform:translateX(18px)}}@keyframes steam{0%{opacity:0;transform:translateY(0)}35%{opacity:.4}100%{opacity:0;transform:translateY(-18px)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}.steam{display:none}}</style>'''


def text_layer(name,data,mobile=False):
    b=''
    if name=='01-dossier':
        x=528 if not mobile else 70
        b+=title('01','Classified identity',x,47)
        b+=txt(x,145,'THISUL HERATH',27,AMBER,True)
        b+=para(x,183,'IT undergraduate in Sri Lanka. My primary interest is AI and machine learning.',43 if mobile else 49,20)
        b+=para(x,265,'Exploring LLMs, RAG and agentic AI: how models connect knowledge, tools and multi-step workflows to practical problems.',44 if mobile else 50,18)
        b+=para(x,364,'Python first. Web and mobile skills turn those ideas into usable applications, supported by foundations in Java.',44 if mobile else 50,17)
        b+=txt(x,445,'OPEN TO AI/ML INTERNSHIPS & COLLABORATION',13,AMBER,True)
    elif name=='02-laboratories':
        b+=title('02','Intelligence operations',65,44)
        projects=[('01 / TELCO CUSTOMER CHURN','Customer data → a prediction service. Data preparation, feature engineering, experiment tracking and API serving with a container workflow.','Python / MLflow / FastAPI / Docker / GitHub Actions'),('02 / UNIVAULT','A shared home for student knowledge: study notes, resource reviews, collections and study groups.','React Native / Expo / TypeScript / Node.js / MongoDB'),('03 / SHAREBITE LK','A team-built Sri Lankan surplus-food platform: local discovery and reservations before collection deadlines.','React / Vite / Express / MongoDB / JWT')]
        y=136
        for label,desc,stack in projects:
            cols=51 if mobile else 60
            stack_cols=55 if mobile else 76
            stack_y=y+34+(len(wrap(desc,cols))-1)*25+36
            b+=txt(65,y,label,22,AMBER,True)+para(65,y+34,desc,cols,17)+para(65,stack_y,stack,stack_cols,13,BLUE)
            y=stack_y+(len(wrap(stack,stack_cols))-1)*21+40
        b+=txt(65,675 if mobile else 625,'SOURCE CODE / REPOSITORY LINKS BELOW THE FACILITY',12,SUB)
    elif name=='03-equipment':
        x=560 if not mobile else 70
        b+=title('03','Engineering loadout',x,43)
        groups=[('DATA / AI',['Python · R · SQL · scikit-learn · TensorFlow','PyTorch · Keras · Pandas · NumPy · Jupyter','OpenCV · Matplotlib']),('WEB / MOBILE',['JavaScript · TypeScript · Java · C++','React · React Native · Node.js · Express','Spring Boot · HTML · CSS']),('STORAGE / DELIVERY',['MongoDB · PostgreSQL · MySQL · Supabase','Docker · Ubuntu · Git · GitHub Actions · Postman'])]
        for i,(label,rows) in enumerate(groups):
            y=133+i*107;b+=txt(x,y,label,13,AMBER,True)
            for j,row in enumerate(rows):b+=txt(x,y+28+j*25,row,16,WHITE)
    elif name=='04-road-ahead':
        b+=title('04','The road ahead',65,43)
        labels=[(92,'JAVA','FOUNDATIONS'),(346,'PYTHON + ML','PROJECT EXPERIENCE'),(630,'WEB + MOBILE','SUPPORTING SKILLS'),(921,'LLMs / RAG','EXPLORING AGENTS')]
        if mobile:
            for i,(_,a,c) in enumerate(labels):
                y=137+i*46;b+=txt(70,y,a,18,AMBER,True)+txt(70,y+20,c,11,SUB)
        else:
            for i,(x,a,c) in enumerate(labels):
                y=190+(i%2)*49;b+=f'<circle cx="{x}" cy="{y}" r="5" fill="{AMBER}" class="glow"/>'+txt(x-20,y-31,a,19,WHITE,True)+txt(x-20,y+31,c,11,SUB)
            b+=path('M92 190Q235 137 346 239T630 190T921 239',AMBER,2,'signal')
        b+=para(65,344,'Experience: Java, Python/ML, web and mobile. Next: deeper NLP and intelligent applications.',48 if mobile else 110,15,WHITE)
    elif name=='04-telemetry':
        # Actual readings are confined to the large physical monitor area.
        x=70 if mobile else 201
        b+=txt(x,48,'MISSION 05 / SIGNALS INTELLIGENCE',14,BLUE,True)
        for i,(label,value) in enumerate([('PUBLIC REPOS',data['public_repositories']),('STARS / ORIGINAL',data['stars_original_repos']),('FOLLOWERS',data['followers'])]):
            px=x+i*(170 if mobile else 274)
            b+=txt(px,99,label,11,SUB,True)+txt(px,136,value,30,AMBER,True)
        langs=sorted(data['languages'].items(),key=lambda z:-z[1])[:6]
        for i,(lang,count) in enumerate(langs):
            if mobile:lang=lang.replace('JavaScript','JS').replace('TypeScript','TS').replace('Jupyter Notebook','Notebook')
            b+=txt(x+(i%3)*(170 if mobile else 274),177+(i//3)*26,f'{lang} / {count}',13 if mobile else 17,WHITE)
        b+=txt(x,229,'Original public repo counts / not code percentages',12,SUB)
        commit_streak=snapshot_commit_streaks(data)
        streak=commit_streak or snapshot_streaks(data)
        # Compact physical monitor readout; the calendar keeps its original size.
        for i,(label,value) in enumerate([('COMMIT STREAK' if commit_streak else 'CONTRIB. STREAK',streak['current']),('BEST / YEAR' if commit_streak else 'BEST IN CALENDAR',streak['best'])]):
            sx=x+i*(245 if mobile else 440)
            b+=txt(sx,262,label,12,BLUE,True)
            b+=txt(sx+112 if mobile else sx+173,263,f'{value} DAYS',24,AMBER,True)
        b+=path(f'M{x} 273H{x+(470 if mobile else 820)}',BLUE,.7,'signal')
        b+=txt(x,296,f'{sum(d["count"] for d in data["days"]):,} CONTRIBUTIONS / DISPLAYED PUBLIC CALENDAR',14 if mobile else 18,AMBER,True)
        start=date.fromisoformat(data['days'][0]['date']);start-=timedelta(days=(start.weekday()+1)%7)
        pitch=8.8 if mobile else 15.8
        for d in data['days']:
            n=(date.fromisoformat(d['date'])-start).days;cx=x+(n//7)*pitch;cy=311+(n%7)*(13 if mobile else 17)
            b+=f'<g><title>{d["date"]}: {d["count"]} contributions</title><rect x="{cx}" y="{cy}" width="{pitch-2}" height="{10 if mobile else 13}" rx="1" fill="{["#152832","#355462","#5B858C","#97B6AC","#D9E3CF"][d["level"]]}"/></g>'
        b+=txt(x,443,'PUBLIC AUTHORED COMMITS / DEFAULT BRANCHES / ASIA/COLOMBO' if commit_streak else 'DAILY CONTRIBUTION STREAK / refreshed with the public calendar',11,SUB)
        b+=txt(x,465,data['days'][0]['date']+' → '+data['days'][-1]['date']+' / one square = one day',12,SUB)
        b+=txt(x,490,'SNAPSHOT '+data['updated_at'][:16].replace('T',' ')+' UTC',11,SUB)
    elif name=='06-extraction':
        b+=title('06','Establish contact',65,44)
        b+=txt(65,145,'Have a curious problem?',29,WHITE,True)+txt(65,187,"Let's build something useful.",25,AMBER,True)
        b+=para(65,232,'AI/ML internships, collaboration and practical intelligent applications.',45 if mobile else 70,17)
        b+=txt(65,295,'THISULH@GMAIL.COM / SRI LANKA',16,BLUE,True)
    else:
        x=65 if mobile else 510
        b+=txt(x,66,'EPILOGUE / CHRISTMAS CEASEFIRE',13,AMBER,True)
        b+=txt(x,117,'MISSION COMPLETE',32,WHITE,True)
        b+=para(x,169,'MERRY CHRISTMAS FROM TASK FORCE 141',37 if mobile else 48,21,AMBER)
        b+=txt(x,245,'STAY FROSTY. KEEP BUILDING.',20,WHITE,True)
        b+=para(x,302,'Fan-inspired personal portfolio. Not an official Call of Duty or Activision project.',46 if mobile else 70,12,SUB)
    return b


def generate():
    data=json.loads((ROOT/'assets/stats/public-snapshot.json').read_text())
    for name,plate,desktop_h in ROOMS:
        image=base64.b64encode((OUT/'rooms'/f'{plate}.jpg').read_bytes()).decode()
        for mobile in [False,True]:
            h=700 if mobile and name=='02-laboratories' else desktop_h
            w=600 if mobile else 1200
            right=name in ['01-dossier','03-equipment','07-ceasefire'] and not mobile
            x1,x2=('0','1') if not right else ('1','0')
            # Photographic room geometry remains undistorted. Monitor-only data
            # gets a dark screen veil; other rooms use a soft local wall shadow.
            shade=('<rect x="170" y="65" width="910" height="440" fill="#09141C" opacity=".78"/>' if name=='04-telemetry' and not mobile else f'<rect width="{w}" height="{h}" fill="url(#shade)"/>')
            if name=='04-road-ahead':shade=f'<rect width="{w}" height="{h}" fill="#071119" opacity="{.55 if mobile else .32}"/>'
            body=f'<image width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{image}"/>'+shade
            # Cables and grounded door-sill seams connect disparate camera views.
            body+=path(f'M19 0V{h}M25 0V{h}', '#627783',1)
            body+=f'<path d="M0 {h-3}Q{w*.3} {h-7} {w} {h-3}" fill="none" stroke="#22343E" stroke-width="6"/>'
            body+=text_layer(name,data,mobile)
            if name=='01-dossier':body+=f'<circle cx="{w-36}" cy="34" r="2" fill="#E0B16A" class="glow"/>'
            if name=='02-laboratories':
                body+=path(f'M{w-155} 103V229',BLUE,2,'signal')
            if name=='03-equipment':body+=path(f'M{w*.25} 302q-10-15 0-30',SUB,2,'steam')
            if name=='06-extraction':body+=f'<circle cx="{w-58}" cy="80" r="4" fill="#8CBF73" class="glow"/>'
            if name=='07-ceasefire':
                body+=f'<ellipse cx="{w*.25}" cy="{h*.75}" rx="50" ry="30" fill="#E0B16A" opacity=".07" class="warm"/>'
            clipping=f'<rect width="{w}" height="{h}" rx="0"/>'
            if name=='07-ceasefire':clipping=f'<path d="M0 0H{w}V{h-22}Q{w} {h} {w-22} {h}H22Q0 {h} 0 {h-22}Z"/>'
            svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">Frozen Bunker / {plate}</title><desc id="desc">A distinct original cinematic environment with real professional content. No procedural human figures. Full text and working links follow the facility.</desc><defs><linearGradient id="shade" x1="{x1}" x2="{x2}"><stop stop-color="#08111A" stop-opacity=".92"/><stop offset=".55" stop-color="#08111A" stop-opacity=".72"/><stop offset="1" stop-color="#08111A" stop-opacity=".08"/></linearGradient><clipPath id="frame">{clipping}</clipPath></defs>{STYLE}<g clip-path="url(#frame)">{body}</g></svg>'
            svg=outline_text(svg,w)
            dest=OUT/(name+('-mobile' if mobile else '')+'.svg')
            if not dest.exists() or dest.read_text(encoding='utf-8')!=svg:dest.write_text(svg,encoding='utf-8')
    print('Built seven distinct cinematic lower locations; approved hero untouched.')


if __name__=='__main__':generate()
