# harms run 2026-12-12: source and body for skills s2 (students using AI as a substitute) from Pew's teen survey (Sept-Oct 2025, published Feb 2026). Do not re-run after review fixes.
import json
T='data/threads/skills.json'
raw=open(T).read(); t=json.loads(raw)
n=[n for n in t['nodes'] if n['id']=='s2'][0]
assert n['src']==[]
n['src']=['pew_teens','detectors']
n['x']="In practice, many students use AI as a substitute, not as support. In a Pew survey, one in ten US teens said they do all or most of their schoolwork with chatbots' help, and 59% said using AI to cheat is a regular occurrence at their school."
n['body'][1]=("The reply says that in practice many students use it as a substitute. In Pew Research Center's survey of 1,458 US teens, fielded in late 2025 and published in February 2026, 54% said they had used chatbots to get help with schoolwork, and one in ten said they do all or most of their schoolwork with chatbots' help. "
 "Most teens also see cheating around them: 59% said using AI to cheat is a regular occurrence at their school, about a third said it happens extremely or very often, and 14% said it rarely or never happens. "
 "Teachers can't reliably tell. A Stanford study found AI detectors flagged most essays by non-native English speakers as AI-written while judging essays by US eighth-graders almost perfectly, so a detector's score is weak grounds for a judgment. On this view, grades become a weaker signal of what students know.")
n['body'][2]=("This shows that substitution is common enough that teenagers themselves notice it. It doesn't show how much learning is lost: the survey asks what teens perceive, and \"help\" with schoolwork covers everything from checking an answer to writing the whole essay. "+n['body'][2])
n['checked']='2026-12'
print(sum(len(p.split()) for p in n['body']))
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): all 5 fixes applied by hand afterwards ('some' not 'many', unsourced 'teachers can't tell' dropped, detector scope kept, 14%/15% read correctly, closing softened); title and s2a opening matched.
