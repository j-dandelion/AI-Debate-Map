# Review fixes for copy v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1-11, 13-15, 17. cyq3 to unknown (review and blind verdict agreed). Declined: 12 (c2a1 states the side's
# reading of current law; its body says what it doesn't show), 16 (left for a source re-read), 18 (all keys exist
# in data/sources.json). Blind verdict called cyq4 leans no; kept unknown: it is a prediction resting on undecided
# cases and possible group licensing.
import json
P = "data/threads/copy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["cyq3"]; q.update({"level": "unknown", "says": "Not yet shown either way"}); q.pop("indep"); q.pop("quality")
q["basis"] = rep(q["basis"], "matched budget-matched models", "were, by their authors' account, competitive with budget-matched models")
q["basis"] = rep(q["basis"], "but their builders say recent models", "but the authors say recent models")
q = Q["cyq2"]; q["basis"] = rep(q["basis"], "Judge Alsup didn't find the downloading of millions of books from pirate sites to be fair use.", "Judge Alsup found that downloading millions of books from pirate sites was not fair use.")
q["moves"]["c4b"] = "partly"
q = Q["cyq4"]; q["basis"] = rep(q["basis"], "Licensing deals so far go mainly to large rights-holders such as labels, stock agencies and publishers.",
  "Licensing deals so far are with publishers, record labels and stock-image sites; critics say they reach large rights-holders, not individuals.")
A = lambda k: N[k]["an"]
A("c0")["f"][0]["t"] = "Over 70 copyright suits against AI companies by end of 2025 (Copyright Alliance count)"
A("c0")["a"][0]["hit"] = "c1b1"
A("c4")["f"][0]["t"] = "Openly licensed 7B models were, per their authors, competitive with older ones"
A("c4a")["a"][0]["t"] = "Today's best models were trained on far more data than open text offers"
A("c4a")["f"][0]["t"] = "The authors say Qwen3 trained on 18 to 36 times more data"
A("c1a")["a"][0] = {"t": "The law can't fully catch and price this kind of wrong", "hit": "c1a1"}
A("c3")["a"][0]["t"] = "Deals show terms both sides accept as fair"
A("c3a")["f"][0]["t"] = "Deals named are with labels, publishers and stock-image sites"
A("c1a1")["f"][0].pop("q")
A("c4b")["f"][0].pop("q")
A("c2")["ch"] = "Evidence that models memorize and reproduce specific works."
A("c1a1")["ch"] = "Evidence the law can't price this kind of copying."
A("c1b")["f"][1]["t"] = "Outside the US, a Munich court found ChatGPT's memorized lyrics infringed"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
