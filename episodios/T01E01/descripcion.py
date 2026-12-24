# Genera descripcion.txt (descripción de YouTube) a partir de tiempos.js y fuentes.md
import re,json
j=open('tiempos.js').read();P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',j)[1]);T=json.loads(re.search(r'TIT=(\[.*?\]),DUR',j)[1])
c=[]
for i,t in enumerate(T,1):
    s=0 if i==1 else int(P[f'{i:02d}_01']['t']-2);c.append(f'{s//60:02d}:{s%60:02d} {t}')
F=[l.split(' | ') for l in open('fuentes.md') if l.count(' | ')==3 and not l.startswith('Clave')]
o=f'''Un diente de leche hallado en Orce y una cara hallada en Atapuerca. ¿Quién llegó primero? Contamos qué se sabe de los primeros habitantes de la península ibérica, cómo se sabe y qué sigue en discusión.

CAPÍTULOS
{chr(10).join(c)}

CÓMO LEER LAS MARCAS DE LA PANTALLA
Hecho: respaldado por pruebas publicadas. Interpretación: lectura razonada de los investigadores. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.

FUENTES
{chr(10).join('· '+l[1].strip()+'. '+l[3].strip() for l in F)}

Las notas de prensa de 2026 no son estudios revisados: sus datos son provisionales.

SOBRE ESTE VÍDEO
La voz es sintética. Las imágenes son ilustraciones y esquemas hechos por ordenador: no hay fotografías ni documentos históricos originales, y las recreaciones están avisadas en pantalla. Guion elaborado con ayuda de inteligencia artificial a partir de las fuentes citadas.
¿Ves un error? Escríbelo en los comentarios con la fuente y lo corregiremos.

CRÉDITOS
Siluetas de animales y plantas: colaboradores de Game Icons (https://game-icons.net), licencia CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/), recoloreadas. Mapas: Natural Earth. Música y efectos: síntesis propia. Voz: Kokoro. Tipografías: Young Serif y Archivo.
'''
open('descripcion.txt','w').write(o);print(len(o),'<' in o)
