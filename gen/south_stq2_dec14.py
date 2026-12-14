# south stq2 asks exactly the same question as wealth wlq9 ("Is the AI usage gap between richer and
# poorer countries widening?"), which moved to contested today after review. Found by a cross-debate
# scan for near-identical questions with different verdicts. Copy wlq9's reviewed verdict and basis so
# the two debates agree; stq2's own move ratings (gs1a fits, gs1 partly) are unchanged.
import json
w=json.load(open('data/threads/wealth.json'))
src=[q for q in w['qs'] if q['id']=='wlq9'][0]
assert src['q']=="Is the AI usage gap between richer and poorer countries widening?"
P='data/threads/south.json'; d=json.load(open(P))
for q in d['qs']:
    if q['id']=='stq2':
        assert q['q']==src['q']
        for k in ['level','says','basis','quality','change','checked']:
            q[k]=src[k]
        for k in src['src']:
            if k not in q['src']: q['src'].append(k)
        if src.get('indep'): q['indep']=list(src['indep'])
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
# Idempotent.
