# Subtítulos con el texto del guion y cifras legibles
import re,json
P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',open('tiempos.js').read())[1])
C=[('cuarenta yacimientos', '40 yacimientos'), ('mil ochocientos cuarenta y ocho', '1848'), ('mil ochocientos sesenta y cuatro', '1864'), ('mil novecientos noventa y nueve', '1999'), ('mil novecientos veintiséis', '1926'), ('dos mil diecinueve', '2019'), ('dos mil diecisiete', '2017'), ('dos mil veinticuatro', '2024'), ('En dos mil veinte,', 'En 2020,'), ('dos mil trece', '2013'), ('dos mil cinco', '2005'), ('dos mil seiscientos y cinco mil cuatrocientos', '2.600 y 5.400'), ('dos mil seis', '2006'), ('treinta y ocho mil quinientos años a unos treinta mil quinientos', '38.500 años a unos 30.500'), ('cuarenta y un mil y treinta y nueve mil', '41.000 y 39.000'), ('treinta y seis mil y casi treinta y ocho mil', '36.000 y casi 38.000'), ('cincuenta mil y cuarenta y dos mil', '50.000 y 42.000'), ('ciento ochenta y ocho y trescientas diecisiete', '188 y 317'), ('seiscientos cuatro', '604'), ('Treinta y tres tienen', '33 tienen'), ('ciento veinte mil', '120.000'), ('cuarenta y cuatro mil', '44.000'), ('cuarenta y cinco mil', '45.000'), ('treinta y nueve mil', '39.000'), ('treinta y siete mil', '37.000'), ('treinta y tres mil', '33.000'), ('veinticuatro mil', '24.000'), ('veintiocho mil', '28.000'), ('cincuenta mil', '50.000'), ('cuarenta mil', '40.000'), ('Cuarenta mil', '40.000'), ('cinco mil', '5.000'), ('diez mil', '10.000'), ('tres mil', '3.000'), ('ciento tres', '103'), ('veintidós', '22'), ('dos por ciento', '2 %')]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
def corta(s):
    if len(s)<=84: return [s]
    m=[i.end() for i in re.finditer(r'[,;:] |\s(?=(?:y|que|de|en|para|con|como|o) )',s)] or [i.end() for i in re.finditer(' ',s)];c=min(m,key=lambda i:abs(i-len(s)/2));return corta(s[:c].strip())+corta(s[c:].strip())
def dos(s):
    if len(s)<=42: return s
    c=min([i.start() for i in re.finditer(' ',s)],key=lambda i:abs(i-len(s)/2));return s[:c]+'\n'+s[c+1:]
n=1
with open('T01E05.srt','w') as o:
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
