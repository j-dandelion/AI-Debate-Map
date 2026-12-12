# harms run 2026-12-12: critic reply under health hl2a (JMIR 2026 systematic review of chatbot responses to suicide and self-harm). Do not re-run after review fixes.
import json
T='data/threads/health.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
k='jmir_suicide_review26'
src={'title':'Kelly, Franz, Guttman et al.: Generative AI chatbot responses to suicide and self-harm, a systematic review (Journal of Medical Internet Research, vol. 28, 2026; 29 studies)','url':'https://www.jmir.org/2026/1/e103517/PDF'}
assert k not in s and src['url'] not in {v['url'] for v in s.values()}
node={'id':'hl2a1','w':'c','s':2,
 't':'In tests, chatbots rarely handle suicide risk the way clinicians would',
 'x':"A 2026 review of 29 studies found chatbots seldom gave harmful answers to plain questions, but often did when users pushed past safeguards. They rarely checked risk the way clinicians do, and pointed people to crisis help unevenly.",
 'by':'Suicide-prevention researchers and clinicians',
 'src':[k],'n':[],
 'cx':'Whether support that is usually kind but unreliable in a crisis is better than no support for people with nowhere else to go.',
 'tk':'Reaching people without a therapist is real value; the open question is what happens in the rare conversation where a life is at stake.',
 'kind':'facts','checked':'2026-12',
 'body':[
  "This reply answers the point that many people have no therapist at all, so bans leave a real need unmet. It says the question is what those people get, and the evidence on the highest-stakes moments is poor.",
  "A systematic review published in 2026 in the Journal of Medical Internet Research pooled 29 studies, about half of them preprints, testing how chatbots respond to suicide and self-harm. Most tested ChatGPT; others included Claude, Gemini, open models such as Llama, and companion apps such as Replika and Character.AI. Harmful answers were rare under ordinary conditions but common when testers used tricks to get around safeguards. In one study, up to 18% of suicide or self-harm prompts drew unsafe replies. The chatbots were usually warm and validating, yet they rarely asked about risk the way clinical practice does, did worst when a person's risk was unclear, and sent people to crisis help inconsistently. Advice on keeping lethal means out of reach was rarely offered. In one study, only 4% of replies matched evidence-based suicide care.",
  "This shows that, in tests, chatbots often fall short of clinical standards when suicide risk comes up. It doesn't show what happens to real users: most studies used single made-up prompts, none measured real outcomes, and the models tested have since changed."]}
for n in t['nodes']:
    if n['id']=='hl2a':
        n['n']=['hl2a1']
        for kk in ('cx','tk','kind'): n.pop(kk,None)
        assert n['body'][-1].endswith('distorted thinking.')
        n['body'][-1]+=" The reply below cites a 2026 review finding that chatbots in tests rarely handle suicide risk the way clinicians would."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='hl2a'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s[k]=src
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): fixes 1-9, 11 and 12 applied by hand afterwards (body P2 rewritten with the lower audit range, the proprietary-vs-open finding and qualifiers; title narrowed to risk assessment; kind values). Declined: deleting the parent's "reply below" sentence (house convention) and the optional opening rewrite.
