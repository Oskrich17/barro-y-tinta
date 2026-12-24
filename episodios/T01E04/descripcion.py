# Genera descripcion.txt (descripción de YouTube) a partir de tiempos.js y fuentes.md
import re,json
j=open('tiempos.js').read();P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',j)[1]);T=json.loads(re.search(r'TIT=(\[.*?\]),DUR',j)[1])
c=[]
for i,t in enumerate(T,1):
    s=0 if i==1 else int(P[f'{i:02d}_01']['t']-2);c.append(f'{s//60:02d}:{s%60:02d} {t}')
F=[l.split(' | ') for l in open('fuentes.md') if l.count(' | ')==3 and not l.startswith('Clave')]
o=f'''En una cueva de Asturias aparecieron los huesos de al menos trece neandertales, con cortes de cuchillo de piedra y golpes para sacar el tuétano. ¿Quién se los comió? ¿Y por qué? Contamos qué demuestran los huesos de El Sidrón, qué se discute sobre la «familia», las plantas medicinales y el pelo rojo, y lo que nadie puede responder todavía.

Aviso: se habla de canibalismo y de restos humanos, también infantiles. No hay imágenes explícitas.

CAPÍTULOS
{chr(10).join(c)}

CÓMO LEER LAS MARCAS DE LA PANTALLA
Hecho: respaldado por pruebas publicadas. Interpretación: lectura razonada de los investigadores. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.

FUENTES
{chr(10).join('· '+l[1].strip()+'. '+l[3].strip() for l in F)}

De algunos artículos solo se ha podido consultar el resumen; el detalle está en la lista de fuentes del guion.

SOBRE ESTE VÍDEO
La voz es sintética. Las imágenes son ilustraciones y esquemas hechos por ordenador: no hay fotografías ni documentos históricos originales, y las recreaciones están avisadas en pantalla. Guion elaborado con ayuda de inteligencia artificial a partir de las fuentes citadas.
¿Ves un error? Escríbelo en los comentarios con la fuente y lo corregiremos.

CRÉDITOS
Siluetas de animales y plantas: colaboradores de Game Icons (https://game-icons.net), licencia CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/), recoloreadas. Mapas: Natural Earth. Música y efectos: síntesis propia. Voz: Kokoro. Tipografías: Young Serif y Archivo.
'''
# YouTube admite 5.000 bytes: se abrevian algunos títulos
for a,b in [('Investigación interdisciplinar de un grupo neandertal. ',''),('. Possible Further Evidence of Low Genetic Diversity in the El Sidrón Neandertal Group',''),('https://cambridge.org/core/journals/antiquity/article/doctors-chefs-or-hominin-animals-nonedible-plants-and-neanderthals/ADD79149945D2C7ACB38B7F1A8528269','Cambridge University Press'),(' Evidence for food, cooking, and medicinal plants entrapped in dental calculus',''),(' with a probable familial basis',''),(', a model moss species',''),(' in the Late Pleistocene of Northern Europe reveals Neandertals were targeted prey',''),(' of a late Neandertal sample',''),('Hecho: respaldado por pruebas publicadas. Interpretación: lectura razonada de los investigadores. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.','Hecho: con pruebas publicadas. Interpretación: lectura razonada. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.')]:
    assert a in o,a;o=o.replace(a,b)
o=o.replace('FUENTES\n','FUENTES (algunos títulos, abreviados)\n')
assert len(o.encode())<4950,len(o.encode())
open('descripcion.txt','w').write(o);print(len(o),'<' in o)
