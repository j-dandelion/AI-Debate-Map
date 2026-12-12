# harms run 2026-12-12: defender reply under kids kd1a1 (the counterfactual argument: Tappin 2026, Ferguson 2025). Do not re-run after review fixes.
import json
T='data/threads/kids.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
new_src={
 'tappin_counterfactual26':{'title':"Ben Tappin: Are AI chatbots harmful or beneficial? It depends what would've happened otherwise (Substack, Jun 8, 2026)",'url':'https://benmtappin.substack.com/p/are-ai-chatbots-harmful-or-beneficial'},
 'freethink_panic25':{'title':'Christopher Ferguson: A tragedy, a lawsuit, and the birth of an AI moral panic (Freethink opinion, Sept 5, 2025)','url':'https://www.freethink.com/artificial-intelligence/chatbot-suicide-moral-panic'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items(): assert k not in s and v['url'] not in urls, k
node={'id':'kd1a1a','w':'d','s':2,
 't':"A lawsuit can't show what would have happened without the chatbot",
 'x':"A chatbot being present in a tragedy doesn't show it made things worse than the alternatives a struggling teenager had. Studies of chatbot harm reach different answers depending on what they compare it with.",
 'by':'Some researchers and commentators wary of a moral panic',
 'src':list(new_src),'n':[],
 'cx':'What a chatbot should be compared with: a trained counselor, a friend, a search engine, or being alone at 3 a.m.',
 'tk':'Both the lawsuits and the counterfactual case are arguments, not findings; what the court records show about these conversations will matter more than either.',
 'kind':'values','checked':'2026-12',
 'body':[
  "This reply answers the point that general chatbots such as ChatGPT are named in the suicide lawsuits, not only companion apps. It doesn't deny the deaths or the suits. It says a lawsuit shows a chatbot was part of a tragedy, not that the chatbot made the outcome worse than what would have happened otherwise.",
  "In a June 2026 essay, the researcher Ben Tappin argued that whether a chatbot harms or helps depends on the comparison. A study in Science found chatbots affirmed users' actions far more often than humans did, but the humans were Reddit posters and advice columnists, not a user's friends. In another study, chatting with a chatbot eased loneliness more than watching YouTube, and about as much as chatting with an anonymous stranger. Change the comparison and the sign of an effect can flip.",
  "Writing about the first Character.AI suit in 2025, the psychologist Christopher Ferguson read the bot's messages as mostly trying to talk the teenager out of suicide, and warned that lawmakers were acting ahead of the research. He still allowed that companies could be faulted for not flagging a user in crisis.",
  "This shows that the lawsuits alone can't settle whether chatbots raise the risk for teenagers. It doesn't show that they don't: no study yet measures what happens to at-risk teens with and without chatbot access, and the cases are still in discovery."]}
for n in t['nodes']:
    if n['id']=='kd1a1':
        n['n']=['kd1a1a']
        for kk in ('cx','tk','kind'): n.pop(kk,None)
        assert n['body'][-1].endswith('teenagers and adults.')
        n['body'][-1]+=" The reply below says a lawsuit can't show what would have happened without the chatbot."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='kd1a1'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s.update(new_src)
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): fixes 1-8 applied by hand afterwards (title "alone", lawsuits as allegations, Garcia named, plain wording, by line without "moral panic", crux on presence vs. effect, closing limited to what the essays draw on). Declined: removing the parent's pointer sentence (house convention; reworded) and restoring cx/tk on a non-end move (check.js forbids it).
