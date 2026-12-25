# Subtítulos con el texto del guion y cifras legibles
import re,json
P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',open('tiempos.js').read())[1])
C=[('mil novecientos setenta y dos', '1972'), ('ciento setenta y cuatro mil', '174.000'), ('mil novecientos dos', '1902'), ('mil novecientos tres', '1903'), ('mil ochocientos sesenta y ocho', '1868'), ('mil ochocientos setenta y cinco', '1875'), ('mil ochocientos setenta y nueve', '1879'), ('mil ochocientos ochenta y uno', '1881'), ('mil ochocientos ochenta y seis', '1886'), ('mil ochocientos ochenta y ocho', '1888'), ('mil ochocientos noventa y cinco', '1895'), ('mil ochocientos ochenta', '1880'), ('dieciocho mil y dieciséis mil quinientos', '18.000 y 16.500'), ('dos mil veinticinco', '2025'), ('treinta y dos mil', '32.000'), ('veintisiete páginas', '27 páginas'), ('catorce años', '14 años'), ('siglo diecinueve', 'siglo XIX')]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
def corta(s):
    if len(s)<=84: return [s]
    m=[i.end() for i in re.finditer(r'[,;:] |\s(?=(?:y|que|de|en|para|con|como|o) )',s)] or [i.end() for i in re.finditer(' ',s)];c=min(m,key=lambda i:abs(i-len(s)/2));return corta(s[:c].strip())+corta(s[c:].strip())
def dos(s):
    if len(s)<=42: return s
    c=min([i.start() for i in re.finditer(' ',s)],key=lambda i:abs(i-len(s)/2));return s[:c]+'\n'+s[c+1:]
n=1
with open('T01E08.srt','w') as o:
    for v in P.values():
        x=v['x']
        for a,b in C: x=x.replace(a,b)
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
