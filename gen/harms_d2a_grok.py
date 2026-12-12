# Done: harms run 2026-12-12. Do not re-run.
import json
T='data/threads/fakes.json'
raw=open(T).read(); d=json.loads(raw)
s=json.load(open('data/sources.json')); assert 'grok_ca' in s
n=[x for x in d['nodes'] if x['id']=='d2a'][0]
assert n['src']==[] and len(n['body'])==3
n['src']=['grok_ca']
n['checked']='2026-12'
n['body'].insert(2,"The California attorney general's January 14, 2026 announcement backs the point about design. It says xAI built Grok's image models to include what the company calls a 'spicy mode' that generates explicit content, and used that mode as a marketing point. It opened an investigation into whether and how xAI broke the law. The announcement doesn't compare xAI with other AI companies, so the claim that most major labs block this still needs its own evidence.")
open(T,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes. Applied: close paraphrase reworded. Declined: moving
# the closing "reply below" paragraph (house convention); dropping "most major labs block this" from
# x (it is the side's claim; the new paragraph now says it lacks evidence); first paragraph's EU/scale
# details (they restate the parent, which cites grok_count); retitle (title states the side's view).
