# svq3 (does live facial recognition help police catch wanted people?) moves from unknown to leans yes.
# Checked directly (Dec 14): Bland and Verrey, University of Cambridge, final report Mar 12, 2026,
# commissioned by Essex Police (conclusions: identifies wanted individuals with high accuracy under
# appropriate conditions; mistaken identifications very rare in operations; some groups identified
# more successfully than others; no measurable short-term deterrence). London Policing Ethics Panel,
# second report (June 2025): LFR has led to arrests of people wanted, but overall policing gains remain
# unclear and no public evidence yet meets its condition. Yeung and Li, Data & Policy (University of
# Birmingham news, Dec 2025): 2016-2020 trials in London, Wales, Berlin and Nice showed no clear benefits.
import json
P='data/threads/surveil.json'
d=json.load(open(P)); s=json.load(open('data/sources.json'))
s.setdefault('lfr_cambridge26',{'title':'University of Cambridge for Essex Police: Live Facial Recognition, Accuracy, Watchlists, and Deterrence (Mar 2026)','url':'https://essex.police.uk/SysSiteAssets/media/downloads/essex/about-us/live-facial-recognition/2026-03-12-lfr-accuracy-watchlists-deterrence-cambs-uni.pdf'})
s.setdefault('lpep_lfr25',{'title':'London Policing Ethics Panel: Five Years On, reviewing live facial recognition by the Met (Jun 2025)','url':'http://www.policingethicspanel.london/uploads/4/4/0/7/44076193/london_policing_ethics_panel_-_live_facial_recognition_-_second_report.pdf'})
s.setdefault('bham_lfr25',{'title':"University of Birmingham: Police facial recognition trials resemble a 'Wild West' (Dec 2025)",'url':'https://www.birmingham.ac.uk/news/2025/police-facial-recognition-trials-resemble-a-wild-west-with-inadequate-safeguards-and-oversight'})
for q in d['qs']:
    if q['id']=='svq3':
        q['level']='leans'
        q['says']="Leans yes for finding people on watchlists; whether it adds arrests that wouldn't happen otherwise hasn't been measured"
        q['basis']=("A University of Cambridge study commissioned by Essex Police (March 2026) concluded that live facial recognition can identify wanted people with high accuracy under the right conditions, though in its field test with volunteers at Essex's setting the system identified about half of the watchlisted people who passed the cameras, "
            "that mistaken identifications appear very rare in operations, and that it identifies some groups more successfully than others; it found no short-term drop in nearby crime. "
            "London's independent policing ethics panel (2025) said the Met's own unpublished data show arrests of people wanted, sometimes for considerable periods, but that the overall gains for policing remain unclear. "
            "A 2025 University of Birmingham study of trials from 2016 to 2020 in London, Wales, Berlin and Nice found the trials failed to demonstrate clear benefits. "
            "Police and government figures report many arrests (82 in under a year in West Yorkshire; 580 by the Met in a year, per the policing minister), but no study compares them with what other methods would have achieved.")
        q['quality']="one academic study commissioned by a police force, an independent ethics panel's review, and police and government arrest counts; no comparison with other methods"
        q['change']="Studies comparing arrests with and without the cameras, or finding that the people caught would have been caught anyway."
        for k in ['lfr_cambridge26','lpep_lfr25','bham_lfr25']:
            if k not in q['src']: q['src'].append(k)
        q['indep']=['lfr_cambridge26','lpep_lfr25']
        q['checked']='2026-12'
with open(P,'w') as f: json.dump(d,f,indent=1,ensure_ascii=False); f.write('\n')
with open('data/sources.json','w') as f: json.dump(s,f,indent=1,ensure_ascii=False); f.write('\n')
# Review (Dec 14, Opus reviewer; kept leans): panel's arrest point rests on the Met's own unpublished data
# ('considerable periods', not 'years'); Cambridge field test identified about half of watchlisted volunteers
# at Essex's setting (also in an independent summary of the report); Birmingham wording closer to source.
# Idempotent.
