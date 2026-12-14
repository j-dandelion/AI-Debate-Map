# Ran once on Dec 14, 2026 (the never section was finished separately after an over-strict count check); do not re-run.
# Review fixes (Dec 14, 2026) to gen/fix_bodies_dec14a.py and gen/fix_bodies_dec14b.py, from two reviewer passes (Opus).
# Safe to re-run only once; asserts stop it if the old text is gone.
import json
def load(f): return json.load(open(f"data/threads/{f}.json"))
def save(f, d): json.dump(d, open(f"data/threads/{f}.json", "w"), indent=1, ensure_ascii=False); open(f"data/threads/{f}.json", "a").write("\n")
def node(d, i): return next(n for n in d["nodes"] if n["id"] == i)
def rep(n, old, new):
    hits = [k for k in ("t", "x", "tk", "why", "cx") if old in n.get(k, "")] + [i for i, p in enumerate(n.get("body", [])) if old in p]
    assert len(hits) == 1, (n["id"], old, hits)
    k = hits[0]
    if isinstance(k, int): n["body"][k] = n["body"][k].replace(old, new)
    else: n[k] = n[k].replace(old, new)

d = load("training"); n = node(d, "tn1a1")
n["t"] = "One court drew the line at pirated copies"
rep(n, "A settlement sets no precedent, and other courts can rule differently.", "In the Meta case, another judge judged pirated downloads by their training purpose instead, and a settlement sets no precedent.")
rep(n, "courts generally will judge how copies were obtained apart from training", "courts in general will judge how copies were obtained separately from training")
for a in n["an"]["a"]:
    if a["t"].startswith("Other courts will judge how copies were obtained"): a["t"] = "Other courts will treat pirated downloads as a separate wrong"
save("training", d)

d = load("sameness"); n = node(d, "sm3a")
n["t"] = "On Deezer, AI tracks draw few real plays"
n["tk"] = "AI tracks draw few real plays on Deezer, partly because Deezer filters them out, and the flood still costs platforms, artists who share the royalty pool, and anyone searching for music."
rep(n, "up to 85% of their plays were found to be fake", "up to 85% of their plays in 2025 were found to be fake")
m = node(d, "sm3"); rep(m, "up to 85% of their plays were found to be fake", "up to 85% of their plays in 2025 were found to be fake")
rep(m, "on Deezer, listeners mostly ignore it", "on Deezer, AI tracks draw few real plays")
m["s"] = 2
for i in ("sm0", "sm1", "sm1a", "sm2", "sm3", "sm3a"): node(d, i)["checked"] = "2026-12"
save("sameness", d)

d = load("noethics"); n = node(d, "ne1")
rep(n, "Stanford's Digital Economy Lab finds employment for 22- to 25-year-olds in the jobs most exposed to AI about 19% below where it would be had it kept pace with peers in less exposed jobs, mostly through less hiring, though it sees no economy-wide displacement; the Budget Lab at Yale finds no clear AI-linked shift in the US job mix so far.",
    "Stanford's Digital Economy Lab finds that employment for 22- to 25-year-olds in the jobs most exposed to AI is about 19% below where it would be had it kept pace with peers in less exposed jobs, mostly through less hiring. It calls that pattern descriptive, not proof that AI caused it, and sees no economy-wide displacement; the Budget Lab at Yale finds no clear AI-linked shift in the US job mix so far.")
n["why"] = "The opening claims there are no real concerns at all, so one clear counterexample is enough; the deepfake and piracy harms are independently documented, and the jobs evidence is less certain."
n["checked"] = "2026-12"
save("noethics", d)

d = load("never")
for i in ("n6", "n6a", "n6a1"): node(d, i)["checked"] = "2026-12"
s = json.dumps(d, ensure_ascii=False); assert s.count("living standards rose for nearly everyone") >= 3
d = json.loads(s.replace("living standards rose for nearly everyone", "the country grew far richer"))
save("never", d)

d = load("okay"); n = node(d, "ok1a")
rep(n, "They showed much stronger brain connectivity", "They showed stronger brain connectivity")
rep(n, "and only 18 people took part in that session.", "and only 9 people were in that group, out of 18 in the session.")
rep(node(d, "ok0"), "and the reply says the order matters: write without AI first, then bring it in.", "and the reply says the order matters, with writing done without AI first and AI brought in afterwards.")
save("okay", d)

d = load("meta"); n = node(d, "m2a1")
rep(n, "Neither asked worried people to choose between rules and a ban.", "Quinnipiac's 'stop' option is a pause until safety can be evaluated, not a permanent ban, and neither poll reports worried people separately.")
rep(n, "Polls of all adults lean toward rules and a slower pace, but none has asked worried people to choose between rules and a ban, so how typical the hard line is remains unmeasured.",
    "Polls of all adults lean toward rules and a slower pace, though 30% in one poll want powerful AI stopped until its safety can be evaluated; none has asked worried people to choose between rules and a ban, so how typical the hard line is remains unmeasured.")
save("meta", d)

d = load("successor"); rep(node(d, "su3a"), "A judgement beyond", "A judgment beyond"); save("successor", d)

d = load("privilege"); n = node(d, "pv2")
n["body"][2] = "The claim is that AI shouldn't become the excuse for not funding human help, especially for problems where a wrong answer can cost someone their home or custody of their children. In February 2026 the new mayor's administration took MyCity down, after the mayor called it 'functionally unusable' and named it among ways to save money. The case shows a city keeping a faulty bot running for nearly two years, not a bot replacing human help."
save("privilege", d)
print("ok")
# Also replaced "living standards still rose for nearly everyone" with "the country still grew far richer" in one more never body by hand (same unsourced claim).
