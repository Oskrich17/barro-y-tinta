# Calcula cuándo empieza cada frase y escribe tiempos.js. python tiempos.py VOCES
import re,sys,json,soundfile as sf
O=sys.argv[1];F={l.split(' | ')[0]:l.split(' | ')[1] for l in open('fuentes.md').read().split('\n')[2:] if l.count(' | ')==3 and l[:5]!='Clave'}
C={'ZE08': 'Zeder, 2008', 'DR24': 'Araus et al. 2024', 'LB14': 'Olalde et al. 2014', 'AL23': 'Martínez-Sevilla et al. 2023', 'CN21': 'Cortell-Nicolau et al. 2021', 'ZI01': 'Zilhão, 2001', 'IS17': 'Isern et al. 2017', 'MM24': 'Gibaja et al. 2024', 'OL15': 'Olalde et al. 2015', 'GV18': 'Valdiosera et al. 2018', 'VM19': 'Villalba-Mouco et al. 2019', 'DH18': 'Berihuete-Azorín et al. 2018', 'MZ20': 'Mazzucco et al. 2020', 'HA26': 'Halpin et al. 2026 (sin revisar)', 'CC23': 'Tarifa-Mateo et al. 2023', 'EV22': 'Evershed et al. 2022', 'TR20': 'Alt et al. 2020', 'AR24': 'Bertin et al. 2024', 'MC22': 'Marciniak et al. 2022'};assert set(C)==set(F),set(F)
t=1.6;s=i=0;P={};ti=[]
for l in open('guion.md'):
    if l.startswith('## '):
        s+=1;i=0;ti.append(l.split('. ',1)[1].strip())
        if s>1: t+=6.2 if s==2 else 2.6
    m=re.match(r'- (.*) \{(\w)((?: \w+)*)\}',l)
    if m:
        i+=1;q=f'{s:02d}_{i:02d}';d=sf.info(f'{O}/{q}.wav').duration
        P[q]=dict(t=round(t,2),d=round(d,2),c=m[2],f=list(dict.fromkeys(C[x] for x in m[3].split())),x=m[1]);t+=d+(.85 if m[1][-1]=='?' or m[2]=='N' else .55)
T=round(t+13,2)
open('tiempos.js','w').write('const P='+json.dumps(P,ensure_ascii=False)+',TIT='+json.dumps(ti,ensure_ascii=False)+f',DUR={T};\n');print(T,T/60)
