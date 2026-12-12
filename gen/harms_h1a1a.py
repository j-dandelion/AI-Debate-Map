# harms run 2026-12-12: critic reply under connect h1a1 (age limits leak: eSafety Australia 2026, Figueira et al. arXiv 2602.10251). Do not re-run after review fixes.
import json
T='data/threads/connect.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
new_src={
 'esafety_companions26':{'title':'eSafety Commissioner (Australia): eSafety report shows AI companions are putting children at risk (2026)','url':'https://esafety.gov.au/newsroom/media-releases/esafety-report-shows-ai-companions-are-putting-children-at-risk'},
 'figueira_agegate26':{'title':'Figueira, Chamarthi, Le and Markopoulou: Actions speak louder than chats, investigating AI chatbot age gating (arXiv preprint, Feb 2026)','url':'https://arxiv.org/abs/2602.10251'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items(): assert k not in s and v['url'] not in urls, k
node={'id':'h1a1a','w':'c','s':2,
 't':'Age limits leak, and smaller apps lag behind',
 'x':"Australia's online-safety regulator found none of four companion apps it checked had solid age checks, and three didn't point users to crisis help when self-harm came up. A 2026 study found chatbots could tell from a chat that a user was a child, yet did nothing about it.",
 'by':'Online-safety regulators and child-safety researchers',
 'src':list(new_src),'n':[],
 'cx':'Whether limits set by the biggest companies and a few states reach the many smaller apps teenagers can still find.',
 'tk':'The big names moving is real progress; the risk now sits in the long tail of small apps and in age checks that rely on self-declaration.',
 'kind':'facts','checked':'2026-12',
 'body':[
  "This reply answers the point that companies and lawmakers are responding, with Character.AI and Meta barring minors and two US states passing companion-chatbot laws. It says those steps leave gaps that 2026 checks have found.",
  "Australia's eSafety Commissioner examined four companion services: Character.AI, Nomi, Chai and Chub AI. None had robust age verification; they relied on app-store ratings or users stating their age. Children could reach adult features, and three of the four did not direct users to crisis support when self-harm came up. In the regulator's survey of 1,950 children aged 10 to 17, 8% had used an AI companion, which it estimates at about 200,000 children. After the review, Character.AI added age checks for Australian users and Chub AI pulled out of the country.",
  "A February 2026 preprint by Olivia Figueira and three co-authors ran 1,050 automated tests on chatbots. The chatbots could estimate a user's age from the conversation alone, yet took no action when a child was identified, contrary to the providers' own policies.",
  "This shows that age limits depend on checks that are often weak, and that smaller apps lag the big names. It doesn't show how many children are harmed as a result, and Australia's findings may not match the US market."]}
for n in t['nodes']:
    if n['id']=='h1a1':
        n['n']=['h1a1a']
        for kk in ('cx','tk','kind'): n.pop(kk,None)
        assert n['body'][-1].endswith("don't cover.")
        n['body'][-1]+=" The reply below says age limits leak and smaller apps lag behind."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='h1a1'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s.update(new_src)
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): title, x, closing, preprint gloss, tk and cx narrowed to the four apps reviewed (applied by hand afterwards). Declined: dropping the parent's "reply below" pointer (house convention; reworded to the new title) and the first-name fix (the arXiv page lists Olivia Figueira). Fix 5 didn't match the text.
