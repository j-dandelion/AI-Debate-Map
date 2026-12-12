# harms run 2026-12-12: defender reply under fakes d1a1a (FBI IC3 2025: AI-tagged share of reported losses). Do not re-run after review fixes.
import json
T='data/threads/fakes.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
new_src={
 'pymnts_ic3_2025':{'title':"PYMNTS: FBI flags $893 million in AI-driven scams (Apr 7, 2026; on the FBI's 2025 Internet Crime Report)",'url':'https://www.pymnts.com/news/security-and-risk/2026/fbi-flags-893-million-in-ai-driven-scams/'},
 'secureworld_ic3_ai':{'title':'SecureWorld: FBI says AI-enabled fraud topped $893M in 2025, real toll likely far higher (2026)','url':'https://www.secureworld.io/industry-news/ai-enabled-fraud-topped-893m-fbi'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items(): assert k not in s and v['url'] not in urls, k
node={
 'id':'d1a1a1','w':'d','s':2,
 't':'Reported AI fraud is still a small share of fraud',
 'x':"In the FBI's 2025 count, complaints that mentioned AI made up about $893 million of $20.9 billion in reported cybercrime losses, roughly 4%. Most reported losses came from scams where victims named no AI role.",
 'by':'AI defenders and some fraud analysts',
 'src':list(new_src),
 'n':[],
 'cx':"Whether AI's share of fraud is small, or only hard to see in reports that depend on victims noticing it.",
 'tk':'The FBI figure is a floor from the first year it was counted; the next few reports will show more than this one.',
 'kind':'facts',
 'checked':'2026-12',
 'body':[
  "This reply answers the claim that making a crime cheaper matters, because cloned voices and faked videos put old scams within reach of more criminals. It doesn't deny that. It says the losses measured so far are a small part of the fraud problem.",
  "The FBI's Internet Crime Complaint Center counted AI separately for the first time in its 2025 report, released in April 2026. It logged 22,364 complaints that mentioned AI, with $893 million in losses. That year it received about 1 million complaints in all, reporting $20.9 billion in losses, so the AI-tagged share was roughly 4%. In investment fraud, the costliest category at about $8.6 billion, AI was named in under 8% of losses.",
  "On this view, rules aimed only at AI tools would leave most reported losses untouched, and the bigger gains lie in fighting fraud as a whole.",
  "This shows that AI is not yet behind most reported fraud losses in the US. It doesn't show the true share: the FBI figures count only cases where victims noticed an AI role and said so, and coverage of the report calls them a floor. Victims often can't tell a cloned voice or a faked video from the real thing. And with one year of data, the figures say nothing yet about the trend."]
}
for n in t['nodes']:
    if n['id']=='d1a1a':
        n['n']=['d1a1a1']
        for k in ('cx','tk','kind'): n.pop(k,None)
        assert n['body'][-1].endswith('without them.')
        n['body'][-1]+=" The reply below says reported AI fraud is still a small share of fraud: about 4% of US cybercrime losses reported to the FBI in 2025."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='d1a1a'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
s.update(new_src)
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): 7 of 8 fixes applied by hand afterwards (title and x narrowed to reported losses, "AI was tied to", softened tk and para 3, by line trimmed, "floor" glossed as "minimum"). Declined: deleting the parent's "reply below" sentence, since parent bodies name their replies by house convention.
