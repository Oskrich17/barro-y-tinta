# Título y descripción de cada short, con las fuentes tomadas del episodio de origen. python metadatos.py
import re,json
V={1:('¿Quién llegó primero a la península? #Shorts','T01E01','7rYRduHTZEo','Un diente de leche en Orce y una cara en Atapuerca. Sus fechas se pisan, y por eso nadie puede asegurar cuál es más antiguo.'),2:('¿Por qué se los comieron? Atapuerca, hace 850.000 años #Shorts','T01E02','rdhWJLPVPXw','Los cortes de una vértebra de Gran Dolina y dos hipótesis enfrentadas.'),3:('29 personas en el fondo de un pozo: ¿quién las echó? #Shorts','T01E03','HsiLpKFLkx0','La Sima de los Huesos, en Atapuerca: lo que se sabe y lo que todavía se discute.'),4:('¿Quién se comió a estos 13 neandertales? #Shorts','T01E04','WFKDn-VvYFQ','Los huesos de El Sidrón, en Asturias, tienen cortes y golpes de manos humanas. Quién lo hizo, y por qué, sigue sin respuesta segura.'),5:('¿Dónde vivió el último neandertal? #Shorts','T01E05','I1DMuXk1Nag','Unos carbones de Gibraltar, tres trampas y una pregunta que sigue abierta.')}
G=open('guion.md').read().split('\n## ')[1:];o={}
for n,(t,e,v,d) in V.items():
    ks=[];[ks.append(k) for m in re.findall(r'\{\w((?: \w+)*)\}',G[n-1]) for k in m.split() if k not in ks]
    F={l.split(' | ')[0]:l.split(' | ') for l in open(f'../episodios/{e}/fuentes.md') if l.count(' | ')>=2}
    f='\n'.join(f'- {F[k][1]}. {F[k][3].strip() if len(F[k])>3 else ""}'.strip() for k in ks)
    o[n]=dict(titulo=t,descripcion=f'{d}\n\nVídeo completo: https://www.youtube.com/watch?v={v}\n\nFuentes:\n{f}\n\nVoz sintética. Guion elaborado con ayuda de inteligencia artificial a partir de estas fuentes. Dibujos y esquemas propios: no son copias de los fósiles.\nSiluetas: Game Icons (game-icons.net), CC BY 3.0.')
    assert len(t)<=100 and len(o[n]['descripcion'])<4900
for n in V: json.dump(dict(snippet=dict(title=o[n]['titulo'],description=o[n]['descripcion'],tags=['historia de España',{4:'El Sidrón',5:'Gibraltar'}.get(n,'Atapuerca'),'prehistoria','evolución humana','arqueología'],categoryId='27',defaultLanguage='es',defaultAudioLanguage='es'),status=dict(privacyStatus='private',selfDeclaredMadeForKids=False,embeddable=True,license='youtube')),open(f'youtube{n}.json','w'),ensure_ascii=False,indent=1)
json.dump(o,open('metadatos.json','w'),ensure_ascii=False,indent=1);print(o[3]['descripcion'])
