# Done: harms run 2026-12-12. Do not re-run.
import json
T='data/threads/slop.json'
raw=open(T).read(); d=json.loads(raw)
s=json.load(open('data/sources.json')); assert 'pew_aio' in s
n=[x for x in d['nodes'] if x['id']=='sp2a'][0]
assert n['src']==[] and len(n['body'])==3
n['src']=['pew_aio']
n['checked']='2026-12'
n['body'].insert(2,"The same Pew data fits this reading but can't confirm it. Pew tracked the browsing of 900 US adults in March 2025. Users ended their browsing session on 26% of pages with an AI summary, compared with 16% of pages with only regular results, which is what would happen if the summary answered the question. But Pew didn't measure whether the summary was right or whether users were satisfied, and users clicked a link cited inside the summary on just 1% of visits to such pages, so few checked its sources.")
open(T,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes, 4 applied (inference hedged, "findings cited here",
# "clicked through", paraphrase loosened). Declined: moving the closing pointer paragraph (house convention).
