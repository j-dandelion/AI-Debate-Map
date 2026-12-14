# opq2 (is business use of AI concentrated in a few providers?) is the same question as smallbiz sbq5,
# which moved to leans yes today after review (Menlo 2026: Anthropic and OpenAI 86% of enterprise API
# spend, up from 67%, Google 9%; Ramp AI Index, October 2026: 44.8% of businesses pay Anthropic, 40.6%
# OpenAI, xAI 6.3%). Aligned here so the two debates agree. The WEF piece's 88% (Menlo's 2025 figure,
# three providers) stays as the piece's own citation. Checked against sbq5's reviewed text and sources.
import json
P='data/threads/open.json'
d=json.load(open(P)); s=json.load(open('data/sources.json'))
assert 'menlo_ent26' in s and 'ramp_aiindex_nov26' in s
for q in d['qs']:
    if q['id']=='opq2':
        q['level']='leans'
        q['says']="Leans yes; two providers take most business spending"
        q['basis']=("A World Economic Forum opinion piece cites a 2025 Menlo Ventures estimate that three providers accounted for about 88% of US companies' production use of AI through APIs. "
            "Menlo's 2026 report, from a survey of about 400 US enterprise AI decision-makers, estimates that Anthropic and OpenAI took 86% of enterprise spending on AI model APIs, up from 67%, with Google at 9%; "
            "Menlo invests in Anthropic. Ramp's spending data from its business customers, a different measure, found 44.8% paying Anthropic and 40.6% paying OpenAI in October 2026, with xAI next at 6.3%. "
            "Both lean toward larger or tech-forward US firms, and spending on AI built into cloud and office products may not count.")
        q['change']="An independent survey of which providers businesses use, including AI bought inside cloud and office products."
        for k in ['menlo_ent26','ramp_aiindex_nov26']:
            if k not in q['src']: q['src'].append(k)
        q['indep']=['ramp_aiindex_nov26']
        q['checked']='2026-12'
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
# Idempotent.
