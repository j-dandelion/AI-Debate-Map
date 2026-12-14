# Applied Dec 14, 2026: privilege (MyCity chatbot taken down Feb 2026), meta (m2a1 take no longer
# overclaims; Pew Oct 2026 and Quinnipiac Sep 2026 polls added), successor (su3a take separates evidence
# from judgement), okay (MIT session 4 was a new essay on a familiar topic, not revising). Do not re-run.
import json

def load(f): return json.load(open(f))
def save(f, d):
    with open(f, 'w') as fh:
        json.dump(d, fh, indent=1, ensure_ascii=False); fh.write('\n')
def words(n): return sum(len(p.split()) for p in n['body'])

# ---------- sources (re-read just before writing; append only) ----------
SF = 'data/sources.json'
new_src = {
 "markup_mycity26": {
  "title": "The Markup and THE CITY: Mamdani to kill the NYC AI chatbot we caught telling businesses to break the law (Jan 2026)",
  "url": "https://themarkup.org/artificial-intelligence/2026/01/30/mamdani-to-kill-the-nyc-ai-chatbot-we-caught-telling-businesses-to-break-the-law"
 },
 "thecity_mycity26": {
  "title": "THE CITY: Impact, chatbot canceled (city took the chatbot down as of Feb 5, 2026)",
  "url": "https://www.thecity.nyc/impact-chatbot-cancelled"
 },
 "nyc_ll35_26": {
  "title": "NYC Office of Technology and Innovation: Local Law 35 report on algorithmic tools, calendar year 2025 (Mar 2026; lists the MyCity chatbot as decommissioned in February 2026)",
  "url": "https://nyc.gov/assets/oti/downloads/pdf/reports/LL35%20Report%202025%20-%20Final%20-%202026-03-27.pdf"
 },
 "pew_ai_dec26": {
  "title": "Pew Research Center: Americans' views of AI turned more negative in 2026 (Dec 2026; survey of 5,273 US adults, Oct 2026)",
  "url": "https://www.pewresearch.org/internet/2026/12/09/americans-views-of-ai-turned-more-negative-in-2026/"
 },
 "quinnipiac_ai_sep26": {
  "title": "Quinnipiac University Poll: The age of artificial intelligence (Sep 2026; survey of 1,202 US adults)",
  "url": "https://poll.qu.edu/Poll-Release?releaseid=3969"
 },
}

# ---------- privilege ----------
PF = 'data/threads/privilege.json'
P = load(PF); PN = {n['id']: n for n in P['nodes']}; PQ = {q['id']: q for q in P['qs']}
n = PN['pv2']
n['body'] = [
 "If the problem is that poor people can't get lawyers, the direct fix is paying for lawyers: legal aid, right-to-counsel rules for evictions, and properly staffed public services.",
 "The worry is substitution. Once a cheap chatbot exists, budget-cutters can point to it as good enough, and the people who most need a human get a bot instead. New York City's MyCity chatbot was pitched as a friendlier way to deal with the government. When it was caught giving illegal advice in 2024, the city kept it online and added disclaimers, and it stayed up for nearly two more years.",
 "The claim is that AI shouldn't become the excuse for not funding human help, especially for problems where a wrong answer can cost someone their home or custody of their children. The MyCity case shows a city keeping a faulty bot running, not a bot replacing human help. In February 2026 the new mayor's administration took it down, after the mayor called it 'functionally unusable' and named it among ways to save money.",
]
n['src'] = ['markup_mycity', 'markup_mycity26', 'thecity_mycity26', 'nyc_ll35_26']
n['checked'] = '2026-12'
for f in n['an']['f']:
    if f.get('q') == 'pvq6':
        f['t'] = "NYC kept its faulty chatbot online nearly two years, then shut it down in 2026"
q = PQ['pvq6']
q['basis'] = ("No study on the map tracks whether AI tools have led to cuts in legal aid or other services. "
 "New York City's MyCity chatbot, caught giving illegal advice in 2024, stayed online with disclaimers until February 2026, "
 "when the new mayor's administration took it down; the mayor called it 'functionally unusable' and named it among ways to close a budget gap. "
 "In that case the city cut the bot, not human staff. "
 "Legal aid was already short before AI: LSC-funded programs turn away nearly a million people seeking help for lack of resources.")
q['quality'] = "one city's case, from news reporting and a city report, plus funding data; no direct study"
q['src'] = ['markup_mycity', 'markup_mycity26', 'thecity_mycity26', 'nyc_ll35_26', 'lsc_aid']
q['checked'] = '2026-12'
print('pv2', words(n))

# ---------- meta ----------
MF = 'data/threads/meta.json'
M = load(MF); MN = {n['id']: n for n in M['nodes']}; MQ = {q['id']: q for q in M['qs']}
n = MN['m2a1']
n['tk'] = ("A useful correction to the framing, but one the evidence doesn't settle yet. Pew shows that worry about AI is widespread and growing, not what worried people want done. "
 "Polls of all adults lean toward rules and a slower pace, but none has asked worried people to choose between rules and a ban, so how typical the hard line is remains unmeasured.")
assert n['body'][2].startswith("This shows that concern about AI is widespread")  # idempotent: rewrites same paragraph
n['body'][2] = ("This shows that concern about AI is widespread and growing. It doesn't show what people want done about it: the survey asked only about concern and excitement. "
 "Later polls of all adults point toward rules and a slower pace. In October 2026, 62% told Pew their bigger worry was that the government would not go far enough in regulating AI, "
 "and in September 2026 Quinnipiac found 47% wanted AI companies to slow down powerful AI until its safety could be evaluated and 30% wanted them to stop until then. "
 "Neither asked worried people to choose between rules and a ban. That most critics want rules, and that the hard line is a loud minority, is the reply's interpretation; the surveys didn't measure it.")
