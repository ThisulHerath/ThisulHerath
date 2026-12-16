"""Daily seasonal assets; real data only. Cached offline builds are supported."""
from datetime import datetime, date, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
import argparse
import json
import os
import re
from urllib.request import Request, urlopen

from north_pole import (ROOT, write, header, t, r, path, circ, pip, orbit_robot,
                        rudy, tree, snow, PINE, NAVY, MINT, GOLD, SNOW, MUTED, LINE)
from update_telemetry import get
from contribution_streak import snapshot_streaks
from profile_calendar import authenticated_calendar

CACHE = ROOT/'assets/stats/public-snapshot.json'
COLOMBO = timezone(timedelta(hours=5,minutes=30), 'Asia/Colombo')


class CalendarParser(HTMLParser):
    """Parse GitHub's public calendar, matching each tooltip to its cell ID."""
    def __init__(self):
        super().__init__();self.cells={};self.tips={};self.current=None

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'data-date' in a and 'data-level' in a:
            self.cells[a['id']]={'date':a['data-date'],'level':int(a['data-level'])}
        if tag=='tool-tip' and a.get('for'):
            self.current=a['for'];self.tips[self.current]=''

    def handle_data(self,data):
        if self.current:self.tips[self.current]+=data

    def handle_endtag(self,tag):
        if tag=='tool-tip':self.current=None

    def days(self):
        result=[]
        for key,cell in self.cells.items():
            tip=self.tips.get(key,'').strip()
            match=re.match(r'([\d,]+) contributions? on ',tip)
            if tip.startswith('No contributions on '):count=0
            elif match:count=int(match[1].replace(',',''))
            else:raise ValueError(f'Cannot read contribution tooltip for {cell["date"]}')
            result.append(dict(cell,count=count))
        if len(result)<300:raise ValueError('Incomplete public contribution calendar')
        return sorted(result,key=lambda d:d['date'])


def fetch():
    token=os.environ.get('PROFILE_TOKEN')
    if os.environ.get('REQUIRE_PRIVATE_CALENDAR')=='1' and not token:
        raise ValueError('Private contribution sync requires the PROFILE_TOKEN Actions secret for ThisulHerath. The repository GITHUB_TOKEN cannot supply owner-wide private activity. Previous snapshot preserved.')
    profile=get('users/ThisulHerath');repos=[];page=1
    while True:
        batch=get(f'users/ThisulHerath/repos?per_page=100&type=owner&page={page}')
        repos.extend(batch)
        if len(batch)<100:break
        page+=1
    with urlopen(Request('https://github.com/users/ThisulHerath/contributions',headers={'User-Agent':'Thisul-North-Pole-Lab','Accept-Language':'en-US'}),timeout=30) as response:
        parser=CalendarParser();parser.feed(response.read().decode())
    from collections import Counter
    original=[r for r in repos if not r['fork']]
    captured=datetime.now(timezone.utc)
    days=authenticated_calendar(token) if token else parser.days()
    return {'updated_at':captured.isoformat(),
            'sources':['https://api.github.com/users/ThisulHerath','https://api.github.com/users/ThisulHerath/repos','https://github.com/users/ThisulHerath/contributions'],
            'public_repositories':profile['public_repos'],'stars_original_repos':sum(r['stargazers_count'] for r in original),
            'followers':profile['followers'],'languages':dict(Counter(r['language'] for r in original if r['language'])),
            'days':days,'calendar_source':'GitHub GraphQL contributionCalendar' if token else 'GitHub public profile calendar',
            'calendar_visibility':'owner-authenticated' if token else 'public-only'}


def countdown(today=None):
    today=today or datetime.now(COLOMBO).date()
    target=date(today.year,12,25)
    if today>target:target=date(today.year+1,12,25)
    days=(target-today).days
    message='Merry Christmas! The lab is full of wonder.' if days==0 else f'{days:02d} days until Christmas'
    b=header('LIVE DISPATCH / ASIA/COLOMBO',message,'Warm wishes, bright builds and one very curious crew.')
    b+=t(38,160,f'Christmas {target.year} · Snapshot {today.isoformat()} · refreshed daily',17,MUTED)+pip(927,151,1.1)+tree(1088,151,.55)
    write('countdown',210,'Christmas countdown',b+snow(210))
    return days,message


