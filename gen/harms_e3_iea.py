# Done: harms run 2026-12-12. Do not re-run.
import json
T='data/threads/energy.json'
raw=open(T).read(); d=json.loads(raw)
s=json.load(open('data/sources.json')); assert 'iea' in s
n=[x for x in d['nodes'] if x['id']=='e3'][0]
assert n['src']==[] and len(n['body'])==3
n['src']=['iea']
n['checked']='2026-12'
n['body'].insert(2,"Global figures give the comparison some support. The International Energy Agency's 2025 Energy and AI report put data centres at about 1.5% of the world's electricity use in 2024, and expected them to account for about a tenth of global demand growth to 2030, less than industrial motors, air conditioning in homes and offices, or electric vehicles. The same report shows where the comparison weakens: in the United States, it expects data centres to account for nearly half of electricity demand growth to 2030, and in advanced economies more than a fifth. So the case for singling out AI is stronger in some countries than worldwide.")
open(T,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes. Applied: "data centres" -> "data centers" (map
# convention), source list reworded. Declined: re-sourcing the "four times faster" line; it describes
# the reply below (e3a), which cites iea_dem for it. Added "for electricity" per reviewer note.
