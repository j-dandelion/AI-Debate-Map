# harms run 2026-12-12: sources for tutor tu1a (design matters) from the PNAS 2025 Turkish trial and the 2026 NBER Khanmigo trial, both already on the map. Do not re-run after review fixes.
import json
T='data/threads/tutor.json'
raw=open(T).read(); t=json.loads(raw)
n=[n for n in t['nodes'] if n['id']=='tu1a'][0]
assert n['src']==[]
n['src']=['bastani_pnas25','nber_khanmigo26']
n['body'][1]=("The reply says design matters. A tool built to ask questions, give hints and check understanding behaves differently from a general chatbot built to answer whatever it is asked. "
 "A randomized trial with nearly 1,000 Turkish high school students, published in PNAS in 2025, tested this. On a later exam without AI, students who had practiced with a plain chatbot scored 17% below those who practiced without AI, while students given a version set up to offer hints, not answers, scored about the same as the no-AI group. "
 "Assignments matter too: when teachers set work that uses AI openly and asks students to show their reasoning, there is less reason to use it to skip the work.")
n['body'][2]=("This shows that how a tool is built can remove one harm of using AI for schoolwork. It doesn't show that better-designed tools will win or that they teach more: the hint-only group only matched students without AI, and in a two-year trial in Tennessee middle schools (a 2026 NBER working paper), Khan Academy's coaching tutor gave small gains similar to its practice without AI, and the typical student used it on only a third of practice days. Students can also still open a general chatbot instead.")
n['checked']='2026-12'
print(sum(len(p.split()) for p in n['body']))
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): fixes 1-4 applied by hand afterwards (one school, "statistically the same", assignments flagged as untested, 18 schools and coach setup, summary narrowed).
