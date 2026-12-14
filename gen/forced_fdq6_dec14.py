"""Dec 14, 2026: forced fdq6 (can users banned by automated systems get a person to review their appeal?)
Stays unknown; adds the EU out-of-court appeals body's account-suspension figures for Oct 2025 to Sep 2026."""
# Checked directly against the Appeals Centre Europe report (Nov 2026); no separate reviewer pass for this addition.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "ace_transp_nov26": {"title": "Appeals Centre Europe: Transparency Report, October 2025 to September 2026 (Nov 2026)",
   "url": "https://www.appealscentre.eu/wp-content/uploads/2026/11/11.2026-Transparency-Report-ENG.pdf"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "forced.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "fdq6":
        q.update({
         "says": "Required in the EU, where outside review often gets stuck; unclear elsewhere",
         "basis": "The EU's Digital Services Act requires platforms to decide appeals of bans under the supervision of qualified staff, not by automated means alone. The New York Times reported a banned business owner's appeal that came back with a notice that no further review was possible, and users described how hard it was to reach anyone at Meta; more than 60,000 people signed a petition. Meta says users can appeal. EU users can also take a ban to a certified outside body. Appeals Centre Europe, which covers Facebook, Instagram, TikTok, YouTube and others, decided 8,545 account-suspension disputes from October 2025 to September 2026, but in 6,442 the platform never sent the content, so it ruled for the user without a review. In the roughly 250 cases where it saw the content, it overturned the ban about a quarter of the time. Platforms do not publish how many of their own internal appeals a person reviews.",
         "quality": "EU law, one outside appeals body's figures, and press reports of individual cases; no platform data on how often internal appeals reach a person",
         "src": ["dsa_art20", "nyt_meta_bans", "tnw_meta_bans", "ace_transp_nov26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
