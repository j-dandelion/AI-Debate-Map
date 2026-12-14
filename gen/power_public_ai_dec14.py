# Dec 14, 2026: public AI as the answer to concentration (listening lead, Dec 14: "AI isn't the problem,
# who owns it is, so build a publicly funded AI"). Adds k1b (c), a second reply to k1, and end point k1b1 (d),
# with facts question pwq8. Sources read via search excerpts Dec 14: Bertelsmann Stiftung's European Public
# AI brief (Jul 2026), ETH AI Center on Apertus (Dec 2026) and Apertus 1.5 (Jul 2026), iqgov.news on public
# language models (Sep 2026), Bruegel policy brief on EU compute (Dec 8, 2026).
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 6 fixes applied (brief date given as 2026 only, since the
# page dates disagree; CSCS isn't a university; Bruegel cites Juijn et al.'s list of operational and planned projects;
# Schlag quote framed as aims, with the release notes and swissinfo added for the performance gap, both read here;
# GPT-NL makers named). Declined: an NLP Lab benchmark whose publisher wasn't verified.
# Idempotent.
import json
P = "data/threads/power.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "bertelsmann_publicai26": ("Bertelsmann Stiftung: European Public AI (2026)",
   "https://www.bertelsmann-stiftung.de/en/unsere-projekte/projekte-startpunkt/digitalization-and-the-common-good/project-news/european-public-ai"),
 "eth_apertus26": ("ETH AI Center: Apertus (Dec 2026)", "https://ai.ethz.ch/research/apertus-intro.html"),
 "eth_apertus15": ("ETH AI Center: Apertus 1.5: Building the next generation of open AI infrastructure (Jul 2026)",
   "https://ai.ethz.ch/news-and-events/ai-center-news/2026/07/apertus-15-building-the-next-generation-of-open-ai-infrastructure.html"),
 "iqgov_publicllm26": ("iqgov.news: A public language model: why governments are training their own AI (Sep 2026)",
   "https://iqgov.news/article/a-public-language-model"),
 "apertus15_notes26": ("Swiss AI: Apertus 1.5 release notes (Hugging Face, Oct 2026)", "https://huggingface.co/blog/swiss-ai/apertus-v15-release-notes"),
 "swissinfo_apertus26": ("swissinfo.ch: One year on, has Swiss AI model Apertus lived up to the hype? (Sep 2026)", "https://www.swissinfo.ch/eng/swiss-ai/one-year-on-has-swiss-ai-model-apertus-lived-up-to-the-hype/91984276"),
 "bruegel_compute26": ("Bruegel: How can Europe address its pressing AI compute infrastructure shortfall? (Dec 2026)",
   "http://www.bruegel.org/policy-brief/how-can-europe-address-its-pressing-ai-compute-infrastructure-shortfall"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
if "k1b" not in N["k1"]["n"]:
    N["k1"]["n"].append("k1b")
    d["nodes"].append({
     "id": "k1b", "w": "c", "s": 2,
     "t": "Company open models aren't public AI, so build some",
     "x": "Open models still come mostly from companies that decide what to release. Supporters of public AI want models, data and computing that are publicly funded and governed. Swiss public research institutions have released Apertus, a fully open model, and the Canton of Ticino uses it to translate sensitive documents in-house.",
     "by": "Public AI advocates, some researchers and online critics of big tech",
     "src": ["bertelsmann_publicai26", "eth_apertus26", "eth_apertus15", "iqgov_publicllm26"],
     "n": ["k1b1"], "checked": "2026-12",
     "body": [
      "This reply answers the point that competition and open models keep AI from being concentrated. It accepts that open models exist, but argues they are mostly released by companies on their own terms. The fix it proposes is not to stop AI but to change who owns it: publicly funded and publicly governed AI.",
      "A 2026 brief from the German foundation Bertelsmann Stiftung sets out the idea for Europe: universal access to computing, data and models under open licences, investment aimed at public needs, and public control through oversight, funding or direct provision. It calls for a family of European public foundation models that stay open and are democratically governed, and warns that publicly funded computing, models and datasets that mainly serve proprietary products would leave Europe paying for infrastructure others steer.",
      "Some public models exist. ETH Zurich, EPFL and the Swiss National Supercomputing Centre released Apertus in September 2025, publishing its weights, training data, code, intermediate checkpoints and methods, and released Apertus 1.5 in July 2026. In the Canton of Ticino it powers an in-house translation service for sensitive government documents. In the Netherlands, three state-linked non-profits (TNO, the Netherlands Forensic Institute and SURF) are building GPT-NL.",
      "This shows public AI can be built and used. It doesn't show public models can match the leading private ones, or that governments will fund them at that scale."
     ],
     "an": {"v": ["accountability", "access"], "vx": "Systems this important should answer to the public, not only to owners.",
            "a": [{"t": "Public bodies can build models good enough to rely on", "hit": "k1b1"},
                  {"t": "Ownership, not the technology, drives the concentration"}],
            "f": [{"t": "Apertus: fully open Swiss public model, version 1.5 in July 2026"},
                  {"t": "Ticino translates sensitive documents in-house with Apertus"}],
            "ch": "Public models staying far behind and little used."}
    })
    d["nodes"].append({
     "id": "k1b1", "w": "d", "s": 2,
     "t": "Public AI is small next to private builders",
     "x": "Apertus's builders say it isn't aimed at frontier models, and their own tests show it still trailing leading open-weight models. In the EU, a list Bruegel cites has only 9 of 101 operational and planned AI computing projects publicly owned, and the planned public-private gigafactories would add about 4% of 2031 capacity.",
     "by": "Some economists and AI industry voices",
     "src": ["apertus15_notes26", "swissinfo_apertus26", "eth_apertus15", "iqgov_publicllm26", "bruegel_compute26"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the call to build public AI. It doesn't argue public AI is bad, only that it is too small to change who holds power in AI.",
      "The models lag. Apertus's October 2026 release notes say the new version is still trailing frontier open-weight models, and a September 2026 swissinfo report notes the team's own benchmarks show the 70-billion-parameter model well behind similarly sized open-weight models, especially in programming, maths and reasoning. One of its leads, Imanol Schlag, describes the aim as trustworthy, transparent AI others can build on, not competing with frontier models from private companies. A September 2026 overview of public language models notes that smaller public projects rarely match the largest commercial systems on general benchmarks, and that their case is a public-sector option governments control, not beating commercial AI.",
      "The computing is mostly private. A December 2026 Bruegel brief, citing a list by Juijn and others of 101 operational and planned AI computing centres in the EU through 2031, finds 76 fully financed by private firms, holding 84% of planned capacity, with only nine publicly owned and 16 mixed. The five planned AI gigafactories, which mix public and private money, would supply about 4% of the EU's projected capacity in 2031. Bruegel argues private finance isn't the bottleneck, names permitting and grid connections as the real limits, and says subsidies beyond a few strategic uses aren't justified.",
      "This shows public AI is a niche today. It doesn't settle whether bigger public investment would close the gap, which is a political choice."
     ],
     "cx": "Whether public AI can grow large enough to check private power, or stays a useful niche for governments.",
     "tk": "Public models exist and serve some public needs, but they trail the best systems and the EU's planned computing is mostly private. Whether to fund public AI at frontier scale is a values choice the evidence can't make.",
     "kind": "facts", "q": "pwq8",
     "an": {"v": ["progress", "truth"], "vx": "Judge a remedy by whether it can work at the scale needed.",
            "a": [{"t": "Public money won't reach the scale private labs spend"}],
            "f": [{"t": "List cited by Bruegel: 9 of 101 EU AI compute projects public"},
                  {"t": "Public models rarely match top commercial systems on benchmarks", "q": "pwq8"}],
            "ch": "A public model matching the leading private ones."}
    })
Q = {q["id"]: q for q in d["qs"]}
if "pwq8" not in Q:
    d["qs"].append(
     {"checked": "2026-12", "id": "pwq8", "kind": "facts",
      "q": "Do publicly built AI models match the leading private ones?",
      "level": "leans", "says": "Leans no",
      "basis": "Apertus's release notes say it still trails frontier open-weight models, and its team's benchmarks show the 70-billion-parameter model well behind similarly sized open-weight models. An overview of public language models finds smaller public projects rarely match the largest commercial systems on general benchmarks.",
      "quality": "developers' own benchmarks, one news report and one overview; no independent head-to-head test read",
      "change": "A public model scoring near the leaders in independent tests.",
      "src": ["apertus15_notes26", "swissinfo_apertus26", "iqgov_publicllm26"],
      "indep": ["swissinfo_apertus26", "iqgov_publicllm26"],
      "moves": {"k1b": "partly", "k1b1": "fits"}})
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