n['src'] = ['pew', 'pew_ai_dec26', 'quinnipiac_ai_sep26']
n['checked'] = '2026-12'
q = MQ['mtq2']
q['says'] = "Unknown; no survey on the map asks worried people directly"
q['basis'] = ("Pew's June 2026 survey found 52% more concerned than excited, 37% equally both and 9% more excited, but it asked only about concern and excitement, not what people want done. "
 "Two later polls of all adults, not just worried ones, lean toward rules and a slower pace without settling the question: in October 2026, 62% told Pew their bigger worry was that the government would not go far enough in regulating AI, against 19% who feared it would go too far; "
 "in September 2026 Quinnipiac found 47% wanting AI companies to slow down powerful AI until its safety can be evaluated, 30% wanting them to stop until then, and 19% for the current pace or faster. "
 "In 'The Moralization of Artificial Intelligence', most participants did not oppose using AI, while most of those who did said their views would not change even if AI proved beneficial. "
 "That most critics want rules, and that the hard line is a loud minority, is an interpretation the surveys didn't measure.")
q['quality'] = "surveys of concern, two polls of all adults on regulation and pace, and one study of attitudes; none asks worried people about bans versus rules"
q['src'] = ['pew', 'pew_ai_dec26', 'quinnipiac_ai_sep26', 'moral']
q['checked'] = '2026-12'
print('m2a1', words(n))

# ---------- successor ----------
SUF = 'data/threads/successor.json'
SU = load(SUF); SN = {n['id']: n for n in SU['nodes']}
n = SN['su3a']
n['tk'] = ("The evidence leans no: no one can currently tell whether an AI has conscious experiences, there is no accepted test for its values, and studying the question early doesn't change that yet. "
 "A judgement beyond what the evidence shows: until that changes, the safer default is keeping people in the future, since being wrong in that direction can be fixed and the other way can't.")
n['checked'] = '2026-12'

# ---------- okay ----------
OF = 'data/threads/okay.json'
O = load(OF); ON = {n['id']: n for n in O['nodes']}; OQ = {q['id']: q for q in O['qs']}
n = ON['ok0']
old = "and the reply says the order matters, with drafting first and AI revising afterwards."
assert old in n['body'][1] or 'write without AI first' in n['body'][1]
n['body'][1] = n['body'][1].replace(old, "and the reply says the order matters: write without AI first, then bring it in.")
n['checked'] = '2026-12'
n = ON['ok1']
assert n['body'][2].startswith("The reply below says to use it as a tutor")
n['body'][2] = ("The reply below says to use it as a tutor instead of a ghostwriter. In the same study, people who had written three essays without AI and then wrote a new one with ChatGPT, "
 "on a topic they had written about before, showed stronger brain engagement, and it says the tool isn't the problem; the order is.")
n['checked'] = '2026-12'
n = ON['ok1a']
n['x'] = ("In the same study, people who wrote three essays without AI and then wrote a new one with ChatGPT, on a familiar topic, showed strong brain engagement. "
 "The tool isn't the problem; the order is.")
n['body'][1] = ("Its evidence is the same MIT Media Lab study the point cites, released in June 2025 as a preprint before peer review. Participants who wrote their essays with ChatGPT showed the weakest engagement and the worst recall of what they had written. "
 "In a fourth session, people who had written their first three essays without any tools switched to ChatGPT and wrote a new essay on a topic they had already written about. "
 "They showed much stronger brain connectivity than the group that had used ChatGPT from the start, and better recall. The reply reads that as a lesson about order: write first, then bring in the tool.")
n['body'][2] = ("This shows that, in that study, people who had already written on a topic without AI stayed engaged when they then used it. "
 "It doesn't test revising your own draft with AI, since they wrote a new essay rather than editing an old one, and only 18 people took part in that session. "
 "Nor does it show that the effect holds outside a small study of adults writing essays, or that students given the choice will actually write first.")
for f in n['an']['f']:
    if f.get('q') == 'okq2':
        f['t'] = "Writing without AI first, then using it on a familiar topic, kept engagement strong"
n['an']['ch'] = "Studies finding that using AI after first writing without it also weakens learning."
n['checked'] = '2026-12'
q = OQ['okq2']
q['q'] = "Does writing without AI first keep people engaged once they use it?"
q['basis'] = ("In the same MIT Media Lab preprint, 9 participants who had written three essays without AI in earlier sessions then wrote a new essay with ChatGPT, on a topic they had written about before. "
 "They showed stronger brain connectivity than the group that used ChatGPT from the start, and better recall. "
 "The authors call this rewriting, but participants wrote a new essay rather than revising an earlier draft, so it doesn't directly test revising with AI. "
 "The study doesn't show the effect holds outside a small group of adults writing essays, or that students given the choice will write first.")
q['change'] = "Larger studies comparing the order of AI use in real classes, including revising one's own draft with AI."
q['checked'] = '2026-12'
print('ok1a', words(n), 'ok1', words(ON['ok1']), 'ok0', words(ON['ok0']))

# re-read sources just before writing, then append only the new keys
S2 = load(SF)
for k, v in new_src.items():
    assert S2.get(k, v) == v, k   # append only; identical if already added
    S2[k] = v
save(SF, S2)
for f, d in [(PF, P), (MF, M), (SUF, SU), (OF, O)]:
    save(f, d)
print('done')
