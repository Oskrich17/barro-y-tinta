# Calcula cuándo empieza cada frase y escribe tiempos.js. python tiempos.py VOCES
import re,sys,json,soundfile as sf
O=sys.argv[1];F={l.split(' | ')[0]:l.split(' | ')[1] for l in open('fuentes.md').read().split('\n')[2:] if l.count(' | ')==3 and l[:5]!='Clave'}
C={'R14': 'De la Rasilla et al. 2014', 'C14': 'Equipo de El Sidrón 2014', 'R06': 'Rosas et al. 2006', 'L11': 'Lalueza-Fox et al. 2011', 'V11': 'Vigilant y Langergraber 2011', 'S22': 'Skov et al. 2022', 'R15': 'Ríos et al. 2015', 'R19': 'Ríos et al. 2019', 'N26': 'Bossoms Mesa et al. 2026', 'D13': 'Dean et al. 2013', 'E13': 'Estalrrich y Rosas 2013', 'H12': 'Hardy et al. 2012', 'K16': 'Hardy et al., Antiquity', 'W17': 'Weyrich et al. 2017', 'H22': 'Haas et al. 2022', 'E17': 'Estalrrich et al. 2017', 'G07': 'Lalueza-Fox et al. 2007', 'G25': 'Cosnefroy et al. 2025'};assert set(C)==set(F),set(F)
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
