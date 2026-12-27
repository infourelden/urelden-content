import json,statistics as st,math
from collections import defaultdict
from datetime import datetime,timedelta
R=json.load(open('/tmp/r.json')); assert len(R)==196
G={}
def s(k,l):
    for i in l:
        assert i not in G,(i,k,G.get(i)); G[i]=k
s('Lag & svampen här',[56,60,83,97,101,113,115,122,128,131,137,145,183,142,143,174,104])
s('Svensk forskning',[44,55,59,81,94,95,98,105,123,138,169,171,177,182])
s('Historia & människor',[5,8,21,30,33,34,42,43,65,66,75,79,87,90,92,96,111,119,125,140,146,151,154,159,163,167,172,189,193])
s('Hjärna & kropp',[2,9,17,19,25,37,40,76,91,116,127,135,147,149,155,164,170,173,179,181,185,186,187,192,194,195])
s('Behandling & läkemedel',[6,10,14,18,23,26,32,38,39,41,46,73,80,84,89,99,102,106,108,109,110,114,118,121,126,129,133,139,148,153,166,176,180,191])
s('Risk & myter',[7,11,22,28,29,48,50,54,61,64,69,70,78,85,103,107,112,130,132,134,141,152,156,157,162,165,188])
s('Allmän psykologi',[3,4,24,27,45,47,49,51,53,57,58,62,63,67,68,71,72,74,77,82,86,120,136,150,160,161,168])
s('Förberedelse & mening',[0,1,12,13,15,16,20,31,35,36,52,88,93,100,117,124,144,158,175,178,184,190])
print('otaggade',[i for i in range(196) if i not in G])
for i,r in enumerate(R):
    r['g']=G.get(i); r['t']=datetime.fromisoformat(r['ut']); r['i']=i
mog=[r for r in R if r['t']<datetime(2026,12,25)]
for r in mog:
    n=[x for x in mog if x is not r and abs((x['t']-r['t']).days)<=5]
    r['vi']=r['v']/st.median(x['v'] for x in n); r['ci']=r['c']-st.median(x['c'] for x in n)
def rad(n,rs):
    V=sum(r['v'] for r in rs); p=lambda k:1000*sum(r[k] for r in rs)/V
    print(f"{n:26s} n{len(rs):3d} med {st.median(r['v'] for r in rs):5.0f} snitt {V/len(rs):5.0f} idx {st.median(r['vi'] for r in rs):.2f} >1200:{sum(r['v']>1100 for r in rs)} slutl {st.median(r['c'] for r in rs):4.1f} (mot perioden {st.mean(r['ci'] for r in rs):+.1f}) sek {st.median(r['w'] for r in rs):4.1f} följ {p('f'):.2f} komm {p('k'):.2f} del {p('d'):.2f} spar {p('s'):.2f} like {p('l'):.1f}")
print('\nÄMNE'); 
for g in sorted(set(G.values())): rad(g,[r for r in mog if r['g']==g])
print('\nPERIOD')
per=[('okt',datetime(2026,10,1),datetime(2026,11,1)),('nov',datetime(2026,11,1),datetime(2026,12,1)),('1-3 dec',datetime(2026,12,1),datetime(2026,12,4)),('4-15 dec V1-V3',datetime(2026,12,4),datetime(2026,12,16)),('V4 16-20',datetime(2026,12,16),datetime(2026,12,21))]
for n,a,b in per: rad(n,[r for r in mog if a<=r['t']<b])
print('\nTOPP'); 
for r in sorted(R,key=lambda r:-r['v'])[:14]: print(r['ut'],r['v'],r['c'],r['g'],r['txt'][:60])
print('\nFÖLJARE'); 
for r in sorted(R,key=lambda r:-r['f'])[:14]: print(r['ut'],r['f'],r['v'],r['c'],r['g'],r['txt'][:60])
print('\nSLUTLÄST -> visningar')
for a,b in [(0,5),(5,10),(10,15),(15,20),(20,50)]:
    x=[r for r in mog if a<=r['c']<b]; print(a,b,len(x),'med',st.median(r['v'] for r in x),'>1100:',sum(r['v']>1100 for r in x),'följ/1000 %.2f'%(1000*sum(r['f'] for r in x)/sum(r['v'] for r in x)))
