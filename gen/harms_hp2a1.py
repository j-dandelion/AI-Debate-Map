# harms run 2026-12-12: critic reply under hype hp2a (recorded incidents rising; deepfake abuse needed a new federal law). Do not re-run after review fixes.
import json
T='data/threads/hype.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
k='aiindex26_rai'
src={'title':'Stanford HAI: AI Index Report 2026, chapter 3, responsible AI (Apr 2026)','url':'https://hai.stanford.edu/assets/files/ai_index_report_2026_chapter_3_responsible_ai.pdf'}
assert k not in s and src['url'] not in {v['url'] for v in s.values()}
node={'id':'hp2a1','w':'c','s':2,
 't':'Some of the harms in view needed new laws',
 'x':"Recorded AI incidents rose from 233 in 2024 to a record 362 in 2025. And for deepfake nudes, existing law wasn't enough: Congress passed the first broad federal protection in 2025, and platforms' removal duties began in 2026.",
 'by':'AI ethics researchers and online-safety advocates',
 'src':[k,'takeitdown','ftc_tida26'],'n':[],
 'cx':'Whether existing law, applied to new tools, covers the harms already seen, or whether each new harm needs its own rule.',
 'tk':'Starting from measured harms is sound, but the record so far shows that existing law often needed new pieces to reach them.',
 'kind':'facts','checked':'2026-12',
 'body':[
  "This reply answers the call to regulate only the harms already in view, using existing law on fraud, defamation, consumer protection and civil rights. It accepts the focus on concrete harms. It says the harms in view are growing, and some of them needed new laws.",
  "The Stanford AI Index 2026 counts 362 incidents logged in the AI Incident Database in 2025, a record, up from 233 in 2024. The database collects documented cases where AI caused or nearly caused harm. The report warns that its coverage leans toward English-language media and high-profile cases, so the count tracks what gets reported as much as what happens.",
  "Sexual deepfakes show the gap. In May 2025 Congress passed the TAKE IT DOWN Act, which law firm Orrick called the first significant bipartisan federal law to give a baseline of protection against sharing intimate images without consent, including AI-made ones. Almost forty states already had some online-abuse law, but the federal crime and the duty for platforms to remove reported images within 48 hours were new; the FTC began enforcing that duty in May 2026.",
  "This shows that measured harms are rising and that at least one of them needed a new law rather than old law applied to a new tool. It doesn't show that rules aimed at speculative risks are justified, which is the other half of the parent's point."]}
for n in t['nodes']:
    if n['id']=='hp2a':
        n['n']=['hp2a1']
        for kk in ('cx','tk','kind'): n.pop(kk,None)
        assert n['body'][-1].endswith('most capable systems.')
        n['body'][-1]+=" The reply below says some of the harms in view needed new laws."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='hp2a'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s[k]=src
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): all 6 fixes applied by hand afterwards (signed May 19, 2025; Orrick's wording paraphrased; "recorded" not "growing"; tk limited to one clear case; crux keeps the speculative-risk half). takeitdown and ftc_tida26 already existed in sources.json.
