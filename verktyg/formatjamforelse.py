"""Jämför de tre formaten: röda rutor (V0), anteckningar (V1 till V3), nya systemet (V4) och video. Körs: python3 verktyg/formatjamforelse.py"""
import pandas as pd, numpy as np
a=pd.read_csv('data/djupanalys_2026-12-27.csv'); p=pd.read_csv('data/poster.csv')
a['t']=pd.to_datetime(a.publicerad_utc,utc=True); p['t']=pd.to_datetime(p.datum+' '+p.tid).dt.tz_localize('Europe/Stockholm').dt.tz_convert('UTC')
a=a.sort_values('t'); p=p.sort_values('t'); m=pd.merge_asof(p,a,on='t',direction='nearest',tolerance=pd.Timedelta('3min'),suffixes=('','_a'))
m['slut']=m.slutlast_pct.fillna(m.slutlast); m['fol']=m.foljare_a.fillna(m.foljare); m['spar']=m.sparningar_a.fillna(m.sparningar); m['vis']=m[['visningar','visningar_a']].max(axis=1)
F={'V0 manuell (röda rutor)':'1 röda','V1 Anteckningar':'2 anteckn','V2 stämpel':'2 anteckn','V3 glaskort':'2 anteckn','V4 stilar':'3 nya','video':'4 video'}; m['f']=m.design.map(F)
s=pd.Series(1,index=m.t); m['tat']=[int(((m.t<=t)&(m.t>t-pd.Timedelta('24h'))).sum()) for t in m.t]
if __name__=='__main__':
    m['amne'].fillna('okänt',inplace=True) if 0 else None
    mog=m[m.t<pd.Timestamp('2026-12-29T12:00Z')]
    print('utan träff',m.slutlast_pct.isna().sum(),'av',len(m))
    def rad(g): v=g.vis.sum(); return pd.Series(dict(n=len(g),dagar=g.datum.nunique(),per_dag=len(g)/max(1,g.datum.nunique()),med=g.vis.median(),snitt=g.vis.mean(),topp1000=100*(g.vis>1000).mean(),under300=100*(g.vis<300).mean(),slut_med=g.slut.median(),slut20=100*(g.slut>=20).mean(),fol1000=1000*g.fol.sum()/v,kom1000=1000*g.kommentarer.sum()/v,del1000=1000*g.delningar.sum()/v,lik1000=1000*g.likes.sum()/v,spar1000=1000*g.spar.sum()/v,nya=100*g.andel_nya.mean(),lastid=g.lastid_sek.median(),fol=g.fol.sum()))
    pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
    print(mog.groupby('f').apply(rad).round(2).T.to_string())
    print('\nper design'); print(mog.groupby('design').apply(rad).round(2)[['n','med','slut_med','fol1000','kom1000','del1000','nya']].to_string())
    print('\nämnesmix %'); print((pd.crosstab(mog.f,mog.amne,normalize='index')*100).round(0).T.to_string())
    print('\nslutläst median och följare/1000 per ämne och format'); print(mog.pivot_table(index='amne',columns='f',values='slut',aggfunc=['median','size']).round(1).to_string())
    # justerat för ämne: vikta varje format till samma ämnesmix
    w=mog[mog.f<'4'].amne.value_counts(normalize=True)
    for k in ('slut','vis'): print('ämnesjusterat',k,{f:round(sum(w[x]*g[g.amne==x][k].median() for x in w.index if (g.amne==x).any())/sum(w[x] for x in w.index if (g.amne==x).any()),1) for f,g in mog[mog.f<'4'].groupby('f')})
    print('\nröda rutor per månadshalva'); r=mog[mog.f=='1 röda'].copy(); r['per']=r.datum.str[:7]+r.datum.str[8:].astype(int).map(lambda d:'a' if d<16 else 'b'); print(r.groupby('per').apply(rad).round(2)[['n','per_dag','med','slut_med','fol1000','kom1000','nya','topp1000']].to_string())
    print('\ntäthet (poster på 24 h)'); mog=mog.copy(); mog['tb']=pd.cut(mog.tat,[0,2,3,4,20],labels=['1-2','3','4','5+']); print(mog.groupby(['f','tb'],observed=True).apply(rad).round(2)[['n','med','slut_med','fol1000','nya']].to_string())
    R=np.random.default_rng(1)
    for a_,b_ in (('1 röda','2 anteckn'),('2 anteckn','3 nya'),('1 röda','3 nya')):
        A,B=mog[mog.f==a_],mog[mog.f==b_]
        for namn,fn in (('slutläst',lambda g:g.slut.median()),('följ/1000',lambda g:1000*g.fol.sum()/g.vis.sum()),('komm/1000',lambda g:1000*g.kommentarer.sum()/g.vis.sum()),('deln/1000',lambda g:1000*g.delningar.sum()/g.vis.sum()),('visn median',lambda g:g.vis.median())):
            q=[fn(B.sample(len(B),replace=True,random_state=int(R.integers(1e9))))-fn(A.sample(len(A),replace=True,random_state=int(R.integers(1e9)))) for _ in range(600)]; print(a_,'->',b_,namn,'%.2f -> %.2f'%(fn(A),fn(B)),'95%%: %.2f till %.2f'%tuple(np.percentile(q,[2.5,97.5])))
    print('\ntoppar'); print(mog.sort_values('vis',ascending=False).head(14)[['datum','f','amne','vis','slut','fol','captionstart']].to_string())
    print('\nflest följare'); print(mog.sort_values('fol',ascending=False).head(10)[['datum','f','amne','vis','slut','fol','captionstart']].to_string())
