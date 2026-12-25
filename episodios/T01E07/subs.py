# Subtítulos con el texto del guion y cifras legibles
import re,json
P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',open('tiempos.js').read())[1])
C=[('dos mil veintiséis', '2026'), ('dos mil veintiuno', '2021'), ('dos mil dieciocho', '2018'), ('dos mil doce', '2012'), ('catorce mil a sesenta y seis mil', '14.000 a 66.000'), ('cincuenta y seis mil y sesenta mil', '56.000 y 60.000'), ('los sesenta y cinco mil a los cuarenta y cinco mil', 'los 65.000 a los 45.000'), ('sesenta y siete mil ochocientos', '67.800'), ('sesenta y cuatro mil ochocientos', '64.800'), ('sesenta y seis mil', '66.000'), ('sesenta y cuatro mil', '64.000'), ('cuarenta y siete mil', '47.000'), ('cuarenta mil ochocientos', '40.800'), ('treinta y cuatro mil', '34.000'), ('ciento quince mil', '115.000'), ('cincuenta mil', '50.000'), ('treinta mil', '30.000'), ('veinte mil', '20.000'), ('unos tres mil', 'unos 3.000'), ('cuarenta y cuatro', '44'), ('Cuarenta y cuatro', '44'), ('casi treinta costras', 'casi 30 costras'), ('cinco muestras', '5 muestras'), ('cinco centímetros', '5 centímetros'), ('veinticuatro', '24'), ('once cuevas', '11 cuevas'), ('siglo diecinueve', 'siglo XIX'), ('carbono catorce', 'carbono 14')]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
def corta(s):
    if len(s)<=84: return [s]
    m=[i.end() for i in re.finditer(r'[,;:] |\s(?=(?:y|que|de|en|para|con|como|o) )',s)] or [i.end() for i in re.finditer(' ',s)];c=min(m,key=lambda i:abs(i-len(s)/2));return corta(s[:c].strip())+corta(s[c:].strip())
def dos(s):
    if len(s)<=42: return s
    c=min([i.start() for i in re.finditer(' ',s)],key=lambda i:abs(i-len(s)/2));return s[:c]+'\n'+s[c+1:]
n=1
with open('T01E07.srt','w') as o:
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
