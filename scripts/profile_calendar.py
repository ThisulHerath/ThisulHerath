"""Read profile contribution totals, including restricted counts if permitted.

Only aggregate dates/counts are requested. No private repository metadata is
requested or stored. Authentication errors preserve the previous snapshot.
"""
import json
from urllib.request import Request, urlopen


def authenticated_calendar(token):
    query = '''query { viewer { login } user(login: "ThisulHerath") {
      contributionsCollection { contributionCalendar { weeks {
        contributionDays { date contributionCount contributionLevel }
      } } }
    } }'''
    request = Request('https://api.github.com/graphql',
        data=json.dumps({'query': query}).encode(),
        headers={'Authorization': 'Bearer '+token, 'Content-Type': 'application/json',
                 'User-Agent': 'Thisul-profile-calendar'}, method='POST')
    with urlopen(request, timeout=30) as response:
        result=json.load(response)
    if result.get('data',{}).get('viewer',{}).get('login','').lower()!='thisulherath':
        raise ValueError('PROFILE_TOKEN must authenticate as ThisulHerath to read owner-visible private contribution counts')
    return parse_calendar(result)


def parse_calendar(result):
    if result.get('errors'):
        raise ValueError('GitHub profile calendar query failed; previous snapshot preserved')
    levels={'NONE':0,'FIRST_QUARTILE':1,'SECOND_QUARTILE':2,'THIRD_QUARTILE':3,'FOURTH_QUARTILE':4}
    weeks=result['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    days=[{'date':d['date'],'count':d['contributionCount'],'level':levels[d['contributionLevel']]}
          for week in weeks for d in week['contributionDays']]
    if len(days)<300 or len({d['date'] for d in days})!=len(days):
        raise ValueError('Incomplete profile calendar; previous snapshot preserved')
    return sorted(days,key=lambda d:d['date'])
