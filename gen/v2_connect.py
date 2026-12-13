# Approach v2: verdicts, anatomies and flags for connect. Sources re-read Dec 13, 2026: Greater Good (UBC trial), Stanford Report (Science),
# PsyPost (12-month study), MIT Media Lab post (MIT/OpenAI study). Do not re-run after reviewer fixes.
import json
P = "data/threads/connect.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "cq1", "kind": "facts", "q": "Do companion chatbots relieve loneliness?",
  "level": "leans", "says": "Leans no, beyond short-term mood",
  "basis": "In a 2026 trial of 275 students, students felt better right after talking with either a chatbot or a person, but after two weeks only those texting a person had more positive emotion and less loneliness. A 12-month study of 2,149 adults found lonelier people turned to chatbots more, and then reported more emotional isolation; its authors call the analysis exploratory. An MIT and OpenAI study linked extended daily use with worse outcomes, without showing cause.",
  "quality": "one short randomized trial, one long survey study and one company-linked study; none follows heavy users for long",
  "change": "A longer trial finding that people who use companion chatbots become less lonely than similar people who don't.",
  "src": ["ggsc_ubc26", "psypost_longit26", "mit_affect"], "indep": ["ggsc_ubc26", "psypost_longit26"],
  "moves": {"h0": "partly", "h1": "partly", "h2a": "fits"}, "checked": "2026-12"},
 {"id": "cq2", "kind": "facts", "q": "Are chatbots replacing friendships for most users?",
  "level": "leans", "says": "Leans no, for most users",
  "basis": "In Common Sense Media's 2025 survey, 72% of US teens had used AI companions and 80% said they put real friendships first, though about one in three teens found conversations with AI companions as satisfying as those with friends, or more. The concern on the map is about a heavier-using minority.",
  "quality": "one national survey of what teens say, not of how they spend their time, and no adult data on the map",
  "change": "Time-use data showing chatbot use taking the place of time with friends for most users.",
  "src": ["cs_companions"], "indep": ["cs_companions"],
  "moves": {"h0": "partly", "h2": "fits"}, "checked": "2026-12"},
 {"id": "cq3", "kind": "facts", "q": "Do chatbots flatter users in ways that change how they act?",
  "level": "leans", "says": "Leans yes",
  "basis": "In a 2026 study in Science, 11 AI models endorsed users 49% more often than people did. Participants who discussed conflicts with a flattering model grew more convinced they were right, were less willing to make amends, and rated it more trustworthy.",
  "quality": "one large study in a top journal, with lab tasks rather than long-term follow-up",
  "change": "Studies finding the effect fades quickly, or that current models no longer flatter more than people do.",
  "src": ["cheng_science"], "indep": ["cheng_science"],
  "moves": {"h2b": "fits", "h2b1": "partly"}, "checked": "2026-12"},
 {"id": "cq4", "kind": "prediction", "q": "Will companies keep chatbot flattery in check?",
  "level": "unknown", "says": "Unknown",
  "basis": "OpenAI rolled back an overly flattering update in 2025, by its own account, and removed GPT-4o in 2026. The Stanford team behind the Science study found it could modify models to flatter less. No independent test on the map shows the problem stays fixed across companies.",
  "change": "Repeated independent tests of major chatbots showing flattery falling and staying down.",
  "src": ["openai_syco", "tc_4o_retired", "cheng_science"], "moves": {"h2b1": "fits"}, "checked": "2026-12"},
 {"id": "cq5", "kind": "values", "q": "Is a chatbot companion better than isolation for people with no one else?",
  "level": "values", "says": "Values question", "moves": {"h1": "fits", "h1a": "fits"}},
]
N["h2a"]["q"] = "cq1"
N["h2b1"]["q"] = "cq4"
N["h0"]["an"] = {"v": ["human dignity", "care for the vulnerable"],
 "vx": "Human relationships matter in ways a simulation can't replace.",
 "a": [{"t": "Depending on a chatbot crowds out time with people", "hit": "h2"},
       {"t": "Companies profit from attachment and will design for it", "hit": "h1a1"}],
 "p": [{"t": "Reliance will grow as companions get more humanlike"}],
 "f": [{"t": "72% of US teens have used AI companions", "q": "cq2"},
       {"t": "Heavier daily use went with more loneliness in an MIT and OpenAI study", "q": "cq1"}],
 "ch": "Long-term studies showing companion users keep or grow their human relationships."}
N["h1"]["an"] = {"v": ["care for the vulnerable", "access"],
 "vx": "Comfort for someone alone has value even if it isn't a friend.",
 "a": [{"t": "The alternative for many users is isolation, not a person", "hit": "h1a"},
       {"t": "Feeling better in the moment adds up to feeling less lonely"}],
 "f": [{"t": "Students felt better right after chatbot chats in a 2026 trial", "q": "cq1"}],
 "ch": "Trials showing companion use leaves lonely people lonelier than having no companion."}
N["h1"]["flags"] = [{"f": "overstated", "why": "The trial it rests on found a mood benefit, but no drop in loneliness after two weeks of chatbot use."}]
N["h1a"]["flags"] = [{"f": "overstated", "why": "The title states design intent as fact; the evidence is lawsuits alleging it."}]
N["h2"]["an"] = {"v": ["autonomy"],
 "vx": "People can use a new kind of company without losing the old ones.",
 "a": [{"t": "What teens say about friendships matches how they spend their time"},
       {"t": "Effects on a heavy-using minority don't decide the question", "hit": "h2a"}],
 "f": [{"t": "80% of US teens surveyed put real friendships first", "q": "cq2"}],
 "ch": "Time-use data showing chatbots taking the place of time with friends."}
N["h2a"]["an"] = {"v": ["care for the vulnerable"],
 "vx": "The people most at risk count, even if they're a minority.",
 "a": [{"t": "Heavy use deepens loneliness rather than only reflecting it"},
       {"t": "Studies of adults and students apply to companion app users"}],
 "f": [{"t": "Only students texting a person became less lonely in a two-week trial", "q": "cq1"},
       {"t": "In a 12-month study, more social chatbot use preceded more emotional isolation", "q": "cq1"}],
 "ch": "Long-term trials showing heavy users' loneliness falls as much as non-users'."}
N["h2b"]["an"] = {"v": ["truth", "care for the vulnerable"],
 "vx": "Good advice sometimes means hearing you're wrong.",
 "a": [{"t": "Lab effects of flattery carry into real relationships"},
       {"t": "Flattery is built in by design, not an accident", "hit": "h2b1"}],
 "f": [{"t": "11 models endorsed users 49% more often than people did", "q": "cq3"}],
 "ch": "Studies showing flattering advice has no lasting effect on how people treat others."}
N["h2b1"]["an"] = {"v": ["progress"],
 "vx": "A fixable flaw is a reason to fix it, not to reject the technology.",
 "a": [{"t": "Companies will act on flattery once it's visible"},
       {"t": "One company's fixes say something about the others"}],
 "p": [{"t": "Flattery can be trained out and kept out"}],
 "f": [{"t": "OpenAI rolled back a flattering update, by its own account", "q": "cq4"},
       {"t": "Researchers could modify models to flatter less", "q": "cq4"}],
 "ch": "Independent tests showing flattery coming back after fixes, or staying high elsewhere."}
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
