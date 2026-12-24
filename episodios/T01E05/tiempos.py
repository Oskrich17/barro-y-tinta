# Calcula cuándo empieza cada frase y escribe tiempos.js. python tiempos.py VOCES
import re,sys,json,soundfile as sf
O=sys.argv[1];F={l.split(' | ')[0]:l.split(' | ')[1] for l in open('fuentes.md').read().split('\n')[2:] if l.count(' | ')==3 and l[:5]!='Clave'}
C={'F06': 'Finlayson et al. 2006', 'Z06': 'Zilhão y Pettitt 2006', 'Z17': 'Zilhão et al. 2017', 'W13': 'Wood et al. 2013', 'H14': 'Higham et al. 2014', 'G14': 'Rodríguez-Vidal et al. 2014', 'A12': 'Finlayson et al. 2012', 'P14': 'Blasco et al. 2014', 'S08': 'Stringer et al. 2008', 'C13': 'Blain et al. 2013', 'M19': 'Museo de Historia Natural 2019', 'B19': 'Bokelmann et al. 2019', 'T24': 'Slimak et al. 2024', 'J19': 'Cortés-Sánchez et al. 2019', 'L20': 'Haws et al. 2020', 'D26': 'Fotiadou et al. 2026', 'N26': 'Bossoms Mesa et al. 2026'};assert set(C)==set(F),set(F)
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
