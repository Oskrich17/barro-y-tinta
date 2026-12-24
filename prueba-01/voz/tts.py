import sherpa_onnx as so,soundfile as sf,sys,json,glob,time,numpy as np
S=["En dos mil veintidós, en la sierra de Atapuerca, apareció parte de una cara.",
"No sabemos cómo se llamaba. Ni siquiera estamos seguros de su especie. El equipo que la encontró la llama Pink.",
"Tiene más de un millón de años. Y la primera pregunta es incómoda: ¿cómo puede alguien saber eso?",
"El barro también guarda memoria. Al depositarse, algunos minerales se orientan como brújulas diminutas. Y así se quedan.",
"Donde apareció Pink, apuntan al revés que hoy. El norte magnético estaba invertido.",
"La última gran inversión ocurrió hace unos setecientos setenta mil años. Así que esa cara es más antigua.",
"Con la fauna y otras mediciones, el margen queda entre un millón cien mil y un millón cuatrocientos mil años.",
"La edad está medida. Quién era, sigue siendo una hipótesis."]
v,sid,sp=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])
d=glob.glob('m/*/*%s*'%v)[0]
if 'kokoro' in d: mc=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx',voices=d+'/voices.bin',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data',lang='es'),num_threads=1)
else: mc=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=glob.glob(d+'/*.onnx')[0],tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data'),num_threads=1)
t=so.OfflineTts(so.OfflineTtsConfig(model=mc,max_num_sentences=1));D=[]
for i,s in enumerate(S):
    a=t.generate(s.replace('Pink','Pinc') if 0 else s,sid=sid,speed=sp);x=np.array(a.samples);sf.write(f'out/{v}{sid}_{i}.wav',x,a.sample_rate);D.append(round(len(x)/a.sample_rate,2))
print(v,sid,a.sample_rate,D,round(sum(D),1))
