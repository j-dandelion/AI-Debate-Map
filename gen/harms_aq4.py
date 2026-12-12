# gtig_may26 and gtig_nov26 already existed in sources.json and are reused.
# harms run 2026-12-12: new branch in agents: aq4 (critic, attackers run agents) and aq4a (defender, AI-found bugs not exploited more). Do not re-run after review fixes.
import json
T='data/threads/agents.json'; S='data/sources.json'
raw=open(T).read(); t=json.loads(raw); s=json.load(open(S))
new_src={
 'helpnet_gtig_nov26':{'title':'Help Net Security: Google finds AI agent writing and launching exploits with no human in the loop (Nov 17, 2026; on a Google Threat Intelligence Group and Mandiant report)','url':'https://www.helpnetsecurity.com/2026/11/17/ai-powered-cyberattacks-gtig-report/'},
 'tnw_vulncheck26':{'title':'The Next Web: VulnCheck finds AI-discovered vulnerabilities exploited at about the usual rate (Jul 28, 2026)','url':'https://thenextweb.com/news/ai-discovered-vulnerabilities-exploitation-vulncheck-anthropic-ledger?type=Security'},
 'schneier_openssl26':{'title':'Schneier on Security: AI found twelve new vulnerabilities in OpenSSL (Feb 18, 2026)','url':'https://www.schneier.com/?p=71630'},
}
urls={v['url'] for v in s.values()}
for k,v in new_src.items(): assert k not in s and v['url'] not in urls, k
aq4={'id':'aq4','w':'c','s':2,
 't':'Attackers are already letting agents loose',
 'x':"In 2026 Google's threat researchers reported criminals and state-linked groups using AI agent frameworks to find and exploit software flaws, in one case with no human in the loop. Whatever rules apply to legitimate users, attackers will set agents free.",
 'by':'Security researchers and AI critics',
 'src':['gtig_may26','gtig_nov26','helpnet_gtig_nov26'],
 'n':['aq4a'],'checked':'2026-12',
 'body':[
  "This move answers the question of how much freedom to give AI agents by pointing to people who don't ask: attackers. It says the autonomy debated for office tools is already in use for break-ins.",
  "In May 2026, Google's Threat Intelligence Group said that for the first time it had found a criminal group using a zero-day exploit (an attack on a flaw nobody had yet fixed) that it believed was built with AI. In November 2026, coverage of a later report by the same group and Mandiant, Google's incident-response arm, described an exposed server running a multi-agent framework that found and exploited flaws without a human in the loop. Financially motivated groups and suspected China-linked spies were among the users of such tools. The FBI issued an alert about one framework, ARTEX, which it said had been in use since at least August 2026.",
  "Google is a party here: it sells security services and its own AI models, and these are its own findings. The reports themselves add caveats. The May report says attackers had not achieved breakthrough abilities, and the November coverage says many AI-written exploits are claimed to work but don't.",
  "This shows that autonomous attack tools are in real use. It doesn't show how much damage they have done, or that they beat what skilled human attackers already do."]}
aq4a={'id':'aq4a','w':'d','s':2,
 't':"So far, AI-found flaws aren't exploited more than others",
 'x':"A 2026 count by the security firm VulnCheck found about 1.3% of flaws credited to AI-assisted discovery had been exploited, roughly the rate for all flaws. Defenders use the same tools: an AI system found twelve OpenSSL flaws that were fixed before attackers used them.",
 'by':'Security researchers and AI defenders',
 'src':['tnw_vulncheck26','schneier_openssl26','gtig_may26'],
 'n':[],
 'cx':'Whether AI tools help those who fix software faster than those who break into it, and whether early counts will hold as the tools improve.',
 'tk':'The early numbers favor defenders, but they cover months, not years, and attack tools are improving fast.',
 'kind':'facts','checked':'2026-12',
 'body':[
  "This reply answers the claim that attackers are already letting AI agents loose. It doesn't deny it. It says the measured effect so far is smaller than the alarm, and that defenders hold the same tools.",
  "VulnCheck, a firm that tracks which software flaws get exploited, looked at the first half of 2026. Of 1,061 flaws credited to AI-assisted discovery, 14, or 1.3%, were confirmed exploited, about the rate for flaws in general. Its analyst called AI-assisted discovery overhyped relative to the evidence. The same review faulted the hype on the defensive side too: Anthropic had claimed 23,019 findings in a public ledger, but VulnCheck counted only 1,611 entries, 126 of which became formal flaw reports.",
  "On defense, an AI system from the startup AISLE found all twelve flaws announced in OpenSSL, widely used encryption software, in January 2026, and five of its proposed fixes were accepted. Google says its Big Sleep agent found a flaw that attackers were about to use, a company claim about its own tool.",
  "This shows that, as of mid-2026, AI-found flaws were not being turned into attacks at a higher rate, and that defenders are getting real use from the tools. It doesn't show the balance will hold: the data covers months, and VulnCheck found the median time from disclosure to exploitation fell from 120 days in 2025 to 80 in early 2026, without tying that to AI."]}
q=[n for n in t['nodes'] if n['id']=='aq0'][0]
q['n'].append('aq4')
t['nodes']+= [aq4,aq4a]
for n in (aq4,aq4a): print(n['id'],sum(len(p.split()) for p in n['body']))
s.update(new_src)
open(S,'w').write(json.dumps(s,indent=1,ensure_ascii=False)+'\n')
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Haiku review (approve with fixes): 8 fixes applied by hand afterwards, plus its notes on glossing the agent framework, a crux about measurable harm, and labelling AISLE's claim as its own. Kept "Google says" on Big Sleep; Google's "first time" claim is already marked as its own findings in aq4.
