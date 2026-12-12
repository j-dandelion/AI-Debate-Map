# harms run 2026-12-12: defender reply under connect h1a1a (eSafety's enforcement got changes). Do not re-run after review fixes.
import json
T='data/threads/connect.json'
raw=open(T).read(); t=json.loads(raw)
node={'id':'h1a1a1','w':'d','s':2,
 't':'Where a regulator pushed, the apps changed',
 'x':"After Australia's review, Character.AI added age checks for Australian users, Nomi promised more, Chai put companion chats behind a subscription, and Chub AI left the country. Codes with fines of up to A$49.5 million now back the rules.",
 'by':'Online-safety regulators and supporters of targeted rules',
 'src':['esafety_companions26'],'n':[],
 'cx':'Whether enforcement one country at a time can keep up with apps that can move, block a market or launch under a new name.',
 'tk':'The Australian case shows pressure works on the apps a regulator looks at; the open question is the ones it doesn\'t.',
 'kind':'facts','checked':'2026-12',
 'body':[
  "This reply answers the point that age checks at four companion apps were weak when Australia's online-safety regulator reviewed them. It accepts the findings. It says the same review shows that targeted rules, enforced, change what apps do.",
  "Each of the four apps responded. Character.AI introduced age assurance, meaning checks on a user's age, for Australian users. Nomi committed to adding more. Chai now requires a subscription to chat with its companions, and Chub AI blocked Australian users and withdrew from the country. Australia's Age-Restricted Material Codes are now in force, and an app that breaches a direction to comply can face civil penalties of up to A$49.5 million.",
  "On this view, the gaps the regulator found are a case for enforcing rules like these elsewhere, not proof that limits on companion apps can't work.",
  "This shows that the apps changed once a regulator with penalties asked. It doesn't show the new checks are effective, and an app leaving one country, as Chub AI did, protects children there but not anywhere else."]}
for n in t['nodes']:
    if n['id']=='h1a1a':
        n['n']=['h1a1a1']
        for kk in ('cx','tk','kind'): n.pop(kk,None)
        assert n['body'][-1].endswith('match the US market.')
        n['body'][-1]+=" The reply below says that where the regulator pushed, the apps changed."
t['nodes'].insert([i for i,n in enumerate(t['nodes']) if n['id']=='h1a1a'][0]+1,node)
print(sum(len(p.split()) for p in node['body']))
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): 7 of 8 applied by hand afterwards (title and closing without a causal claim, codes glossed, tk and crux reworded, parent pointer updated). Kept "a direction to comply ... civil penalties": that wording is on the eSafety page as read; the reviewer's excerpt was shortened.
