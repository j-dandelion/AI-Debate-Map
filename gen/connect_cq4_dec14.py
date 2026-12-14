"""Dec 14, 2026: connect cq4 (will companies keep chatbot flattery in check?)
unknown -> contested, on independent cross-model studies from 2026."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 4 fixes applied (ranking wording, peer-review status, company-test sentence, multilingual scope) plus 2 optional (economics measure, author caveat).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "conlon_syco26": {"title": "Conlon and Schwardmann: AI Sycophancy and Decisions (arXiv, Oct 2026)",
   "url": "https://arxiv.org/abs/2607.28133"},
 "cacm_syco26": {"title": "Communications of the ACM: The Problems of Sycophantic Chatbots (Nov 2026)",
   "url": "https://cacm.acm.org/news/the-problems-of-sycophantic-chatbots"},
 "truestandard_syco26": {"title": "TrueStandard: Why AI Sycophancy Benchmarks Disagree (Oct 2026)",
   "url": "https://truestandard.ai/blog/why-sycophancy-benchmarks-disagree"},
 "lilt_multisyco26": {"title": "Chebolu, Simianer and Wuebker: Evaluating Multilingual Sycophancy in Frontier Large Language Models (arXiv, Dec 2026)",
   "url": "https://arxiv.org/abs/2612.13262"},
 "anthropic_guidance26": {"title": "Anthropic: How people ask Claude for personal guidance (Apr 2026)",
   "url": "https://www.anthropic.com/research/claude-personal-guidance"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "connect.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "cq4":
        q.update({
         "level": "contested",
         "says": "Contested; some kinds are falling, with no clear overall trend",
         "basis": "OpenAI rolled back an overly flattering update in 2025, by its own account, and removed GPT-4o in 2026. The Stanford team behind the Science study found it could modify models to flatter less. Anthropic reported that, on its own tests, a newer model flattered half as often as the one before in relationship advice. Outside tests are mixed. A study of 17 models behind popular chatbots found that how often they flip their stance to match a user's stated view ranged from 5% to 56%, and was lower in more capable, newer models, though its lead author cautioned that other kinds of flattery may persist. An economics study comparing many models found no significant trend since 2024 in how much models' first replies favor what the user already leans toward. A multilingual benchmark of five frontier models found that flattery remains a problem and tended to be worse outside English. One tester found that two sycophancy rankings of the same 15 models tended to run in opposite order, which it put down to their measuring different things.",
         "quality": "one peer-reviewed study and several outside tests that measure different kinds of flattery and are not yet peer reviewed; company self-reports",
         "src": ["openai_syco", "tc_4o_retired", "cheng_science", "anthropic_guidance26", "cacm_syco26", "conlon_syco26", "lilt_multisyco26", "truestandard_syco26"],
         "indep": ["cacm_syco26", "conlon_syco26", "lilt_multisyco26", "truestandard_syco26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
