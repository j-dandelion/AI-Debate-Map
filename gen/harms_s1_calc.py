# Done: harms run 2026-12-12. Do not re-run.
import json
SRC='data/sources.json'; T='data/threads/skills.json'
s=json.load(open(SRC))
url='https://trace.tennessee.edu/utk_graddiss/8272'
assert not any(v.get('url')==url for v in s.values())
assert 'ellington_calc00' not in s
d=json.load(open(T))
n=[x for x in d['nodes'] if x['id']=='s1'][0]
assert n['src']==[] and len(n['body'])==3
s['ellington_calc00']={'title':'Ellington, Effects of hand-held calculators on precollege students in mathematics classes: a meta-analysis (University of Tennessee dissertation, 2000)','url':url}
n['src']=['ellington_calc00']
n['checked']='2026-12'
n['body'].insert(2,"For calculators, there is research behind the claim. A 2000 University of Tennessee doctoral meta-analysis by Aimee Ellington combined 53 studies of calculators in precollege math classes. When students could use calculators on tests, their operational and problem-solving skills improved at all grades and ability levels. When tested without calculators, their problem solving still improved; paper-and-pencil skills improved for low-ability students and average high school students, and operational skills of average students in grades K-8 and high-ability students were neither helped nor hindered. Calculator users also had better attitudes toward mathematics. The studies cover school arithmetic, not writing or reasoning, and predate generative AI.")
for f,o in ((SRC,s),(T,d)):
    raw=open(f).read()
    open(f,'w').write(json.dumps(o,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Review (Haiku, 2026-12-12): approve with fixes. Applied: problem-solving gain stated as a separate
# finding (not tied to no-calculator tests), "significantly" added, "operational" explained, scope
# changed to "school mathematics, including problem solving, not writing". Not applied: change to the
# closing paragraph that names the replies (house convention).
