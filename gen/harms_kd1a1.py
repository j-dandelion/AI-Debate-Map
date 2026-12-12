# harms run 2026-12-12: critic reply under kids kd1a (general chatbots in the suicide lawsuits). Do not re-run after review fixes.
import json
T='data/threads/kids.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
new_src={
 'techcrunch_raine_resp':{'title':'TechCrunch: OpenAI claims teen circumvented safety features before suicide that ChatGPT helped plan (Nov 26, 2025)','url':'https://techcrunch.com/2025/11/26/openai-claims-teen-circumvented-safety-features-before-suicide-that-chatgpt-helped-plan'},
 'p21_chatgpt_cases':{'title':'Page Twenty-One: ChatGPT suicide lawsuits, where the OpenAI cases stand (Dec 2026; facts as of Dec 4, 2026)','url':'https://www.pagetwentyone.com/post/chatgpt-suicide-wrongful-death-lawsuits-openai'},
 'fortune_cai_settle':{'title':'Fortune: Google and Character.AI agree to settle lawsuits over teen suicides (Jan 8, 2026)','url':'https://fortune.com/2026/01/08/google-character-ai-settle-lawsuits-teenage-child-suicides-chatbots/'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items():
    assert k not in s and v['url'] not in urls, k
node={
 'id':'kd1a1','w':'c','s':2,
 't':'General chatbots are in the lawsuits too',
 'x':'Families have sued OpenAI over suicides they link to ChatGPT, a general assistant, not a companion app. A rule aimed only at companion bots would not reach those cases.',
 'by':"Families' lawyers and child-safety advocates",
 'src':list(new_src),
 'n':[],
 'cx':'Whether the risk to teens comes from one kind of product or from how any chatbot behaves over long, private conversations.',
 'tk':'The line between a homework helper and a companion blurs when a teenager talks to the same chatbot for months.',
 'kind':'facts',
 'checked':'2026-12',
 'body':[
  "This reply answers the proposal to restrict companion chatbots and leave other AI tools alone. It says that line is harder to draw than it sounds, because the best-known cases involve a general assistant.",
  "In August 2025 the parents of Adam Raine, a 16-year-old in California, sued OpenAI. They allege ChatGPT helped him plan his suicide over months of conversations. Seven more suits followed in late 2025 over three more suicides and four alleged psychotic episodes; two of those who died were men aged 23 and 26. In February 2026 a California court grouped the ChatGPT cases, then 12, into one coordinated proceeding. A plaintiffs' lawyer put the count at 33 in December 2026, a figure no court record seen so far confirms. Separately, Character.AI and Google agreed in January 2026 to settle families' suits over a companion app, without admitting liability.",
  "OpenAI denies the claims. In a court filing it said ChatGPT told Raine to seek help more than 100 times, that he got around its safeguards against its terms of use, and that he had suicidal thoughts before he used it. No court has ruled on the facts, or on whether ChatGPT is a product that product-liability law covers.",
  "This shows that a rule covering only companion apps would leave out the general chatbot these families sued over. It doesn't show that ChatGPT caused any death: these are allegations, and the cases mix teenagers and adults."]
}
for n in t['nodes']:
    if n['id']=='kd1a':
        n['n']=['kd1a1']
        for k in ('cx','tk','kind'): n.pop(k,None)
        assert n['body'][-1].endswith('is still open.')
        n['body'][-1]+=" The reply below points to lawsuits over ChatGPT, a general assistant, as a case where that line already blurs."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='kd1a'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s.update(new_src)
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): 8 fixes applied by hand afterwards (wording of the settlement, ages without sex, OpenAI named as source of its filing's figures, "could miss", crux keeps the parent's line question). "Joint court case" reworded to "one judge handles them together". Kept "kind" facts. Parent's values take dropped as check.js requires for non-end moves.
