# neq3 (does a typical AI text prompt use little energy?) moves from unknown to leans yes.
# Checked directly (Dec 14, from the sources' own pages): Epoch AI (Feb 2025): a typical GPT-4o text
# query likely uses roughly 0.3 Wh, "somewhere between a negligible to a small portion of everyday
# electricity usage", rising to 2.5 to 40 Wh for very long inputs; other assumptions give 0.1 to 4 Wh.
# Joule (Aug 2026), Microsoft Research: median 0.31 Wh (IQR 0.16 to 0.60) for models over 200B parameters
# in optimized serving, consistent with Epoch (0.30), Jegham et al. (0.42) and Google (0.24).
# Microsoft and Google sell AI, so Epoch is the independent source; the Joule paper (all Microsoft
# authors) is the peer-reviewed comparison. Review (Dec 14, Opus reviewer; kept leans): the 0.31 Wh
# median assumes highly optimized serving of models over 200B parameters. Energy eq3 covers reasoning, image and video tasks.
import json
P='data/threads/noethics.json'
d=json.load(open(P)); s=json.load(open('data/sources.json'))
s.setdefault('epoch_chatgpt_energy',{'title':'Epoch AI: How much energy does ChatGPT use? (Feb 2025)','url':'https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use'})
s.setdefault('joule_inference26',{'title':'Joule: Energy use of AI inference, efficiency pathways, and test-time scaling (Microsoft Research, Aug 2026)','url':'https://www.cell.com/joule/fulltext/S2542-4351(26)00114-5'})
for q in d['qs']:
    if q['id']=='neq3':
        q['level']='leans'
        q['says']="Leans yes for a short text prompt, about a third of a watt-hour; long or reasoning prompts use far more"
        q['basis']=("Google reported in 2025 that a median text prompt to its Gemini assistant uses about 0.24 watt-hours, roughly what a TV uses in under nine seconds. "
            "Epoch AI, an independent research group, estimated in 2025 that a typical GPT-4o text query uses roughly 0.3 watt-hours, a negligible to small share of everyday electricity use, "
            "but 2.5 to 40 watt-hours for very long inputs; other assumptions move it between 0.1 and 4. "
            "A 2026 peer-reviewed study by Microsoft researchers in Joule estimated a median of 0.31 watt-hours for models over 200 billion parameters in highly optimized production serving, and found the published estimates (0.24 to 0.42) consistent with it. "
            "Reasoning, image and video tasks use far more (see the energy debate). "
            "Per-prompt figures don't show total demand: the IEA's work on AI's energy use is about data centers' total demand, which a critic's reply treats as a planning problem for whole regions.")
        q['quality']="one independent estimate and a peer-reviewed comparison that agree with company figures; all are estimates or a company's own measurement"
        q['change']="Measurements across services showing typical prompts using several watt-hours, or typical use shifting to long and reasoning prompts."
        for k in ['epoch_chatgpt_energy','joule_inference26']:
            if k not in q['src']: q['src'].append(k)
        q['indep']=['epoch_chatgpt_energy']
        q['checked']='2026-12'
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
with open('data/sources.json','w') as f: json.dump(s,f,indent=1,ensure_ascii=False); f.write('\n')
# Idempotent.
