# Review (Dec 14, Opus reviewer; checked directly against the CSA note and PBS):
# Microsoft's report is preliminary and the defect is in a gateway-server update;
# FAA router cause (installer error vs device) undetermined; Microsoft, FAA and NSA
# investigations all open. Menlo share is enterprise API spend, not all business spend.
import json
P='data/threads/%s.json'
def load(f): return json.load(open(P%f))
def save(f,d):
    with open(P%f,'w') as fh: json.dump(d,fh,indent=1,ensure_ascii=False); fh.write('\n')
def rep(s,a,b):
    return s.replace(a,b) if a in s else s
d=load('agents')
for q in d['qs']:
    if q['id']=='agtq13':
        b=q['basis']
        b=rep(b,"Microsoft's final report traced its outage to a latent Windows defect from a change deployed in July, and the FAA's contractor blamed incompatible routers installed to replace old copper lines.",
              "Microsoft's preliminary report traced its outage to a defect in a gateway-server update from July, and officials traced the FAA's outage to a router a contractor installed while moving copper lines to fiber, without yet knowing whether the installation or the device was at fault.")
        b=rep(b,"Investigations at the FAA and NSA were still open","Investigations at Microsoft, the FAA and the NSA were still open")
        q['basis']=b
for n in d['nodes']:
    if n['id']=='aq4a1a1a':
        n['x']=rep(n['x'],'new routers at the FAA','a router replacement at the FAA')
save('agents',d)
d=load('smallbiz')
for q in d['qs']:
    if q['id']=='sbq5':
        q['basis']=rep(q['basis'],"Ramp's card and bill-pay data from US businesses","Ramp's spending data from its business customers")
for n in d['nodes']:
    if n['id']=='sb2':
        n['x']=rep(n['x'],"Two providers now take most of US businesses' spending on AI models.","Two providers now take most enterprise spending on AI model APIs, by one investor's survey.")
save('smallbiz',d)
# Idempotent.
