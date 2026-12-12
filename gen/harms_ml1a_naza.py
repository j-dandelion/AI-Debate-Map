# harms run 2026-12-12 (later): update military ml1a's Gaza paragraph with the 2026 NAZA documentary, the IDF's Oct 2026 reply and a Foreign Policy column. Do not re-run after review fixes.
import json
T='data/threads/military.json'; S='data/sources.json'
t=json.load(open(T)); s=json.load(open(S))
new_src={
 'fp_naza26':{'title':'Foreign Policy (Sharon Weinberger): AI made the list, but humans still did the killing (Oct 2026; column on the NAZA documentary)','url':'https://foreignpolicy.com/2026/10/05/israel-gaza-palestine-ai-war-naza-civilians/'},
 'jweekly_idf_naza26':{'title':'J. The Jewish News of Northern California: In its first detailed response to NAZA documentary, IDF claims fundamental errors (Oct 2, 2026)','url':'https://jweekly.com/2026/10/02/in-its-first-detailed-response-to-naza-documentary-idf-claims-fundamental-errors/'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items(): assert k not in s and v['url'] not in urls, k
n=[n for n in t['nodes'] if n['id']=='ml1a'][0]
assert n['body'][3].startswith("Gaza is a reported case")
n['body'][3]=("Gaza is a reported case of AI sorting targets for human review, unlike the autonomous drones above. A 2024 RUSI commentary cites +972 Magazine's reporting that an Israeli system called Lavender had an apparent 10% misidentification rate and got only cursory human checks. In NAZA, a 2026 documentary, 24 anonymous Israeli military personnel describe targeting; one says an officer told him to trust the system. The Israel Defense Forces' 10-page reply calls Lavender a database and says people, not AI, decide what is targeted. The facts remain contested.")
assert n['body'][4].startswith("The move claims that precision")
n['body'][4]="The move claims that precision doesn't settle the moral question. It cites no comparison with human error rates; writing in Foreign Policy, Sharon Weinberger noted there is no evidence AI picks targets better, only faster. The Gaza accounts are disputed allegations."
n['src']+=list(new_src)
s.update(new_src)
w=sum(len(p.split()) for p in n['body']); print(w)
assert w<=300
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+'\n')
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
# Haiku review (approve with fixes): fixes 1, 3 and 4 applied by hand afterwards (reporting attributed, IDF's point about early stages added, closing marks the column as one writer's view). Kept '2026' for the documentary: September 2026 coverage of its Venice premiere dates it.
