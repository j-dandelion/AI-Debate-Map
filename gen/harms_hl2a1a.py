# harms run 2026-12-12: defender reply under health hl2a1 (Reichman University RCT of the Kai platform, JAMA Network Open, Apr 2026). Do not re-run after review fixes.
import json
T='data/threads/health.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
new_src={
 'psypost_kai26':{'title':'PsyPost: Conversational AI shows promise in easing symptoms of anxiety and depression (May 6, 2026; on Shoshani et al., JAMA Network Open, Apr 2026)','url':'https://www.psypost.org/conversational-ai-shows-promise-in-easing-symptoms-of-anxiety-and-depression/'},
 'eurekalert_kai26':{'title':'EurekAlert (Reichman University): AI conversational agent trial for psychiatric symptoms (May 18, 2026)','url':'https://www.eurekalert.org/news-releases/1128633'},
 'md_kai26':{'title':'Medical Dialogues: Conversational AI platform provides modest mental health benefits in students (2026; on JAMA Netw Open 2026;9(4):e266713)','url':'https://medicaldialogues.in/amp/psychiatry/news/conversational-ai-platform-provides-modest-mental-health-benefits-in-students-with-anxiety-and-depression-jama-169248'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items(): assert k not in s and v['url'] not in urls, k
node={'id':'hl2a1a','w':'d','s':2,
 't':'In a 2026 trial, a chatbot with human backup eased student anxiety',
 'x':"In a randomized trial of 995 distressed Israeli students, those given a support chatbot for 12 weeks reported less anxiety than those in group therapy or on a waiting list. The platform alerts a human team when it detects risk.",
 'by':'Digital mental-health researchers and AI defenders',
 'src':list(new_src),'n':[],
 'cx':'Whether purpose-built chatbots with human crisis backup can deliver what general chatbots fail to in tests, and whether trials run with a platform\'s own staff can settle it.',
 'tk':"A tested, supervised tool is a different thing from a general chatbot left alone with someone in crisis; the evidence so far supports the first more than the second.",
 'kind':'facts','checked':'2026-12',
 'body':[
  "This reply answers the claim that, in tests, chatbots rarely assess suicide risk the way clinicians do. It says lab prompts aren't the only evidence: a randomized trial measured what happened to real people over three months.",
  "The trial, published in JAMA Network Open in April 2026, assigned 995 students in Israel with emotional distress to one of three groups: 12 weeks with an AI support platform called Kai, in-person group therapy, or a waiting list. The chatbot group reported a larger drop in anxiety than both other groups, and less depression than the waiting list. Coverage reported no serious adverse effects. Kai is built for this purpose and differs from a general chatbot: it draws on standard talk-therapy methods, and a human support team is alerted when the system detects acute distress or risk.",
  "This shows that a purpose-built chatbot with human backup can help some people in a trial. It doesn't show that general chatbots are safe in a crisis, which is what the tests measured. The gains were described as modest, outcomes were self-reported, many participants dropped out by the follow-up, and the lead author, Anat Shoshani, is also chief psychologist at Kai.ai, the company behind the platform."]}
for n in t['nodes']:
    if n['id']=='hl2a1':
        n['n']=['hl2a1a']
        for kk in ('cx','tk','kind'): n.pop(kk,None)
        assert n['body'][-1].endswith('current versions.')
        n['body'][-1]+=" The reply below points to a 2026 trial in which a chatbot with human backup eased student anxiety."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='hl2a1'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s.update(new_src)
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): fixes 1-11 applied by hand afterwards (drop in anxiety, "modestly", PTSD null result, press coverage attribution, crux on supervised support vs none, by line discloses the Kai.ai link). Not applied: adding the JAMA Network Open paper itself, which wasn't opened this run (doi 10.1001/jamanetworkopen.2026.6713; add after reading it).
