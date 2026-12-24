# Narración: una pista por frase del guion. Uso: python voz.py MODELOS SALIDA turno total
import re,sys,glob,os,sherpa_onnx as so,soundfile as sf,numpy as np
M,O,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);os.makedirs(O,exist_ok=True)
d=os.path.dirname(glob.glob(M+'/kokoro*/**/model.onnx',recursive=True)[0])
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx',voices=d+'/voices.bin',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data',lang='es'),num_threads=1),max_num_sentences=1))
s=i=0;L=[]
for l in open('guion.md'):
    if l.startswith('## '): s+=1;i=0
    m=re.match(r'- (.*) \{',l)
    if m: i+=1;L.append((f'{s:02d}_{i:02d}',m[1]))
for j,(q,x) in enumerate(L):
    f=f'{O}/{q}.wav'
    if j%n!=k: continue
    h=f'{O}/{q}.txt'
    if os.path.exists(f) and os.path.exists(h) and open(h).read()==x: continue
    a=t.generate(x,sid=29,speed=.95);sf.write(f,np.array(a.samples),a.sample_rate);open(h,'w').write(x)
