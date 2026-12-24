# Texto del guion (no transcripción) repartido según la duración de cada frase
B=[(1.2,5.76,["En 2022, en la sierra de Atapuerca,","apareció parte de una cara."]),(6.55,13.65,["No sabemos cómo se llamaba.","Ni siquiera estamos seguros de su especie.","El equipo que la encontró la llama Pink."]),(14.5,20.45,["Tiene más de un millón de años.","Y la primera pregunta es incómoda:","¿cómo puede alguien saber eso?"]),(25.5,33.48,["El barro también guarda memoria.","Al depositarse, algunos minerales se orientan\ncomo brújulas diminutas.","Y así se quedan."]),(34.1,39.42,["Donde apareció Pink, apuntan al revés que hoy.","El norte magnético estaba invertido."]),(40.2,46.92,["La última gran inversión ocurrió\nhace casi ochocientos mil años.","Así que esa cara es más antigua."]),(48.2,54.4,["Con la fauna y otras mediciones,","el margen queda entre un millón cien mil\ny un millón cuatrocientos mil años."]),(55.4,59.54,["La edad está medida.","Quién era, sigue siendo una hipótesis."])]
f=lambda s:'%02d:%02d:%02d,%03d'%(s//3600,s//60%60,s%60,round(s%1*1000)%1000);n=1
with open('prueba-01.srt','w') as o:
    for a,b,L in B:
        T=sum(map(len,L));t=a
        for l in L: e=t+(b-a)*len(l)/T;o.write(f'{n}\n{f(t)} --> {f(e-.03)}\n{l}\n\n');n+=1;t=e
