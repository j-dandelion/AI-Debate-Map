# harms run 2026-12-12: source and body for bias b2 (newer models), and b2a's audit sentence, from Gao, Jiang and Yan (arXiv 2606.28978, June 2026). Do not re-run after review fixes.
import json
T='data/threads/bias.json'
raw=open(T).read(); t=json.loads(raw)
N={n['id']:n for n in t['nodes']}
b=N['b2']
b['x']="Labs test for bias now, and newer models do differently on those tests. In one 2026 audit of 14 models, the pro-White hiring gap shown by a 2023 model was gone in every model released from 2024 on."
b['src']=['llm_hire_audit26']
b['by']='AI developers and some researchers'
b['checked']='2026-12'
b['body']=[
 "This reply answers the claim that AI bakes in discrimination, since models trained on human data repeat human bias in hiring, lending and policing. It says the models have changed since the early studies.",
 "A June 2026 working paper by Zhenyu Gao, Wenxi Jiang and Yutong Yan tested 14 language models from eight companies, released between May 2023 and April 2026, on about 24,000 paired job postings each. The only 2023 model, OpenAI's GPT-3.5, favored White candidates by about 2 percentage points, the same direction as classic studies of human recruiters. Every model released in 2024 or later showed either no racial gap or a gap favoring Black candidates. In OpenAI's own line, the gap went from 2.1 points for White candidates in 2023 to about zero in a 2026 model. The pattern held across OpenAI, Anthropic, Meta, Google, xAI, DeepSeek, Alibaba and Zhipu models.",
 "This shows that the specific bias early studies found has faded in newer models on this test. It doesn't show newer models are neutral: the authors describe a reversal in direction, with gaps favoring Black candidates of up to 3 points and, on gender, favoring women. The paper is not yet peer reviewed. The reply below says models improve on the tests they're trained for, and that bias in a specific use only shows up when that use is checked."]
a=N['b2a']
old="A 2026 audit of 14 language models found hiring bias varied with each model's age, maker and size, which suggests a test result for one model says little about the next."
assert old in a['body'][2]
a['body'][2]=a['body'][2].replace(old,"A 2026 audit of 14 language models found hiring bias changed direction between model generations, from favoring White candidates to favoring Black candidates or showing no gap, and varied within one company's models by size. A test result for one model says little about the next.")
a['checked']='2026-12'
for n in (b,a): print(n['id'],sum(len(p.split()) for p in n['body']))
open(T,'w').write(json.dumps(t,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Retitled b2 to 'Newer models no longer show the old bias' and updated b2a's opening to match.
# Haiku review (approve with fixes): 7 of 8 applied by hand afterwards (title narrowed to the 2026 hiring test, x rewritten as a reversal, preprint, "paired postings", providers wording, gender "or no gap", b2a size claim hedged). b2 raised from weak to solid as the reviewer suggested; logged in docs/rating-audit.md. Declined: replacing the closing "reply below" pointer (house convention).
