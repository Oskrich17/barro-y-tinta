# Calcula cuándo empieza cada frase y escribe tiempos.js. python tiempos.py VOCES
import re,sys,json,soundfile as sf
O=sys.argv[1];F={l.split(' | ')[0]:l.split(' | ')[1] for l in open('fuentes.md').read().split('\n')[2:] if l.count(' | ')==3 and l[:5]!='Clave'}
C={'L25': 'Linscott et al. 2025', 'D99': 'Duarte et al. 1999', 'T99': 'Tattersall y Schwartz 1999', 'F15': 'Fu et al. 2015', 'S24': 'Sümer et al. 2025', 'F16': 'Fu et al. 2016', 'M18': 'Marín-Arroyo et al. 2018', 'H20': 'Haws et al. 2020', 'F19': 'Morales et al. 2019', 'G26': 'Gelabert et al. 2026', 'P23': 'Posth et al. 2023', 'V23': 'Villalba-Mouco et al. 2023'};assert set(C)==set(F),set(F)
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
