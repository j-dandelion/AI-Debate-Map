# rcq3 (have US chip export limits slowed China's AI?) moves from unknown to leans yes.
# Checked directly (Dec 14): USCC 2026 annual report ch. 8 (Nov 18, 2026): controls "disrupted
# China's access to advanced computing capabilities and slowed the development of its indigenous
# semiconductor ecosystem, even as Chinese firms continue to make progress"; controls did not drive
# indigenization but added urgency. East Asia Forum (Sep 9, 2026), Erich Grunewald of IAPS: Chinese
# firms owned about 5% of world AI compute through official channels at end-2025 (Epoch estimate);
# smuggling and rented cloud add some; Chinese AI leaders have said the bans hold them back; the
# counterfactual can't be observed directly. Reviewer fixes (checked in the same EAF text): smuggled
# and rented compute each about 3% or more of world compute; Epoch index gap four to ten months. Both sources favor the controls, which the basis says.
import json
P='data/threads/race.json'
d=json.load(open(P)); s=json.load(open('data/sources.json'))
s.setdefault('uscc_ch8_26',{'title':'U.S.-China Economic and Security Review Commission: 2026 Annual Report, Chapter 8, Silicon to Sovereignty (Nov 2026)','url':'https://www.uscc.gov/annual-report/2026/chapter-8-silicon-to-sovereignty-chinas-bid-to-control-the-ai-tech-stack'})
s.setdefault('eaf_controls26',{'title':"East Asia Forum: China's AI models aren't proof that US chip controls have failed (Sep 2026)",'url':'https://eastasiaforum.org/2026/09/09/chinas-ai-models-arent-proof-that-us-chip-controls-have-failed'})
for q in d['qs']:
    if q['id']=='rcq3':
        q['level']='leans'
        q['says']="Leans yes for access to computing power; how much it held back China's models can't be measured directly"
        q['basis']=("A congressional commission found in November 2026 that the limits disrupted China's access to advanced computing and slowed its own chip industry, "
            "even as Chinese firms kept making progress, and that they added urgency to China's self-reliance push rather than starting it. "
            "An Institute for AI Policy and Strategy researcher cited an estimate that Chinese companies owned about 5% of the world's AI computing power through official channels at the end of 2025, "
            "a figure that leaves out smuggled chips and rented cloud capacity, each separately estimated at about 3% or more of world computing power, and noted that Chinese AI leaders have said the bans hold them back. "
            "Leading Chinese models trailed leading US ones by about four to ten months of progress on one benchmark index in September 2026, and how good they would be without the limits can't be observed. "
            "Both sources favor the controls. Council on Foreign Relations experts also judged the US lead to be holding, while other analysts argue the limits pushed China to build its own chips.")
        q['change']="Measurements of Chinese labs' computing power and model progress that separate the limits' effect from other causes, or Chinese firms closing the chip gap."
        for k in ['uscc_ch8_26','eaf_controls26']:
            if k not in q['src']: q['src'].append(k)
        q['indep']=['uscc_ch8_26']
        q['checked']='2026-12'
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
with open('data/sources.json','w') as f: json.dump(s,f,indent=1,ensure_ascii=False); f.write('\n')
# Idempotent.
