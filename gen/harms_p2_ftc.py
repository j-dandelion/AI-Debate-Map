# Done: harms run 2026-12-12. Do not re-run.
import json
SRC='data/sources.json'; T='data/threads/privacy.json'
s=json.load(open(SRC))
url='https://www.ftc.gov/news-events/news/press-releases/2024/09/ftc-staff-report-finds-large-social-media-video-streaming-companies-have-engaged-vast-surveillance'
assert not any('ftc-staff-report-finds-large-social-media' in v.get('url','') for v in s.values())
assert 'ftc_6b24' not in s
d=json.load(open(T))
n=[x for x in d['nodes'] if x['id']=='p2'][0]
assert n['src']==[] and len(n['body'])==3
s['ftc_6b24']={'title':'FTC staff report finds large social media and video streaming companies have engaged in vast surveillance (Sept 2024)','url':url}
n['src']=['ftc_6b24']
n['checked']='2026-12'
n['body'].insert(2,"There is evidence for the precedent. In September 2024, the US Federal Trade Commission released a staff report, approved 5-0, on nine social media and video streaming companies, including Meta, YouTube, TikTok's owner ByteDance, Amazon and X. It found they collected data about both users and non-users, including from data brokers, could keep it indefinitely, and fed personal information into automated systems that people had little or no way to opt out of. That supports the claim that large-scale collection predates chatbots. It cuts both ways, though: the FTC treated those practices as a problem, so the precedent shows AI isn't unique, not that the practice is harmless.")
for f,o in ((SRC,s),(T,d)):
    raw=open(f).read()
    open(f,'w').write(json.dumps(o,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
# Review (Haiku, 2026-12-12): approve with fixes. Applied: "decades" -> "years" in x and body (source
# covers 2020-2024), opt-out wording matched to source, long sentence split. Declined: retitle and
# dropping "search" from the reply's stated claim (it reports what the side argues; the title is the
# common form of the argument, and the new paragraph says the evidence covers social media and streaming).
