# Dec 14, 2026: agents said the EU Product Liability Directive covers products placed on the
# market "after December 9, 2026". A corrigendum of 7 May 2026 changed Article 2(1) to
# "after 8 December 2026", so the rules cover products placed from December 9. Also notes that
# the transposition deadline has passed and not every member state had its law ready.
# Idempotent.
import json
P = "data/threads/agents.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
s.setdefault("eu_pld_corr26", {"title": "EUR-Lex: Corrigendum to Directive (EU) 2024/2853, Article 2(1) (May 2026)",
    "url": "https://eur-lex.europa.eu/eli/dir/2024/2853/corrigendum/2026-05-07/oj/eng"})
s.setdefault("gawel_pld26", {"title": "Gawel Legal: EU product liability from 9 December 2026, split map (Dec 2026)",
    "url": "https://gawel.ch/insights/109-eu-product-liability-december-2026-split-map/"})
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                v = v.replace("placed on the EU market after December 9, 2026", "placed on the EU market from December 9, 2026")
                v = v.replace("placed on the market after December 9, 2026", "placed on the market from December 9, 2026")
                v = v.replace("has to be in member states' law by December 9, 2026, and covers products placed on the EU market after that date",
                              "had to be in member states' law by December 9, 2026, and covers products placed on the EU market from that day")
                v = v.replace("EU rules cover software placed on the market after December 9, 2026",
                              "EU rules cover software placed on the market from December 9, 2026")
                o[k] = v
            else:
                walk(v)
    elif isinstance(o, list):
        for i, x in enumerate(o):
            if isinstance(x, str):
                w = {"k": x}; walk(w); o[i] = w["k"]
            else:
                walk(x)
walk(d)
for q in d["qs"]:
    if q["id"] == "agtq7":
        if "eu_pld_corr26" not in q["src"]:
            q["src"] += ["eu_pld_corr26", "gawel_pld26"]
            q["indep"] += ["eu_pld_corr26"]
        q["says"] = "Leans yes, for products placed on the market from December 9, 2026"
        if "had not finished" not in q["basis"]:
            q["basis"] += " The deadline for member states' own laws was December 9, and several, including Belgium, had not finished by then."
        q["quality"] = "the directive's corrected text and lawyers' readings"
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
