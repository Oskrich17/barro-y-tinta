# Genera descripcion.txt (descripción de YouTube) a partir de tiempos.js y fuentes.md
import re,json
j=open('tiempos.js').read();P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',j)[1]);T=json.loads(re.search(r'TIT=(\[.*?\]),DUR',j)[1])
c=[]
for i,t in enumerate(T,1):
    s=0 if i==1 else int(P[f'{i:02d}_01']['t']-2);c.append(f'{s//60:02d}:{s%60:02d} {t}')
F=[l.split(' | ') for l in open('fuentes.md') if l.count(' | ')==3 and not l.startswith(('Clave','---'))]
o=f'''El trigo no es de aquí: alguien lo trajo desde la otra punta del Mediterráneo. Quién fue, cómo llegó y qué pasó con la gente que ya vivía en la península, contado con un grano quemado de La Draga, una canoa de un solo tronco, el ADN de una mujer de Cova Bonica y las sandalias de Albuñol. También lo que sigue sin saberse.

CAPÍTULOS
{chr(10).join(c)}

CÓMO LEER LAS MARCAS DE LA PANTALLA
Hecho: respaldado por pruebas publicadas. Interpretación: lectura razonada de los investigadores. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.

FUENTES
{chr(10).join('· '+l[1].strip()+'. '+l[3].strip() for l in F)}

De algunos trabajos solo se ha consultado el resumen o una parte. Algunos títulos van sin subtítulo.

SOBRE ESTE VÍDEO
La voz es sintética. Las imágenes son ilustraciones y esquemas hechos por ordenador: no hay fotografías ni documentos históricos originales, y las recreaciones están avisadas en pantalla. Guion elaborado con ayuda de inteligencia artificial a partir de las fuentes citadas.
¿Ves un error? Escríbelo en los comentarios con la fuente y lo corregiremos.

CRÉDITOS
Siluetas de animales y plantas: colaboradores de Game Icons (https://game-icons.net), licencia CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/), recoloreadas. Mapas: Natural Earth. Música y efectos: síntesis propia. Voz: Kokoro. Tipografías: Young Serif y Archivo.
'''
# YouTube admite 5.000 bytes: se abrevian algunos títulos
for a,b in [(': Origins, diffusion, and impact', ''), (': Hunter-gatherer and farmer plant-based technology in Cueva de los Murciélagos (Albuñol)', ''), (' through Approximate Bayesian Computation and Neolithic projectile tools', ''), (': The settlement of La Marmotta (Anguillara Sabazia, Lazio, Italy)', ''), (' illustrate the impact of prehistoric migrations at the far end of Eurasia', ''), (': The spread of Neolithic harvesting technologies in the Mediterranean', ''), (' (Almería, Spain) from the organic residue analysis in pottery', ''), (' (Albuñol, Granada) revealed through combined chemical and morphological analysis', ''), (' suggests relatively reduced health for early European farmers', ''),('Hecho: respaldado por pruebas publicadas. Interpretación: lectura razonada de los investigadores. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.','Hecho: con pruebas publicadas. Interpretación: lectura razonada. Hipótesis: posible, sin confirmar. Leyenda: idea popular sin pruebas.')]:
    assert a in o,a;o=o.replace(a,b)
assert len(o.encode())<4950,len(o.encode())
open('descripcion.txt','w').write(o);print(len(o),'<' in o)
