# Done: harms run 2026-12-12. Do not re-run. (bcg_jagged URL now redirects to aiinstitute.hbs.edu/back-to-the-beginnings-of-ai-at-work/)
import json
T='data/threads/trust.json'
raw=open(T).read(); d=json.loads(raw)
s=json.load(open('data/sources.json')); assert 'bcg_jagged' in s
n=[x for x in d['nodes'] if x['id']=='tr1'][0]
assert n['src']==[] and len(n['body'])==3
n['src']=['bcg_jagged']
n['checked']='2026-12'
n['body'].insert(2,"A field experiment with 758 Boston Consulting Group consultants, first released in September 2023 and published in Organization Science in March 2026, shows both halves of the comparison. On a task the model handled well, consultants with GPT-4 completed 12.2% more subtasks, worked about 25% faster and produced work rated about 32% higher in quality. On a task outside what the model handled well, accuracy fell from 84.5% without AI to 70.6% with it. Help on some tasks and confident errors on others is what the colleague comparison predicts, but the drop suggests many users didn't catch the errors.")
open(T,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes, 2 applied ("trial", closing sentence limited to what
# the figures show). Also updated bcg_jagged's URL to the page it now redirects to.
