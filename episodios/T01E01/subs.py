# Subtítulos con el texto del guion y cifras legibles
import re,json
P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',open('tiempos.js').read())[1])
C=[('mil novecientos ochenta y tres','1983'),('mil novecientos noventa y cuatro','1994'),('dos mil trece','2013'),('dos mil veinticuatro','2024'),('dos mil veintiséis','2026'),('dos mil veintidós','2022'),('dos mil veinte','2020'),('un millón setecientos setenta mil','1.770.000'),('un millón setecientos treinta mil','1.730.000'),('un millón cuatrocientos mil','1.400.000'),('Un millón doscientos ochenta mil','1.280.000'),('un millón doscientos ochenta mil','1.280.000'),('un millón doscientos mil','1.200.000'),('un millón trescientos mil','1.300.000'),('un millón ochocientos mil','1.800.000'),('un millón cien mil','1.100.000'),('ochocientos mil','800.000'),('novecientos mil','900.000'),('mil novecientos noventa','1990'),('años noventa','años 90'),('setenta mil','70.000'),('ciento diez','110'),('sesenta y cinco','65'),('Sesenta y cinco','65'),('carbono catorce','carbono 14'),('Fuente Nueva tres','Fuente Nueva 3')]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
def corta(s):
    if len(s)<=84: return [s]
    m=[i.end() for i in re.finditer(r'[,;:] |\s(?=(?:y|que|de|en|para|con|como|o) )',s)] or [i.end() for i in re.finditer(' ',s)];c=min(m,key=lambda i:abs(i-len(s)/2));return corta(s[:c].strip())+corta(s[c:].strip())
def dos(s):
    if len(s)<=42: return s
    c=min([i.start() for i in re.finditer(' ',s)],key=lambda i:abs(i-len(s)/2));return s[:c]+'\n'+s[c+1:]
n=1
with open('T01E01.srt','w') as o:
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
