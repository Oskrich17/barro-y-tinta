# Calcula cuándo empieza cada frase y escribe tiempos.js. python tiempos.py VOCES
import re,sys,json,soundfile as sf
O=sys.argv[1];F={l.split(' | ')[0]:l.split(' | ')[1] for l in open('fuentes.md').read().split('\n')[2:] if l.count(' | ')==3 and l[:5]!='Clave'}
C={'A24': 'Arsuaga et al. 2024', 'B21': 'Bermúdez de Castro et al. 2021', 'S15': 'Sala et al. 2015', 'F22': 'Sala et al. 2022', 'S24': 'Sala et al. 2024', 'O18': 'Sala et al. 2018', 'T17': 'Sala et al. 2017', 'E18': 'Egeland et al. 2018', 'C06': 'Carbonell y Mosquera 2006', 'G09': 'Gracia et al. 2009', 'A14': 'Arsuaga et al. 2014', 'M14': 'Meyer et al. 2014', 'N15': 'Meyer et al. 2015', 'M16': 'Meyer et al. 2016', 'D24': 'Martín-Francés et al. 2024', 'R22': 'Roksandic et al. 2022'};assert set(C)==set(F),set(F)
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
