"""Fix move text flagged by reviewers of the Dec 14 evidence verdicts.

never: farm-employment share (USDA ERS EIB-3: 41% in 1900, 1.9% in 2000) and what the USDA source shows.
sameness: Doshi & Hauser gains were largest for less *creative* writers (DAT score), not less experienced;
          sm3a downgraded to 2 (Deezer's own figures, low plays partly due to its own filtering).
noethics: ne1 summary matched to the jobs evidence (Stanford relative fall; Yale no clear economy-wide shift).
training: tn1a1 adds Kadrey v. Meta's opposite approach to shadow-library downloads; downgraded to 2.
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "threads")


def load(name):
    with open(os.path.join(ROOT, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def save(name, d):
    with open(os.path.join(ROOT, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
        f.write("\n")


def node(d, i):
    for n in d["nodes"]:
        if n["id"] == i:
            return n
    raise KeyError(i)


def rep(s, old, new):
    assert old in s, (old, s[:80])
    return s.replace(old, new)


# ---------- never ----------
d = load("never")
n6 = node(d, "n6")
n6["body"] = [
    n6["body"][0],
    "The supporting source is a 2005 USDA Economic Research Service report on the 20th-century transformation of US agriculture. Its overview page gives no figures, but the full report it links to does: about 41% of the US workforce was employed in agriculture in 1900 and 1.9% in 2000, while the number of tractors on farms grew from about 920,000 in 1930 to 4.7 million in 1960. The report ties the century's changes to productivity growth, the growing importance of national and global markets, and rising consumer influence, rather than to tractors alone.",
    "That backs the history: a small share of the old farm workforce now supplies the country's food. It doesn't back the comparison with AI or the claim that opponents of farm machines were wrong; those rest on the opinion piece.",
    "The critic's reply is that a farmer who bought a tractor kept farming and kept the gains, while much generative AI replaces a worker's output, so the analogy fits the business that buys the tool better than the person it replaces.",
]

n6a = node(d, "n6a")
n6a["body"][2] = rep(
    n6a["body"][2],
    "farms employed close to half of US workers around 1900 and about 2% today",
    "farms employed about 41% of US workers in 1900 and about 2% by 2000",
)

n6a1 = node(d, "n6a1")
n6a1["x"] = rep(
    n6a1["x"],
    "Farms employed close to half of US workers around 1900 and about 2% today",
    "Farms employed about 41% of US workers in 1900 and about 2% by 2000",
)
n6a1["body"][1] = (
    "Farms employed about 41% of US workers in 1900 and 1.9% in 2000, according to a 2005 USDA Economic Research "
    "Service report on 20th-century farming; a strategy+business article on farm jobs cites the same figures. "
    "Machines let a small share of the old workforce feed everyone. Over the same century, living standards rose "
    "for nearly everyone."
)
save("never", d)

# ---------- sameness ----------
d = load("sameness")
OLD_A = "especially the less experienced writers"
NEW_A = "especially writers who scored lower on a creativity test"
sm0 = node(d, "sm0")
sm0["body"][2] = rep(sm0["body"][2], "especially less experienced writers", NEW_A)
sm1 = node(d, "sm1")
sm1["x"] = rep(sm1["x"], OLD_A, NEW_A)
sm1["body"][1] = rep(sm1["body"][1], OLD_A, NEW_A)
sm1a = node(d, "sm1a")
sm1a["body"][1] = rep(
    sm1a["body"][1],
    "the gains were especially large for less experienced writers",
    "the gains were especially large for writers who scored lower on a creativity test taken before writing",
)
for i in ("sm2", "sm3"):
    n = node(d, i)
    n["body"][0] = rep(n["body"][0], OLD_A, NEW_A)

sm3a = node(d, "sm3a")
sm3a["s"] = 2
sm3a.pop("why", None)
sm3a["body"] = [
    sm3a["body"][0],
    "It says listeners mostly ignore those tracks. According to Deezer's own April 2026 figures, AI tracks drew only 1% to 3% of plays, and up to 85% of their plays in 2025 were found to be fake and removed from royalty payments. On this view, uploads measure supply, not attention, and the attention is still going to human-made music.",
    "This shows that, on one platform, AI music draws few real plays. It doesn't show that listeners are turning it down by choice: Deezer credits its own measures for the low figure, and it removes tracks it detects as AI from algorithmic recommendations and editorial playlists. The figures come from Deezer itself, with no outside check, and they don't show the flood is harmless, since fake plays still have to be caught.",
]

for q in d["qs"]:
    if q["id"] == "smq7":
        q["basis"] = rep(q["basis"], "especially beginners", "especially less creative ones")
save("sameness", d)

# ---------- noethics ----------
d = load("noethics")
ne1 = node(d, "ne1")
ne1["x"] = rep(
    ne1["x"],
    "collapsing entry-level hiring",
    "fewer young workers employed in the jobs most exposed to AI",
)
ne1["body"][1] = rep(
    ne1["body"][1],
    "Employment for 22- to 25-year-olds in the jobs most exposed to AI has fallen well below where it would otherwise be.",
    "Stanford's Digital Economy Lab finds employment for 22- to 25-year-olds in the jobs most exposed to AI about 19% below where it would be had it kept pace with peers in less exposed jobs, mostly through less hiring, though it sees no economy-wide displacement; the Budget Lab at Yale finds no clear AI-linked shift in the US job mix so far.",
)
if "yale_track" not in ne1["src"]:
    ne1["src"].append("yale_track")
save("noethics", d)

# ---------- training ----------
d = load("training")
t = node(d, "tn1a1")
t["s"] = 2
t.pop("why", None)
t["body"] = [
    "The reply narrows what the Anthropic ruling allowed. In Bartz v. Anthropic, Judge Alsup split the company's conduct in two. Training on books it had bought and scanned was fair use (the US defense that allows some copying without permission), but downloading millions of titles from pirate sites such as Library Genesis was not, and that part was headed for trial. Anthropic settled instead: on July 20, 2026, a court approved a $1.5 billion settlement covering roughly half a million works, at about $3,000 per work. Anthropic, a party to the case, says the ruling that training on books is fair use remains the law.",
    "Two days after Alsup's ruling, another judge took the opposite approach. In Kadrey v. Meta, Meta's books also came from shadow libraries, free download sites for pirated works. Judge Chhabria judged those downloads by their end purpose, training, and found they didn't tip that factor against Meta. He still said his ruling didn't make such training lawful.",
    "Both are trial-level rulings, and a settlement sets no binding precedent. The Third Circuit, an appeals court, ruled in September 2026 against a legal research startup, ROSS, that trained its tool on Westlaw's headnotes, but on competition and market harm, not on how the copies were obtained, and it left generative AI open.",
    "The move shows that one court treated pirated copies as a separate wrong, which cost a company $1.5 billion to settle, and that the training win isn't settled law. It doesn't show that courts generally will judge how copies were obtained apart from training, since the Meta ruling did the opposite, or that training on books bought legally is unlawful.",
]
save("training", d)
print("done")