def mission_control(data):
    b=header('05 / NORTH POLE MISSION CONTROL','Real signals from the GitHub sky.','Public activity · source and snapshot date shown below')
    metrics=[('PUBLIC REPOSITORIES',data['public_repositories']),('STARS / ORIGINAL REPOS',data['stars_original_repos']),('FOLLOWERS',data['followers'])]
    for i,(name,value) in enumerate(metrics):
        x=38+i*315
        b+=path(f'M{x} 160V270H{x+272}','none',LINE)+t(x+18,192,name,14,MINT,True,True)+t(x+18,249,f'{value:,}',43,SNOW,True)
    b+=orbit_robot(1086,225,.95)
    b+=t(38,315,'PRIMARY LANGUAGES / ORIGINAL PUBLIC REPOSITORIES',17,GOLD,True,True)
    b+=t(38,345,'Repository counts, not code percentages. Forks and undetected languages excluded.',17,MUTED)
    languages=sorted(data['languages'].items(),key=lambda v:(-v[1],v[0]))[:6]
    maximum=max(data['languages'].values(),default=1)
    for i,(language,count) in enumerate(languages):
        x=38+(i%2)*580;y=389+(i//2)*37
        b+=t(x,y,language,19,SNOW)+r(x+208,y-12,273,7,LINE,3)+r(x+208,y-12,273*count/maximum,7,MINT,3)+t(x+497,y,count,17,GOLD)
    b+=t(38,524,'Snapshot '+data['updated_at'][:16].replace('T',' ')+' UTC · GitHub REST API',16,MUTED)
    write('mission-control',550,'North Pole Mission Control — public GitHub stats',b+snow(550),folder='stats')


def village(data):
    days=data['days'];start=date.fromisoformat(days[0]['date']);start-=timedelta(days=(start.weekday()+1)%7)
    total=sum(d['count'] for d in days)
    b=header('THE CONTRIBUTION VILLAGE',f'{total:,} contributions in the displayed calendar',f'{days[0]["date"]} → {days[-1]["date"]} · one gift = one day · Sunday at the top')
    colors=['#183041','#306052','#3E8B70','#65B99A','#A8E6CB']
    for d in days:
        dt=date.fromisoformat(d['date']);delta=(dt-start).days;x=44+(delta//7)*20;y=151+(delta%7)*20
        b+=f'<g><title>{d["date"]}: {d["count"]} contributions; GitHub intensity {d["level"]}</title>'
        b+=r(x,y,15,15,colors[d['level']],2)
        if d['count']:
            b+=path(f'M{x+7.5} {y+1}V{y+14}M{x+1} {y+6}H{x+14}','none','#D6F1E8',.65)
        b+='</g>'
    b+=t(38,330,'GitHub intensity: none → low → high. Counts and dates are preserved in each SVG tile.',16,MUTED)
    for i,c in enumerate(colors):b+=r(38+i*23,350,17,17,c,2)
    b+=t(181,365,'Public profile calendar · daily snapshot',16,MUTED)
    b+=rudy(1060,354,.8)+tree(1140,357,.35)
    write('contribution-village',400,'Christmas contribution gifts — real daily activity',b+snow(400),folder='stats')


def main(offline=False):
    if offline:
        data=json.loads(CACHE.read_text(encoding='utf-8'))
    else:
        # Fetch everything before writing; a failed request preserves the last snapshot.
        data=fetch()
        CACHE.parent.mkdir(parents=True,exist_ok=True)
        CACHE.write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    count,message=countdown();mission_control(data);village(data)
    readme=ROOT/'README.md'
    if readme.exists():
        content=readme.read_text(encoding='utf-8')
        today=datetime.now(COLOMBO).date()
        streak=snapshot_streaks(data)
        texts={'countdown':f'{message} · Asia/Colombo · snapshot {today}.',
               'telemetry':f'**{data["public_repositories"]} public repositories · {data["stars_original_repos"]} stars on original public repos · {data["followers"]} followers · {sum(d["count"] for d in data["days"]):,} contributions in the displayed calendar.** Snapshot: {data["updated_at"][:16].replace("T"," ")} UTC.'}
        texts['telemetry']+=f'\n\n**Current contribution streak: {streak["current"]} days · Best in the displayed calendar: {streak["best"]} days.** As of {streak["as_of"]} (Asia/Colombo). Today may still be in progress; contributions include more than commits.'
        interval=f'{streak["start"]} to {streak["end"]}' if streak['current'] else 'No active contribution streak'
        texts['commit-streak']=f'**Current contribution streak: {streak["current"]} days · Best in the displayed calendar: {streak["best"]} days.** {interval} · as of {streak["as_of"]} (Asia/Colombo). Source: GitHub profile contribution calendar; includes private activity counts when GitHub makes them available to the updater. Refreshed daily.'
        for key,text in texts.items():
            content=re.sub(f'(<!-- {key}:start -->).*?(<!-- {key}:end -->)',lambda m:m[1]+'\n'+text+'\n'+m[2],content,flags=re.S)
        readme.write_text(content,encoding='utf-8')
    print('Seasonal stats and countdown built; snapshot:',data['updated_at'])
    if 'assets/winter-ops/dossier.svg' in (ROOT/'README.md').read_text(encoding='utf-8'):
        from winter_ops import generate
        generate()
    if 'assets/frozen-bunker/' in (ROOT/'README.md').read_text(encoding='utf-8'):
        if 'TASK FORCE 141' in (ROOT/'README.md').read_text(encoding='utf-8'):
            from tf141_campaign import generate
        else:
            from frozen_bunker import generate
        generate()


if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--offline',action='store_true')
    main(args.parse_args().offline)
