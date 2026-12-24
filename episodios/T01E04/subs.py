# Subtítulos con el texto del guion y cifras legibles
import re,json
P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',open('tiempos.js').read())[1])
C=[('año dos mil,', 'año 2000,'), ('mil novecientos noventa y cuatro', '1994'), ('mil novecientos treinta y ocho', '1938'), ('dos mil veinticinco', '2025'), ('dos mil veintiséis', '2026'), ('dos mil veintidós', '2022'), ('dos mil diecinueve', '2019'), ('dos mil dieciocho', '2.018'), ('dos mil diecisiete', '2017'), ('dos mil doce', '2012'), ('dos mil once', '2011'), ('dos mil siete', '2007'), ('dos mil seis', '2006'), ('dos mil cuatrocientos', '2.400'), ('cuarenta y nueve mil', '49.000'), ('treinta y ocho mil', '38.000'), ('cincuenta mil', '50.000'), ('once mil', '11.000'), ('nueve mil', '9.000'), ('cuarenta mil', '40.000'), ('Doscientos diez', '210'), ('noventa y cinco por ciento', '95 %'), ('uno por ciento', '1 %')]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
def corta(s):
    if len(s)<=84: return [s]
    m=[i.end() for i in re.finditer(r'[,;:] |\s(?=(?:y|que|de|en|para|con|como|o) )',s)] or [i.end() for i in re.finditer(' ',s)];c=min(m,key=lambda i:abs(i-len(s)/2));return corta(s[:c].strip())+corta(s[c:].strip())
def dos(s):
    if len(s)<=42: return s
    c=min([i.start() for i in re.finditer(' ',s)],key=lambda i:abs(i-len(s)/2));return s[:c]+'\n'+s[c+1:]
n=1
with open('T01E04.srt','w') as o:
    for v in P.values():
        x=v['x']
        L=[y for z in re.split(r'(?<=[.?!]) ',x) for y in corta(z)];G=[]
        for l in L:
            if G and len(G[-1])+len(l)<62: G[-1]+=' '+l
            else: G.append(l)
        N=sum(map(len,G));t=v['t']
        for l in G:
            e=t+v['d']*len(l)/N
            for a,b in C: l=l.replace(a,b)
            o.write(f'{n}\n{f(t)} --> {f(e-.03)}\n{dos(l)}\n\n');n+=1;t=e
print(n-1)
