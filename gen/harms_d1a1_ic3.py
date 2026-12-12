# Done: harms run 2026-12-12. Do not re-run.
import json
SRC='data/sources.json'; T='data/threads/fakes.json'
s=json.load(open(SRC))
url='https://www.scworld.com/home/security-news/cybercrime/fbi-tallied-467k-cybercrime-complaints-in-2019-totaling-3-5b-in-losses/'
assert not any('467k-cybercrime' in v.get('url','') or '2019_IC3Report' in v.get('url','') for v in s.values())
assert 'scmag_ic3_2019' not in s
d=json.load(open(T))
n=[x for x in d['nodes'] if x['id']=='d1a1'][0]
assert n['src']==[] and len(n['body'])==3
s['scmag_ic3_2019']={'title':'SC Media: FBI tallied 467K cybercrime complaints in 2019, totaling $3.5B in losses (Feb 2020)','url':url}
n['src']=['scmag_ic3_2019']
n['checked']='2026-12'
n['body'].insert(2,"The size of fraud before today's AI tools supports the first half of this. For 2019, the FBI's Internet Crime Complaint Center logged 467,361 complaints with $3.5 billion in reported losses, as SC Media reported in February 2020. The costliest category was business email compromise, at nearly $1.78 billion. Spoofing was among the most reported crimes, and government impersonation among the costliest. So impersonation fraud was already large. That doesn't settle whether AI makes it cheaper or more convincing, which is what the parent's figures and the reply below are about.")
for f,o in ((SRC,s),(T,d)):
    raw=open(f).read()
    open(f,'w').write(json.dumps(o,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes, 2 applied (BEC/EAC scope; "impersonation fraud was
# already large" replaced with "email-based fraud", which the $1.78B figure supports, and the
# no-dollar-figure caveat for government impersonation). Pre-review self-fix: "among the costliest".
