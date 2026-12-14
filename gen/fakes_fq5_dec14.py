"""Dec 14, 2026: fakes fq5 (how much of today's fraud involves AI?)
Stays unknown; adds the Gallup and Stop Scams Alliance survey as a second measure, independent of the FBI's complaint data."""
# Checked directly against the Gallup report and Gallup's methods note (Dec 14, 2026); no separate reviewer pass for this two-sentence addition.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "gallup_scams26": {"title": "Stop Scams Alliance and Gallup: United States of Scams, The Financial and Emotional Fallout (June 2026)",
   "url": "https://www.gallup.com/analytics/711827/scams-in-america.aspx"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "fakes.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "fq5":
        q.update({
         "says": "Unknown; victims see AI in 4% of reported US losses and 12% of scams in one survey",
         "basis": "In the FBI's 2025 report, complaints that mentioned AI made up $893 million of $20.9 billion in reported losses, about 4%. The FBI counts only cases where victims noticed and reported an AI role, so coverage calls it a minimum. A Gallup survey of 5,173 US adults for the Stop Scams Alliance, a coalition funded by banks and tech firms, found that 12% of scams people said cost them money in 2025 included AI or a deepfake, and that only 13% of victims reported to the FTC or federal law enforcement. Gallup notes that victims judged the AI role themselves and may miss it. Both figures still rest on victims noticing.",
         "quality": "an official complaint count and one national survey, both relying on victims to notice AI",
         "src": ["pymnts_ic3_2025", "secureworld_ic3_ai", "gallup_scams26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
