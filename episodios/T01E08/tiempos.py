# Calcula cuándo empieza cada frase y escribe tiempos.js. python tiempos.py VOCES
import re,sys,json,soundfile as sf
O=sys.argv[1];F={l.split(' | ')[0]:l.split(' | ')[1] for l in open('fuentes.md').read().split('\n')[2:] if l.count(' | ')==3 and l[:5]!='Clave'}
C={'C2': 'Cartailhac, 1902', 'C4': 'Cartailhac, 1904', 'LY': 'López Yepes', 'R97': 'Ripoll Perelló, 1997', 'MG4': 'Moro Abadía y González Morales, 2004', 'MO13': 'Moro Abadía, 2013', 'M1': 'Museo de Altamira', 'M2': 'Museo de Altamira', 'M3': 'Museo de Altamira', 'M4': 'Museo de Altamira', 'MZ': 'Museo de Altamira', 'V01': 'Valladas et al. 2001', 'G13': 'García-Diez et al. 2013', 'S25': 'Shao et al. 2025', 'SA24': 'Sáez et al. 2024'};assert set(C)==set(F),set(F)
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
