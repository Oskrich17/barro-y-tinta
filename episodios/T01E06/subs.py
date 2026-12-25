# Subtítulos con el texto del guion y cifras legibles
import re,json
P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',open('tiempos.js').read())[1])
C=[('mil novecientos noventa y ocho', '1998'), ('dos mil veinticinco', '2025'), ('dos mil veintiuno', '2021'), ('dos mil quince', '2015'), ('En dos mil veinte,', 'En 2020,'), ('cuarenta y un mil y treinta y ocho mil', '41.000 y 38.000'), ('veintisiete mil ochocientos y veintiocho mil quinientos', '27.800 y 28.500'), ('mil quinientos', '1.500'), ('cuarenta y cinco mil', '45.000'), ('cuarenta y dos mil', '42.000'), ('treinta y siete mil', '37.000'), ('treinta y cinco mil', '35.000'), ('veintiocho mil', '28.000'), ('veintiséis mil', '26.000'), ('veintitrés mil', '23.000'), ('catorce mil', '14.000'), ('Catorce mil', '14.000'), ('Doce mil', '12.000'), ('cuarenta mil', '40.000'), ('cinco mil', '5.000'), ('menos de mil', 'menos de 1.000'), ('veinticinco años', '25 años'), ('cuatro o cinco años', '4 o 5 años'), ('Entre un seis y un nueve por ciento', 'Entre un 6 y un 9 %'), ('doscientas generaciones', '200 generaciones'), ('más de cien conchas', 'más de 100 conchas')]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000)
def corta(s):
    if len(s)<=84: return [s]
    m=[i.end() for i in re.finditer(r'[,;:] |\s(?=(?:y|que|de|en|para|con|como|o) )',s)] or [i.end() for i in re.finditer(' ',s)];c=min(m,key=lambda i:abs(i-len(s)/2));return corta(s[:c].strip())+corta(s[c:].strip())
def dos(s):
    if len(s)<=42: return s
    c=min([i.start() for i in re.finditer(' ',s)],key=lambda i:abs(i-len(s)/2));return s[:c]+'\n'+s[c+1:]
n=1
with open('T01E06.srt','w') as o:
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
