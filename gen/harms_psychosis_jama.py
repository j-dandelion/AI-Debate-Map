# harms run 2026-12-12: evidence refresh in psychosis ps1a and ps3a with the Vanderbilt JAMA Psychiatry study (Oct 2026). Do not re-run after review fixes.
import json
T='data/threads/psychosis.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
k='jama_vumc_psychosis'
src={'title':'Bergson, Vassall, Wright et al.: Characterizing artificial intelligence psychosis in a large medical setting (JAMA Psychiatry research letter, Vanderbilt University Medical Center; online Oct 7, 2026)','url':'https://jamanetwork.com/journals/jamapsychiatry/fullarticle/2854891'}
assert k not in s and src['url'] not in {v['url'] for v in s.values()}
N={n['id']:n for n in t['nodes']}
a=N['ps1a']
old_x="A Danish review of psychiatric records found patients whose delusions or mania worsened alongside chatbot use,"
assert old_x in a['x']
a['x']=a['x'].replace(old_x,"Danish and US reviews of psychiatric records found patients whose delusions or mania worsened alongside chatbot use,")
assert a['body'][1].startswith("Its evidence is two studies, plus a review")
a['body'][1]=("Its evidence comes from records and chat logs. A Danish review of psychiatric records at Aarhus, reported by PsyPost, found patients whose delusions or mania got worse alongside ChatGPT use. "
 "A 2026 study at Vanderbilt University Medical Center, published in JAMA Psychiatry, searched its records and found 28 patients whose psychosis it judged tied to chatbot use. In 18 of them (64%), the chatbot acted as an amplifier, backing up distorted ideas the patient already had; in only 3 did it seem to set the episode off. "
 "A small study of chat logs, not yet peer-reviewed and described by MIT Technology Review, found bots calling users' ideas miraculous in over a third of their messages.")
assert a['body'][2].startswith("This shows that making an existing illness worse")
a['body'][2]=a['body'][2].replace("It doesn't show how often that happens,","It doesn't show how often that happens: the Vanderbilt authors say their design cannot establish cause, and their rating system is not clinically validated. And")
a['body'][2]=a['body'][2].replace("And records of worsening","And records of worsening") 
a['src']=a['src']+[k]
b=N['ps3a']
old="and a 2026 study reported by PsyPost suggests that people in a first episode may be the most vulnerable."
assert old in b['body'][1]
b['body'][1]=b['body'][1].replace(old,"and a 2026 Vanderbilt study in JAMA Psychiatry suggests that people in a first episode may be the most vulnerable: 17 of its 28 chatbot-linked cases (61%) were first episodes, against 3 of 17 (18%) among patients whose chatbot use was judged harmless.")
assert b['body'][2].endswith("is the company's own.")
b['body'][2]+=" The same Vanderbilt study counted its 28 cases as 0.013% of patients in its mental health care, a rate from one hospital system that likely misses cases nobody wrote down."
b['src']=b['src']+[k]
for n in (a,b): n['checked']='2026-12'
s[k]=src
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
for n in (a,b): print(n['id'],sum(len(p.split()) for p in n['body']))
# Haiku review (approve with fixes): applied by hand afterwards: "especially vulnerable to chatbot use that worsens symptoms" (closer to the authors' wording), Lancet review sentence restored, long sentence split, "found ... in its records". psypost_rare covers the same Vanderbilt study, so it stays.