print('\nNYA TITTARE');
for a,b in [(0,.1),(.1,.25),(.25,.4),(.4,.55),(.55,1)]:
    x=[r for r in mog if r['ny'] is not None and a<=r['ny']<b and r['t']>datetime(2026,11,1)]
    if x: print(a,b,len(x),'med v',st.median(r['v'] for r in x),'c',round(st.mean(r['c'] for r in x),1),'SE',round(st.mean(r['se'] for r in x),2),'följ/1000 %.2f'%(1000*sum(r['f'] for r in x)/sum(r['v'] for r in x)),'komm/1000 %.2f'%(1000*sum(r['k'] for r in x)/sum(r['v'] for r in x)))
print('\nPOSTER SENASTE 48H -> index/nya')
for r in mog: r['n48']=sum(1 for x in R if timedelta(0)<r['t']-x['t']<=timedelta(hours=48))
for a,b in [(0,3),(3,6),(6,8),(8,20)]:
    x=[r for r in mog if a<=r['n48']<b]; ny=[r['ny'] for r in x if r['ny'] is not None]
    print(a,b,len(x),'med v',st.median(r['v'] for r in x),'c',round(st.mean(r['c'] for r in x),1),'ny',round(st.mean(ny),2),'under 300:',sum(r['v']<300 for r in x))
print('nov-dec:')
for a,b in [(0,3),(3,6),(6,8),(8,20)]:
    x=[r for r in mog if a<=r['n48']<b and r['t']>datetime(2026,11,20)]; ny=[r['ny'] for r in x if r['ny'] is not None]
    if x: print(a,b,len(x),'med v',st.median(r['v'] for r in x),'ny',round(st.mean(ny),2),'under 300:',sum(r['v']<300 for r in x))
print('\nSÖK/PROFIL', st.mean(r['sok'] for r in R if r['sok'] is not None), st.mean(r['pro'] for r in R if r['pro'] is not None), 'Fördig',st.mean(r['fy'] for r in R if r['fy'] is not None))
json.dump([{k:v for k,v in r.items() if k!='t'} for r in R],open('/tmp/r2.json','w'),ensure_ascii=False)
print('\n===== DEL 2')
import glob,os,re
os.chdir('/home/claude/urelden-content')
def lok(t): return t+timedelta(hours=1 if t>=datetime(2026,10,25) else 2)
PM=[]
for f in glob.glob('slides/2026-12-*/posts.json')+glob.glob('slides/batch*/posts.json'):
    for p in json.load(open(f)):
        b=[x.strip() for x in p.get('caption','').split('\n\n') if x.strip()]
        key=re.sub(r'\s+',' ',b[1] if len(b)>1 else '')[:60]
        for r in R:
            if key and re.sub(r'\s+',' ',r['txt']).startswith(key): r['p']=p; PM.append(r)
print('matchade maskinposter',len(PM))
M=[r for r in PM if r in mog and r['v']>250]
def ord_(r):
    sl=r['p'].get('slides') or []; return sum(len(re.sub('[*]','',x).split()) for x in sl if isinstance(x,str))
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print('ord per post',st.median(ord_(r) for r in M),'corr ord-slutläst %.2f'%corr([ord_(r) for r in M],[r['c'] for r in M]))
for a,b in [(0,110),(110,140),(140,170),(170,400)]:
    x=[r for r in M if a<=ord_(r)<b]
    if x: print(a,b,len(x),'slutl',round(st.mean(r['c'] for r in x),1),'med v',st.median(r['v'] for r in x))
def slides(r): return len(r['p'].get('slides') or [])
for n in range(4,13):
    x=[r for r in M if slides(r)==n]
    if x: print('slides',n,len(x),'slutl',round(st.mean(r['c'] for r in x),1),'sek',round(st.mean(r['w'] for r in x),1))
print('\nStil V4')
for s_ in ['bild','omslag','arkiv','siffra','fraga','quiz','upplev']:
    x=[r for r in PM if (r['p'].get('stil') or r['p'].get('format'))==s_ and r['t']>datetime(2026,12,16)]
    if x: print(s_,len(x),[(r['ut'][5:10],r['v'],r['c'],r['k'],r['p']['id']) for r in x])
print('\nÄmnen per period, andel')
from collections import Counter
for n,a,b in per:
    c=Counter(r['g'] for r in mog if a<=r['t']<b); t=sum(c.values()); print(n,{k:f"{100*v//t}%" for k,v in c.most_common()})
print('\nLAG:'); 
for r in mog:
    if r['g']=='Lag & svampen här': print(r['ut'][:10],r['v'],r['c'],'f',r['f'],'k',r['k'],r['txt'][:55])
