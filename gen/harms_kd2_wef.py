# Done: harms run 2026-12-12. Do not re-run.
import json
SRC='data/sources.json'; T='data/threads/kids.json'
s=json.load(open(SRC))
url='https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/'
assert not any('future-of-jobs-report-2025' in v.get('url','') for v in s.values())
assert 'wef_foj25' not in s
d=json.load(open(T))
n=[x for x in d['nodes'] if x['id']=='kd2'][0]
assert n['src']==[] and len(n['body'])==3
s['wef_foj25']={'title':'World Economic Forum: Future of Jobs Report 2025, press release (Jan 2025)','url':url}
n['src']=['wef_foj25']
n['checked']='2026-12'
n['body'].insert(2,"Employer surveys point the same way. The World Economic Forum's Future of Jobs Report 2025, drawing on over 1,000 companies in 55 economies, found that employers expect skills in AI and big data, along with networks and cybersecurity, to grow fastest in demand, and nearly 40% of the skills jobs require to change by 2030. Half of employers planned to reorient their business toward opportunities from AI, and 41% planned to shrink their workforce as AI automates tasks. These are employers' expectations, not measurements, and they say nothing about the age at which children should start using AI.")
for f,o in ((SRC,s),(T,d)):
    raw=open(f).read()
    open(f,'w').write(json.dumps(o,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes, 3 applied ("technology" per source wording, opening
# softened with a no-share-of-jobs caveat, long sentence split).
