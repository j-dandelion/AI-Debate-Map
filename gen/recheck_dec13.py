# Case-by-case rating and wording rechecks after v2 verdicts (owner decision, Dec 13: recheck, don't auto-drop).
import json
def load(f):
    d = json.load(open(f"data/threads/{f}.json")); return d, {n["id"]: n for n in d["nodes"]}
def save(f, d):
    json.dump(d, open(f"data/threads/{f}.json", "w"), indent=1, ensure_ascii=False); open(f"data/threads/{f}.json", "a").write("\n")
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
# surveil sv2: strong -> solid. Its key assumption (police follow rules against arresting on a match) is what
# svq2 (leans: such rules often don't hold) and its reply sv2a challenge, so it doesn't survive its best reply.
d, N = load("surveil"); n = N["sv2"]; assert n["s"] == 3; n["s"] = 2; n.pop("why", None); save("surveil", d)
# privacy p1a: strong -> solid. Its main claim (most people end up sharing) is what pq2 asks, and pq2 is unknown;
# its default evidence comes from organ donation (narrow flag). The court-order leg (pq3, settled) stays.
d, N = load("privacy"); n = N["p1a"]; assert n["s"] == 3; n["s"] = 2; n.pop("why", None)
n["x"] = rep(n["x"], "most people end up sharing", "many people likely end up sharing")
save("privacy", d)
# fakes d2a: solid -> weak. Its verdict (fq6, leans) goes against it, and its supporting line that most major
# labs block this has no source on the map (overstated flag stays). The text reports the side's argument, so it stays.
d, N = load("fakes"); n = N["d2a"]; assert n["s"] == 2; n["s"] = 1
n["x"] = rep(n["x"], "Most major labs block this.", "It adds, without a source, that most major labs block this.")
save("fakes", d)
# energy e6a: 8.6-13.1 Mt against 131,000-224,800 t is about 58x to 66x comparing like ends (38x to 100x across
# mismatched ends), so "roughly 60 times" (review: the widest span picks the extreme pairing).
# Review declined: restoring p1a's why (only strong moves need one); d2a1's rating (logic, not an unsourced fact; logged in leads).
d, N = load("energy"); n = N["e6a"]
n["body"] = [p.replace("roughly 40 to 60 times de Vries-Gao's 2026 estimate", "roughly 60 times de Vries-Gao's 2026 estimate, comparing like ends of the two ranges") for p in n["body"]]
assert any("roughly 60 times" in p for p in n["body"])
# energy e6: a per-year comparison was drafted and dropped on review: it divided a 2030 rate by a 2022 total,
# lost the no-reduction condition, and would have been applied to one side's estimate only.
save("energy", d)
print("ok")
