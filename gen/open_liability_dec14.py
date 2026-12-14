# Dec 14, 2026: who answers for harm from open-weight copies (listening lead, Dec 14).
# op1a ("Openness lets the world test and check") stops being an end point. Adds op1a1 (c), the SAFE AI
# Act discussion draft's liability title, and end point op1a1a (d), the CLAIM Act's choice to make
# substantial modifiers liable instead. New facts question opq5. Sources read Dec 14: the SAFE AI Act
# draft text (sarajacobs.house.gov PDF, Dec 2026), Rep. Beyer's release (Dec 2) and Rep. Trahan's
# CLAIM Act release (Dec 9). Commentary blogs found in search were not used.
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 6 fixes applied (tort-elements condition,
# superseding cause and joint liability, derived-model wording, opq5 conditions, recall wording, who argues).
# Optional: "Both proposals", "third party". Not added: CLAIM bill text (only the release was read).
# Idempotent.
import json
P = "data/threads/open.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "safe_ai_draft26": ("SAFE AI Act discussion draft text (Reps. Jacobs, Maloy, Beyer, Dec 2026)",
   "https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf"),
 "beyer_safe26": ("Rep. Don Beyer: Jacobs, Maloy, Beyer release SAFE AI Act discussion draft (Dec 2, 2026)",
   "https://beyer.house.gov/news/documentsingle.aspx?DocumentID=9319"),
 "trahan_claim26": ("Rep. Lori Trahan: Trahan, Balint, Blumenthal, Schiff introduce the CLAIM Act (Dec 9, 2026)",
   "https://trahan.house.gov/news/documentsingle.aspx?DocumentID=3878"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
a = N["op1a"]
if "op1a1" not in a["n"]:
    for k in ("cx", "tk", "kind", "q"): a.pop(k, None)
    a["n"].append("op1a1")
    d["nodes"].append({
     "id": "op1a1", "w": "c", "s": 2,
     "t": "Then make the lab answer for harm from its copies",
     "x": "A bipartisan House discussion draft, the SAFE AI Act, would make frontier labs liable, whatever care they took, for foreseeable harm to others when the model's conduct would be negligence, an intentional tort or a crime if the lab did it. A lab would stay liable for a copy someone else lightly fine-tuned, unless the user or that person meant the harm or their conduct breaks the chain of blame.",
     "by": "Backers of strict developer liability, as in the SAFE AI Act draft",
     "src": ["safe_ai_draft26", "beyer_safe26"],
     "n": ["op1a1a"], "checked": "2026-12",
     "body": [
      "This reply answers the case for openness. It accepts that outsiders gain from testing open models, but says that if a lab releases weights it can't take back, the lab should carry the cost when a copy causes harm.",
      "In December 2026, Representatives Sara Jacobs, Celeste Maloy and Don Beyer released a discussion draft of the SAFE AI Act. Its liability title says a frontier developer is liable, regardless of the degree of care it took, for reasonably foreseeable injuries to third parties caused by model conduct that would be negligence, an intentional tort or a crime if attributed to the developer, when neither the user nor anyone who fine-tuned or modified the model intended the conduct. Meeting the bill's safety rules would not be a defense.",
      "The draft keeps the original lab as the developer of a modified copy unless the modification used at least 30% of the computing power that makes a model count as frontier, or the modifier counts as a covered developer of the modified model under the draft's derived-model test. So a small fine-tune of released weights would leave the original lab answerable. If the modifier was negligent, the lab's share shrinks, but it stays jointly and severally liable for the full damages. It is not liable if the modifier's conduct was a superseding cause. The draft also has its safety rules address weight releases, with tests of what a model can do after safeguards are removed.",
      "This is a proposal, not law. It shows one way lawmakers would tie openness to liability. It doesn't show that such a rule would pass, or how courts would apply it."
     ],
     "an": {"v": ["accountability", "care for the vulnerable"], "vx": "Whoever releases a risk that can't be recalled should pay for its harm.",
            "a": [{"t": "A lab should answer for copies it no longer controls", "hit": "op1a1a"},
                  {"t": "Released weights can't be taken back", "shared": True}],
            "f": [{"t": "SAFE AI Act draft: liability regardless of care taken", "q": "opq5"},
                  {"t": "Modifiers below 30% of the frontier compute line don't become the developer", "q": "opq5"}],
            "ch": "A modifier-liability rule that still gets victims paid."}
    })
    d["nodes"].append({
     "id": "op1a1a", "w": "d", "s": 2,
     "t": "Blame whoever changed the model, or open releases end",
     "x": "The CLAIM Act, introduced December 9, also holds developers liable for their AI's misconduct. But it was changed from its draft so that whoever substantially changes an open-weights model's behavior, not the original developer, answers for harm from the change.",
     "by": "Sponsors of the CLAIM Act and supporters of open weights",
     "src": ["trahan_claim26", "safe_ai_draft26"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the call to hold labs liable for every copy of a released model. It says liability should follow the person who changed the model, because a lab that answers for strangers' edits can't safely release weights at all.",
      "On December 9, 2026, Representatives Lori Trahan and Becca Balint and Senators Richard Blumenthal and Adam Schiff introduced the CLAIM Act. It makes a developer liable when its AI injures a third party through conduct that would be negligence, an intentional tort or a crime if a person did it. Liability doesn't apply where the user, or a company that modified the system, intended the conduct or was negligent.",
      "Among the changes from its October draft, the sponsors list one they say preserves innovation in open weights: when someone modifies an open-weights model in a way that substantially changes its behavior, that modifier, not the original developer, is liable for harms from the change. The SAFE AI Act draft itself does not require a lab to recall weights from people outside its control when it cannot reasonably do so.",
      "This shows that lawmakers disagree on where liability for modified copies should fall. It doesn't settle which rule better protects people harmed, since a modifier may be hard to find or unable to pay."
     ],
     "cx": "Whether liability for harm from a released model should stay with the lab that trained it or move to whoever changed it.",
     "tk": "Both proposals hold developers liable for their models; they split on modified copies. Keeping labs liable gives victims someone who can pay but may end open releases. Moving liability to modifiers protects openness but may leave victims chasing people they can't find.",
     "kind": "values",
     "an": {"v": ["progress", "access", "fairness"], "vx": "No one should answer for changes they didn't make.",
            "a": [{"t": "Holding labs liable for others' edits would stop open releases"}],
            "f": [{"t": "CLAIM Act: substantial modifiers, not the original developer, are liable"},
                  {"t": "SAFE AI Act draft: no duty to recall weights beyond reasonable control"}],
            "ch": "Labs still releasing open weights under lab-wide liability."}
    })
Q = {q["id"]: q for q in d["qs"]}
if "opq5" not in Q:
    d["qs"].append(
     {"checked": "2026-12", "id": "opq5", "kind": "facts",
      "q": "Would the SAFE AI Act draft keep a lab liable for harm from others' light fine-tunes?",
      "level": "settled", "says": "Settled yes by the draft's text, when the conduct meets tort or crime elements, no user or modifier intended it, and no superseding cause applies",
      "basis": "The draft makes a frontier developer liable regardless of care for foreseeable third-party injuries from model conduct that would be negligence, an intentional tort or a crime, not intended by the user or a modifier, unless their conduct was a superseding cause. The original lab stays the developer unless the modification used at least 30% of the frontier compute threshold or the modifier counts as a covered developer of the modified model.",
      "quality": "the bill's own text; a discussion draft, not law",
      "change": "A revised draft that moves liability to modifiers.",
      "src": ["safe_ai_draft26", "beyer_safe26"],
      "indep": ["safe_ai_draft26"],
      "moves": {"op1a1": "fits", "op1a1a": "fits"}})
    for q in d["qs"]:
        if q["id"] == "opq4": q["moves"].setdefault("op1a1a", "fits")
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
