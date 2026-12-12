# Done: harms run 2026-12-12. Do not re-run.
import json
SRC='data/sources.json'; T='data/threads/water.json'
s=json.load(open(SRC))
url='https://thenextweb.com/news/data-center-opposition-75-projects-blocked-q1-2026'
assert not any('data-center-opposition-75-projects' in v.get('url','') for v in s.values())
assert 'tnw_dcw26' not in s
d=json.load(open(T))
n=[x for x in d['nodes'] if x['id']=='w2a'][0]
assert n['src']==[] and len(n['body'])==3
s['tnw_dcw26']={'title':'TNW: Grassroots opposition blocked $130 billion in US data center projects in the first three months of 2026 (Jun 2026)','url':url}
n['src']=['tnw_dcw26']
n['checked']='2026-12'
a="Each of those 75 projects had to be fought one at a time, by residents who showed up at zoning meetings."
assert n['x'].count(a)==1
n['x']=n['x'].replace(a,"Each of those 75 projects had to be fought one at a time, by residents who organized locally.")
b1=n['body'][1]
a2="Each of those projects had to be fought separately, by residents who showed up at zoning meetings."
assert b1.count(a2)==1
b1=b1.replace(a2,"Each of those projects had to be fought separately, by residents who organized locally.")
n['body'][1]=b1
n['body'].insert(2,"The tracker behind the 75-project figure, Data Center Watch, run by the research firm 10a Labs, gives a sense of the effort involved. As TNW reported in June 2026, it counted 833 active local groups opposing data centers by March 2026, up from 396 at the end of 2025, with water use among their concerns. It also found that some opposition starts before a project is formally filed, so the check is not always late. Moratorium bills were introduced in 11 states, but none statewide had passed; Maine's was vetoed.")
for f,o in ((SRC,s),(T,d)):
    raw=open(f).read()
    open(f,'w').write(json.dumps(o,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Also updated w2's pointer ("showed up at zoning meetings" -> "organized locally"); the source
# doesn't mention zoning meetings.
# Review (Haiku, 2026-12-12): approve with fixes. Applied: source title matched to the source,
# "before filing" sentence reworded with the inference marked, "residents who organized locally" ->
# "local opponents". Declined: "at least 75"/"combined" in w2 and w2a's restatement (w2 cites the WEF
# source for that figure, which this review didn't see).
