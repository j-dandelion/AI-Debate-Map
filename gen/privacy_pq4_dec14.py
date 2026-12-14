# pq4 (do people tell chatbots more personal things than search engines?) moves from unknown to contested.
# Checked directly (Dec 14, from the papers' own pages): Zaman and Garimella (Rutgers), arXiv 2605.23820
# (May 2026): 1,057 donated ChatGPT histories from Brazil, India, Nigeria and Pakistan; 34.5% of user
# messages contain personal information; for 212 Indian users with parallel Google Search and YouTube
# histories, no single source dominates for inferring demographics (ChatGPT best for age, education,
# voting; Google and YouTube search for gender, religion, income); "we do not claim it is uniformly more
# invasive". Tran et al., AIES 2025: 300 US ChatGPT users; 82% rated chatbot conversations sensitive or
# highly sensitive, more than email or social media posts; nearly half discussed health, over a third
# finances. MDPI JTAER 2025 experiment (210 participants, product search): stated willingness to disclose
# personal and financial information was higher for a search engine than an AI chatbot.
import json
P='data/threads/privacy.json'
d=json.load(open(P)); s=json.load(open('data/sources.json'))
s.setdefault('zaman_garimella26',{'title':'Zaman and Garimella (Rutgers): Inferential Privacy Leakage in Anonymized Conversational AI Logs, arXiv (May 2026)','url':'https://arxiv.org/html/2605.23820v1'})
s.setdefault('tran_aies25',{'title':'Tran et al.: Understanding Privacy Norms Around LLM-Based Chatbots, AIES 2025','url':'https://ojs.aaai.org/index.php/AIES/article/view/36735'})
s.setdefault('mdpi_chatbot_search25',{'title':'Consumer Responses to Generative AI Chatbots Versus Search Engines for Product Evaluation, JTAER (May 2025)','url':'https://www.mdpi.com/0718-1876/20/2/93'})
for q in d['qs']:
    if q['id']=='pq4':
        q['level']='contested'
        q['says']="Contested; chats hold a lot of personal information, but one study found search histories about as revealing of users' traits"
        q['basis']=("A 2026 Rutgers study of over 1,000 donated ChatGPT histories from Brazil, India, Nigeria and Pakistan found that 34.5% of users' messages contained personal information. "
            "For 212 Indian users who also donated Google Search and YouTube histories, no single source best predicted every trait: chat logs gave away age, education and voting preference best, "
            "while searches gave away gender, religion and income best, and the authors say chat logs are not uniformly more invasive. "
            "In a 2025 survey of 300 US ChatGPT users, 82% rated their chatbot conversations as sensitive, more than email or social media posts, and nearly half had discussed health. "
            "A 2025 experiment on product searches found people said they were more willing to give personal details to a search engine than to a chatbot. "
            "Meta says more than a billion people chat with Meta AI monthly.")
        q['quality']="one study comparing the same users' chat and search histories (India only), one US survey, one experiment on stated willingness"
        q['change']="More studies comparing the same users' chat and search data, especially in the US and Europe."
        for k in ['zaman_garimella26','tran_aies25','mdpi_chatbot_search25']:
            if k not in q['src']: q['src'].append(k)
        q['moves']['p2a']='partly'
        q['checked']='2026-12'
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
with open('data/sources.json','w') as f: json.dump(s,f,indent=1,ensure_ascii=False); f.write('\n')
# Review (Dec 14, Opus reviewer; kept contested): the 212-user comparison is India only; the paper measures
# how well each source predicts traits, not how much it reveals.
# Idempotent.
