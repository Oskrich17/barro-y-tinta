# Frases con nombres que la voz lee mal: se sintetizan con otra grafía. python pron.py MODELOS VOCES
import re,sys,glob,os,sherpa_onnx as so,soundfile as sf,numpy as np
M,O=sys.argv[1:3];R=[('Émile Cartailhac','Emil Cartayac'),('Cartailhac','Cartayac'),('Édouard Harlé','Eduar Arlé'),('Harlé','Arlé'),('Édouard Piette','Eduar Piet'),('Paul Ratier','Pol Ratié'),('Ratier','Ratié'),('Henri Breuil','Anrí Bróil'),('Breuil','Bróil'),('La Mouthe','La Mut')]
d=os.path.dirname(glob.glob(M+'/kokoro*/**/model.onnx',recursive=True)[0])
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx',voices=d+'/voices.bin',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data',lang='es'),num_threads=2),max_num_sentences=1))
for h in glob.glob(O+'/*.txt'):
    x=y=open(h).read()
    for a,b in R: y=y.replace(a,b)
    if x!=y: a=t.generate(y,sid=29,speed=.95);sf.write(h[:-3]+'wav',np.array(a.samples),a.sample_rate);print(h[-9:],y)
