# Approach v2: verdicts and anatomies for okay. Figures from the existing reviewed bodies.
# Blind pass: okq4 raised to settled (a 25,000-signature petition shows 'many'). Kept against: okq1 stays unknown (blind: leans yes; one small unreviewed preprint).
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 3 content fixes: okq6 basis: ok2a says substituting AI's judgment 'can mislead'; the basis said such people 'are misled', which overstates the move.; ok3 assumption: ok3 says handing the making to AI 'may' take away your expression; the assumption stated it as certain.; ok3a fact: 'substantially human AI-assisted works' garbled the condition; now says works with substantial human input, as in the body.
# Declined: okq3 'leans' rests on a law firm's summary of the government's account of Copyright Office practice; the Copyright Office is the decision-maker, so its own practice is authoritative here and Reed Smith is independent. Kept.; okq4 'leans yes': a 25,000-signature petition directly shows many artists object; 'how many is unclear' already covers the missing survey. Kept.; Note for later: the MIT 'Your Brain on ChatGPT' session-4 group used ChatGPT to write a new essay on a topic they had written abo
import json
P = "data/threads/okay.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="okq1", kind="facts", q="Does writing with AI from the start weaken engagement and memory of the work?", level="unknown", says="Unknown; one small study points to yes",
   basis="In an MIT Media Lab study released as a preprint in June 2025, before peer review, participants who wrote essays with ChatGPT showed the weakest engagement and the worst recall of what they had written. The study was small and involved adults writing essays.",
   quality="one small preprint, not yet peer reviewed",
   change="Larger, peer-reviewed studies, including of students, that find the same effect or none.",
   src=["mit_brain"], moves={"ok1": "fits", "ok1a": "partly"}),
 Q(id="okq2", kind="facts", q="Does writing first and revising with AI afterwards keep people engaged?", level="unknown", says="Unknown; one small study points to yes",
   basis="In the same MIT Media Lab preprint, participants who wrote on their own first and then used AI to revise showed strong engagement. The study doesn't show the effect holds outside a small group of adults writing essays, or that students given the choice will write first.",
   quality="one small preprint, not yet peer reviewed",
   change="Larger studies comparing the order of AI use in real classes.",
   src=["mit_brain"], moves={"ok1a": "fits"}),
 Q(id="okq3", kind="facts", q="Can work made with AI help get US copyright?", level="leans", says="Leans yes, when the human contribution is substantial",
   basis="According to a Reed Smith summary of a Justice Department brief in the Thaler case, the US Copyright Office registers AI-assisted works when the human contribution is substantial. The Thaler case itself concerned an image an AI system made on its own.",
   quality="a law firm's summary of the government's own account of its practice",
   change="Copyright Office decisions or court rulings refusing AI-assisted works with substantial human input.",
   src=["thaler_reed"], indep=["thaler_reed"], moves={"ok3a": "fits"}),
 Q(id="okq4", kind="facts", q="Do many artists object to how AI models were trained?", level="settled", says="Strong consensus: yes; how many is unclear",
   basis="By October 2024 at least 25,000 artists, painters and photographers among them, had signed a petition against the unlicensed use of creative works to train AI, Hyperallergic reported. No survey of artists' views is cited here.",
   quality="a petition count reported by an arts outlet; no survey",
   change="A broad survey of artists' views on how AI models are trained.",
   src=["ai_statement_hyp"], indep=["ai_statement_hyp"], moves={"ok3": "fits", "ok3a": "partly"}),
 Q(id="okq5", kind="values", q="Is it okay to let AI do work that is meant to build your skills?", level="values", says="A values question",
   basis="One side holds that work meant to build a skill loses its point when AI does it; the other that AI can help learning if a person does the work first.",
   moves={"ok1": "fits", "ok1a": "fits"}),
 Q(id="okq6", kind="values", q="When does using AI at work become misrepresenting your work?", level="values", says="A values question",
   basis="One side treats AI as a tool like spellcheck, fine if a person owns the result and follows the rules; the other holds that people paying for someone's expertise can be misled if AI's judgment quietly replaces it.",
   moves={"ok2": "fits", "ok2a": "fits"}),
 Q(id="okq7", kind="values", q="Does handing part of the making to AI take away what matters in art?", level="values", says="A values question",
   basis="One side holds that art's worth can lie in making it oneself, and some object to how the models were trained; the other that AI can be one tool among many while the artist does the final work.",
   moves={"ok3": "fits", "ok3a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ok1", ["autonomy"], "Schoolwork exists to build a student's own ability.",
   [{"t": "Using AI on an assignment means skipping the learning", "hit": "ok1a"}],
   [{"t": "Students who wrote with ChatGPT remembered less of their essays", "q": "okq1"}],
   "Evidence that students who use AI from the start learn as much.")
an("ok1a", ["autonomy", "access"], "A tool can support learning when used in the right order.",
   [{"t": "Results from a small adult study carry over to students"},
    {"t": "Students given the choice will write first"}],
   [{"t": "Writing first, then revising with AI, kept engagement strong", "q": "okq2"}],
   "Studies finding that revising with AI also weakens learning.")
an("ok2", ["accountability", "progress"], "Own the result, whatever tools helped make it.",
   [{"t": "AI drafting is like using spellcheck or a calculator", "hit": "ok2a"},
    {"t": "Taking responsibility for the result makes the use fair", "hit": "ok2a"}],
   [], "Cases where responsible, rule-following AI use still misled the people relying on it.")
an("ok2a", ["truth", "accountability"], "People paying for expertise should get the judgment they think they're getting.",
   [{"t": "Clients expect a person's own judgment, not a tool's"}],
   [], "Evidence that clients don't mind whose judgment produced the work.")
an("ok3", ["creativity", "fairness"], "Art's worth can lie in making it yourself.",
   [{"t": "Handing the making to AI can take away your own expression", "hit": "ok3a"}],
   [{"t": "At least 25,000 artists signed a petition against unlicensed AI training", "q": "okq4"}],
   "Artists finding that AI help leaves their own expression intact.")
an("ok3a", ["creativity", "access"], "AI can be one tool among many for an artist.",
   [{"t": "Light use of AI keeps the work the artist's own"}],
   [{"t": "Per Reed Smith, the Copyright Office registers AI-assisted works with substantial human input", "q": "okq3"}],
   "Evidence that even light AI use erodes artists' own skill or voice.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
