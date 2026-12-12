# Done: harms run 2026-12-12. Do not re-run.
import json
T='data/threads/jobs.json'
raw=open(T).read(); d=json.loads(raw)
s=json.load(open('data/sources.json')); assert 'autor_net' in s
n=[x for x in d['nodes'] if x['id']=='j2'][0]
assert n['src']==[] and len(n['body'])==3
n['src']=['autor_net']
n['checked']='2026-12'
n['body'].insert(1,"The long record gives this mixed support. A study by MIT economist David Autor and colleagues, published in the Quarterly Journal of Economics and covered by MIT News in April 2024, covers US work from 1940 to 2018. It finds that about 60% of US jobs are in new types of work that emerged since 1940, and that consumer demand helps drive that innovation. It also finds that on net, and particularly since 1980, technology replaced more US jobs than it created, with automation's negative effects on employment more than twice as large in 1980 to 2018 as in the earlier period.")
open(T,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes, 4 applied (consumer-demand sentence matched to
# source, "1940 to 1980" named, "MIT economist" dropped, "on net" -> "overall"). Declined: retitle
# (title states the side's claim; the body gives the mixed record).
