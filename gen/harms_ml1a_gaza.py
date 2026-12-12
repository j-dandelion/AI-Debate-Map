# harms run 2026-12-12: evidence refresh in military ml1a with RUSI's 2024 commentary on AI-assisted targeting in Gaza. Do not re-run after review fixes.
import json
T='data/threads/military.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
k='rusi_idf_ai24'
src={'title':"RUSI (Noah Sylvia): The Israel Defense Forces' use of AI in Gaza, a case of misplaced purpose (commentary, Jul 4, 2024)",'url':'https://rusi.org/explore-our-research/publications/commentary/israel-defense-forces-use-ai-gaza-case-misplaced-purpose'}
assert k not in s and src['url'] not in {v['url'] for v in s.values()}
n=[n for n in t['nodes'] if n['id']=='ml1a'][0]
old="The move claims that precision doesn't settle the moral question. It cites no figures showing that autonomous systems misidentify targets more often than people do."
assert n['body'][-1]==old
n['body'].insert(3,"Gaza gives a reported case from AI that recommends targets, not weapons that pick their own. A 2024 commentary by Noah Sylvia of RUSI, a British defense think tank, summarizes investigative reporting, mainly by +972 Magazine, that an Israeli system called Lavender had an apparent misidentification rate of about 10%, that human checks of its picks were cursory, and that strikes were allowed to kill 15 to 20 civilians per low-ranking militant. The Israel Defense Forces deny this: they say their systems are intelligence tools that find correlations in data and do not create targets. Sylvia notes the facts remain contested because outsiders lack access.")
n['body'][-1]="The move claims that precision doesn't settle the moral question. It cites no measured comparison of how often AI-assisted and human targeting pick the wrong target; the Gaza figures are reported allegations, disputed by the military involved."
n['src'].append(k); n['checked']='2026-12'
s[k]=src
print(sum(len(p.split()) for p in n['body']))
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Gaza paragraph tightened by hand after generation (attribution of the 15-20 figure to The Guardian and Airwars, per RUSI); see the data commit.
# Haiku review (approve with fixes): 3 fixes applied by hand afterwards (decision-support framing, 'allegedly permitted', reason the facts are contested, closing without 'disputes the figures', source title case).
