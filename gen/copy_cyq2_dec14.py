# copy cyq2 ("downloading pirated books for an AI library fair use?") said "in the one ruling" though
# training tnq2 (reviewed) records a second ruling: Judge Chhabria (Kadrey v. Meta) judged Meta's
# shadow-library downloads by their end purpose, training. cyq2 now matches tnq2: contested, two trial
# courts split; the basis names the Meta ruling in tnq2's wording. Found by the near-duplicate scan.
import json
P='data/threads/copy.json'; d=json.load(open(P)); s=json.load(open('data/sources.json'))
assert 'kadrey_goodwin' in s
ADD=(" In the Meta case, Judge Chhabria judged Meta's downloads from shadow libraries by their end purpose, training, "
     "and found they didn't tip that factor against Meta. No appeals court has ruled.")
for q in d['qs']:
    if q['id']=='cyq2':
        q['level']='contested'
        q['says']="Contested; two trial courts split"
        q['basis']=q['basis'].split(' In the Meta case,')[0]
        if ADD.strip() not in q['basis']: q['basis']=q['basis'].rstrip()+ADD
        if 'kadrey_goodwin' not in q['src']: q['src'].append('kadrey_goodwin')
        q['quality']="two trial-court rulings that took different approaches, and the settlement that followed one of them"
        q['change']="An appeals court ruling on pirated copies used for training."
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
# Idempotent.