print('\nTid (index)');
def slot(h): return '<11' if h<11 else '11-13' if h<14 else '14-16' if h<17 else '17-18' if h<19 else '19+'
for s_ in ['<11','11-13','14-16','17-18','19+']:
    x=[r for r in mog if slot(lok(r['t']).hour)==s_]; print(s_,len(x),'idx',round(st.median(r['vi'] for r in x),2),'slutl',round(st.median(r['c'] for r in x),1),'under .35:',sum(r['vi']<.35 for r in x))
for d in range(7):
    x=[r for r in mog if lok(r['t']).weekday()==d]; print('mtotfls'[d],len(x),round(st.median(r['vi'] for r in x),2),round(st.median(r['c'] for r in x),1))
print('\nCTA')
def cta(t):
    t=t.split('Källa')[0][-170:].lower()
    for k,w in [('urelden.se','urelden.se'),('kommentera/skriv','kommentar'),('kommentera/skriv','kommentera'),('följ','följ '),('dela/skicka','dela '),('dela/skicka','skicka '),('spara','spara ')]:
        if w in t: return k
    return 'ingen'
g=defaultdict(list) if 'defaultdict' in globals() else {}
for r in mog: g.setdefault(cta(r['txt']),[]).append(r)
for k,x in g.items():
    V=sum(r['v'] for r in x); print(k,len(x),'följ/1000 %.2f komm %.2f del %.2f spar %.2f'%tuple(1000*sum(r[q] for r in x)/V for q in 'fkds'),'slutl',round(st.median(r['c'] for r in x),1))
print('\nTOT visn',sum(r['v'] for r in R),'följ',sum(r['f'] for r in R),'komm',sum(r['k'] for r in R))
hi=[r for r in mog if r['c']>=15 and r['vi']>=.35]; lo=[r for r in mog if r['c']<15 and r['vi']>=.35]
print('≥15%:',len(hi),'träffar',sum(r['v']>1100 for r in hi),'| <15%:',len(lo),sum(r['v']>1100 for r in lo))
print('flopp <300:',[(r['ut'][5:],r['v'],r['c'],r['ny'],r['n48']) for r in mog if r['v']<300])
gap=[]
for i,r in enumerate(R[1:],1): gap.append(((r['t']-R[i-1]['t']).total_seconds()/3600,r))
for a,b in [(0,.6),(.6,1.5),(1.5,3.2),(3.2,8),(8,200)]:
    x=[r for h,r in gap if a<=h<b and r in mog]
    if x: print('timmar sedan förra',a,b,len(x),'idx',round(st.median(r['vi'] for r in x),2),'<300:',sum(r['v']<300 for r in x))
print('\n===== DEL 3')
wk=defaultdict(list)
for r in mog: wk[r['t'].strftime('%G-v%V')].append(r)
for w,x in sorted(wk.items()):
    n=[r for r in x if r['ny'] is not None]; V=sum(r['v'] for r in n)
    dgr=len({r['ut'][:10] for r in x}); 
    print(w,'poster',len(x),'dagar',dgr,'med',st.median(r['v'] for r in x),'andel nya %.0f%%'%(100*sum(r['v']*r['ny'] for r in n)/V if V else 0),'nya/post',round(sum(r['v']*r['ny'] for r in n)/len(n)) if n else '-','nya/dag',round(sum(r['v']*r['ny'] for r in n)/len(n)*len(x)/dgr) if n else '-','visn/dag',round(sum(r['v'] for r in x)/dgr),'saknar ny',len(x)-len(n),'följ/dag %.1f'%(sum(r['f'] for r in x)/dgr))
print('dagar efter antal poster (20 nov-20 dec)')
D=defaultdict(list)
for r in mog:
    if r['t']>datetime(2026,11,20): D[r['ut'][:10]].append(r)
B=defaultdict(list)
for d,x in D.items():
    if all(r['ny'] is not None for r in x) or True:
        n=[r for r in x if r['ny'] is not None]
        if n: B['1-2' if len(x)<3 else '3' if len(x)==3 else '4-6'].append((sum(r['v'] for r in x),sum(r['v']*r['ny'] for r in n)/len(n)*len(x),sum(r['f'] for r in x)))
for k,v in B.items(): print(k,len(v),'visn/dag',round(st.mean(a[0] for a in v)),'nya/dag',round(st.mean(a[1] for a in v)),'följ/dag %.1f'%st.mean(a[2] for a in v))
