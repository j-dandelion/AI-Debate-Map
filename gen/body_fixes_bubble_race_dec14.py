# Body fixes flagged by Dec 13 reviewers (leads, fourth v2 run): bubble bb3b1a's title went
# past its own evidence ("mostly A to AA", bonds only); race rc1/rc1a stated as fact that chip
# limits slowed China, while rcq3 (the evidence question on that) is unknown.
# Checked directly against the node text and rcq3 in data/threads.
import json,glob
REPL=[
 ("The reply below says these are some of the safest borrowers there are","The reply below says most of this borrowing is rated investment-grade"),
 ("These are some of the safest borrowers there are","Most of this borrowing is investment-grade"),
 ("It says the borrowers are among the safest there are.","It says most of the bond borrowing is rated investment-grade."),
 ("slowed China's ability to scale","may have slowed China's ability to scale"),
]
for f in ['data/threads/bubble.json','data/threads/race.json']:
    s=open(f).read(); o=s
    for a,b in REPL:
        if b in s and a!=b and a in b: continue  # already applied (idempotent for the "may have" edit)
        s=s.replace(a,b)
    if s!=o:
        json.loads(s); open(f,'w').write(s)
# Idempotent.
