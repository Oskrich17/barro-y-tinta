# Genera la página de lectura a partir de guion.md y fuentes.md
import re,html,sys
e=html.escape
F=[[c.strip() for c in l.split(' | ')] for l in open('fuentes.md').read().replace(' |\n',' | \n').split('\n')[2:] if l.count(' | ')>2]
K={'H':('h','Hecho'),'I':('i','Interpretación'),'P':('p','Hipótesis'),'L':('l','Leyenda'),'N':('n','')}
t=open('guion.md').read();parts=t.split('\n## ')
claves={f[0] for f in F};W=0;body=nav=''
for n,s in enumerate(parts[1:],1):
    ls=s.strip().split('\n');ti=ls[0].split('. ',1)[1];img=ls[1].removeprefix('Imagen: ');img=img[0].upper()+img[1:]
    m=W/150;out=''
    for l in ls[2:]:
        x=re.fullmatch(r'- (.*) \{(\w)((?: \w+)*)\}',l);assert x,l
        txt,k,r=x[1],x[2],x[3].split();assert k in K and set(r)<=claves,l
        assert k in 'NL' or r or k=='I',l
        W+=len(txt.split());c,lab=K[k]
        out+=f'<p class="{c}">{e(txt)}'+(f' <small>{lab}'+''.join(f' <a href="#f-{q}">{q}</a>' for q in r)+'</small>' if lab else '')+'</p>\n'
    body+=f'<section id="s{n}"><header><h2>{e(ti)}</h2><span>Minuto {int(m)}:{int(m%1*60):02d}</span></header><div class="t">{out}</div><aside><b>En pantalla</b> {e(img)}</aside></section>\n'
    nav+=f'<a href="#s{n}">{e(ti)}</a>'
mins=round(W/150)
sh=open('../../shorts/guion.md').read().split('\n## 6. ')[1].split('\n## ')[0].strip().split('\n');SW=0;so=''
for l in sh[1:]:
    x=re.fullmatch(r'- (.*) \{(\w)((?: \w+)*)\}',l);assert x,l
    q=x[3].split();assert set(q)<=claves,l;SW+=len(x[1].split());c,lab=K[x[2]]
    so+=f'<p class="{c}">{e(x[1])}'+(f' <small>{lab}'+''.join(f' <a href="#f-{k}">{k}</a>' for k in q)+'</small>' if lab else '')+'</p>\n'
