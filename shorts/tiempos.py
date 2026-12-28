# Tiempos de los shorts a partir de la voz. python tiempos.py VOCES
import re,sys,json,soundfile as sf
C={'AL23':'Martínez-Sevilla et al. 2023','P26':'Portero et al. 2026','GI24':'Gilligan et al. 2024','C2':'Cartailhac 1902','C4':'Cartailhac 1904','LY':'López Yepes','R97':'Ripoll Perelló 1997','MZ':'Museo de Altamira','H18':'Hoffmann et al. 2018','W20':'White et al. 2020','O26':'Oktaviana et al. 2026','B26':'Bossoms Mesa et al. 2026','L25':'Linscott et al. 2025','D99':'Duarte et al. 1999','T99':'Tattersall y Schwartz 1999','F15':'Fu et al. 2015','H20':'Haws et al. 2020','F06':'Finlayson et al. 2006','Z06':'Zilhão y Pettitt 2006','Z17':'Zilhão et al. 2017','W13':'Wood et al. 2013','R14':'De la Rasilla et al. 2014','R15':'Ríos et al. 2015','R06':'Rosas et al. 2006','L11':'Lalueza-Fox et al. 2011','G25':'Cosnefroy et al. 2025','T13':'Toro-Moyano et al. 2013','H25':'Huguet et al. 2025','G24':'Gibert et al. 2024','N25':'Equipo de Atapuerca, 2025','S12':'Saladié et al. 2012','C10':'Carbonell et al. 2010','R19':'Rodríguez et al. 2019','A24':'Arsuaga et al. 2024','B21':'Bermúdez de Castro et al. 2021','A14':'Arsuaga et al. 2014','C06':'Carbonell y Mosquera 2006','S15':'Sala et al. 2015','E18':'Egeland et al. 2018'}
R={};s=0
for l in open('guion.md'):
    if l.startswith('## '): s+=1;i=0;t=.25;R[s]={'P':{}}
    m=re.match(r'- (.*) \{(\w)((?: \w+)*)\}',l)
    if m:
        i+=1;q=f'{s:02d}_{i:02d}';d=sf.info(f'{sys.argv[1]}/{q}.wav').duration
        R[s]['P'][q]=dict(t=round(t,2),d=round(d,2),c=m[2],f=[C[x] for x in m[3].split()],x=m[1]);t+=d+.32;R[s]['D']=round(t+1.9,2)
open('tiempos.js','w').write('const TS='+json.dumps(R,ensure_ascii=False)+';\n');print({k:v['D'] for k,v in R.items()})
