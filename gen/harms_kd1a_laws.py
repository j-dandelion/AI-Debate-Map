# Done: harms run 2026-12-12. Do not re-run.
import json
T='data/threads/kids.json'
raw=open(T).read(); d=json.loads(raw)
s=json.load(open('data/sources.json')); assert 'sb243_mofo' in s
n=[x for x in d['nodes'] if x['id']=='kd1a'][0]
assert n['src']==[] and len(n['body'])==3
old="On this view, children will need to learn to use AI well, and that is better done with guidance from parents and schools than in secret."
assert old in n['body'][1]
n['body'][1]=n['body'][1].replace(' '+old,'')
n['src']=['sb243_mofo']
n['checked']='2026-12'
n['body'].insert(2,"Two states already write rules this way. New York's AI companion law, in effect since November 2025, covers systems that simulate a sustained human-like relationship, for example by remembering past chats and asking unprompted emotional questions. California's SB 243, in effect since January 2026, covers chatbots that give human-like responses and can meet a user's social needs. When an operator knows the user is a minor, it must remind them at least every three hours to take a break and that the chatbot is artificial, and must try to stop it producing sexually explicit images.")
open(T,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
print(sum(len(p.split()) for p in n['body']))
# Review (Haiku, 2026-12-12): approve with fixes, 1 applied (minor-only scope kept to the break
# reminders, "institute measures to prevent" wording, "operator" explained, sentence split). The
# deleted "kids need to learn AI" sentence was trimmed for length; that case is made in kd2.