short=f'<section id="short"><header><h2>El short: {e(sh[0])}</h2><span>Vertical, unos {round(SW/2.5)} segundos</span></header><div class="t">{so}</div><aside><b>En pantalla</b> La tumba en silueta y teñida de rojo, la concha, el cuerpo del niño dividido entre barbilla y piernas, y las dos opiniones enfrentadas.</aside></section>'
nav+='<a href="#short">El short</a>'
src=''.join(f'<li id="f-{f[0]}"><b>{f[0]}</b><div>{e(f[1])}<br><i>{e(f[2])}</i>'+(f' <a href="{e(f[3])}">Abrir la fuente</a>' if len(f)>3 and f[3] else '')+'</div></li>' for f in F if len(f)>3)
B=[('Lo firme','Hace unos 28.000 años, en Portugal, enterraron a un niño teñido de rojo y con una concha.','Duarte y otros, 1999; Linscott y otros, 2025'),('Bien razonado','Que los humanos modernos llegaran hace unos 42.000 años. Hay herramientas, no esqueletos.','Marín-Arroyo y otros, 2018; Haws y otros, 2020'),('En discusión','Que el cuerpo del niño conserve rasgos heredados de los neandertales.','A favor, Duarte y otros, 1999; en contra, Tattersall y Schwartz, 1999')]
bars='<div class="c">'+''.join(f'<div><h3>{a}</h3><p>{b}</p><span>{c}</span></div>' for a,b,c in B)+'</div>'
open('pagina.html','w').write(f'''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Guion del sexto episodio</title>
<meta name="claude:search" content="Guion completo del sexto episodio de Barro y Tinta y de su short, sobre los primeros humanos modernos de la península y el niño del Lapedo: narración por escenas, imagen prevista, grado de certeza de cada frase y fuentes. Página de lectura en azul tinta, barro y engobe.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Archivo:wght@400;600;800&display=swap"><style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0d1836);--ink:light-dark(#12235a,#fff);--soft:light-dark(#ffe8da,#1b2b5e);--a:light-dark(#b93f18,#ff9a78);--mut:light-dark(#4b5779,#c3cbe4)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:16px}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Archivo,system-ui,sans-serif;overflow-x:clip}}
h1,h2{{font-family:"Young Serif",Georgia,serif;font-weight:400;line-height:1.08;margin:0;text-wrap:balance}}h1{{font-size:clamp(34px,6vw,52px)}}h2{{font-size:clamp(25px,3.6vw,34px)}}
.w{{max-width:1120px;margin:auto;padding:0 20px}}.top{{background:#d9552b;color:#fff;padding:44px 0 36px}}.top p{{max-width:62ch;margin:14px 0 0;font-size:18px;font-weight:600}}
.g{{background:#12235a;color:#fff;padding:30px 0 34px}}.g h2{{font-size:24px;margin-bottom:18px}}.r{{display:grid;grid-template-columns:250px minmax(0,1fr) 230px;gap:14px;align-items:center;padding:8px 0}}.r span{{font-size:15px}}
.c{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px 36px}}.c h3{{font:400 23px "Young Serif",Georgia,serif;margin:0 0 6px}}.c p{{margin:0 0 8px}}.c span{{font-size:15px;color:#ffe8da}}@media(max-width:800px){{.c{{grid-template-columns:minmax(0,1fr)}}}}
.key{{background:var(--soft);padding:26px 0}}.key div{{display:flex;flex-wrap:wrap;gap:8px 28px}}.key p{{margin:0 0 12px;max-width:68ch}}
nav{{display:flex;flex-wrap:wrap;gap:4px 20px;padding-block:22px}}nav a{{padding:6px 0;color:var(--ink)}}
section{{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:14px 44px;padding:34px 0;border-top:2px solid var(--ink)}}section header{{grid-column:1/-1;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 20px}}header span{{color:var(--mut)}}
.t p{{margin:0 0 14px;max-width:64ch}}small{{font-size:14px;color:var(--mut);white-space:nowrap}}a{{color:var(--a)}}aside{{background:var(--soft);padding:18px;align-self:start;font-size:16px}}aside b{{display:block}}
.k{{padding:0 0 1px;border-bottom:3px solid}}.k.h{{border-color:#d9552b}}.k.i{{border-bottom:2px solid}}.k.p{{border-bottom-style:dashed}}.k.l{{border-bottom-style:dotted}}
ul{{list-style:none;padding:0;margin:20px 0 50px}}li{{display:grid;grid-template-columns:60px minmax(0,1fr);gap:12px;padding:12px 0}}li i{{color:var(--mut)}}.src{{border-top:2px solid var(--ink);padding-top:34px}}
@media(max-width:800px){{section{{grid-template-columns:minmax(0,1fr)}}.r{{grid-template-columns:minmax(0,1fr);gap:4px;padding:10px 0}}.ax{{margin-inline:0}}}}
</style></head><body>
<div class="top"><div class="w"><h1>Los primeros como nosotros</h1><p>Un niño enterrado en Portugal, herramientas sin dueño y un ADN que se perdió. Guion del sexto episodio: {W} palabras, unos {mins} minutos. Al final está el de su short: {SW} palabras, unos {round(SW/2.5)} segundos.</p></div></div>
<div class="g"><div class="w"><h2>La idea central: conocemos a los primeros por sus herramientas, no por sus huesos</h2>{bars}</div></div>
<div class="key"><div class="w" style="display:block"><p>Cada frase lleva su grado de certeza y la clave de su fuente. Las frases sin etiqueta son de enlace o de estilo.</p><div><span class="k h">Hecho</span><span class="k i">Interpretación</span><span class="k p">Hipótesis</span><span class="k l">Leyenda</span></div></div></div>
<main class="w"><nav>{nav}</nav>{body}{short}<div class="src"><h2>Fuentes y qué he leído de cada una</h2><ul>{src}</ul></div></main></body></html>''')
print(W,mins,SW)
