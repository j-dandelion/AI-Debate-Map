# harms run 2026-12-12: evidence refresh in fakes d1c with Grohmann, Halle and Appel (2026) on the liar's dividend for video. Do not re-run after review fixes.
import json
T='data/threads/fakes.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
k='grohmann_liars26'
src={'title':"Grohmann, Halle and Appel: Deepfake! A liar's dividend for audiovisual material (Psychology of Popular Media, 2026; accepted manuscript)",'url':'https://www.mcm.uni-wuerzburg.de/fileadmin/06110000/2026/Grohmann__Halle___Appel_2026__Preprint_.pdf'}
assert k not in s and src['url'] not in {v['url'] for v in s.values()}
n=[n for n in t['nodes'] if n['id']=='d1c'][0]
old="The tactic mostly failed against video evidence."
assert n['x'].endswith(old)
n['x']=n['x'][:-len(old)]+"The tactic mostly failed against video in that study, though a smaller 2026 experiment found it can work on video too."
assert n['body'][2].startswith("This shows a route")
n['body'].insert(2,"A smaller 2026 experiment from the University of Würzburg tested video directly. 182 German adults watched a real clip of a US politician slurring words, presented as drunkenness at work. When the politician then claimed the clip was a deepfake, viewers rated their leadership higher than when the politician apologized, and the gap ran through viewers coming to doubt the real video. The claim did not directly lower trust in the media. The study had no silent comparison, one kind of scandal, and politicians the viewers didn't know.")
n['body'][3]="This shows a route by which fakes can matter for elections without anyone believing a fake. It doesn't show the effect in a real campaign. Whether clear footage holds up is now less certain: the large study found video mostly resisted the tactic, the small one found it didn't."
n['tk']="Denial pays against written reports, and one small study suggests it can work against video too. How much that matters in a real campaign is still untested."
n['src'].append(k); n['checked']='2026-12'
s[k]=src
print(sum(len(p.split()) for p in n['body']))
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): all fixes applied by hand afterwards (exploratory mediation, "leadership ratings" in x, tk and closing, trims to stay near 300 words).
