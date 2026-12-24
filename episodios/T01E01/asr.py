# Transcribe cada frase con Whisper y muestra las que difieren del guion. python asr.py WHISPER VOCES turno total
import sys,glob,re,difflib,unicodedata,sherpa_onnx as so,soundfile as sf
W,O,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
g=lambda p:sorted(glob.glob(W+'/**/'+p,recursive=True))[0]
r=so.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),language='es',num_threads=1)
N=lambda s:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).split()
for f in sorted(glob.glob(O+'/*.wav'))[k::n]:
    x,s=sf.read(f,dtype='float32');st=r.create_stream();st.accept_waveform(s,x);r.decode_stream(st);a=open(f[:-3]+'txt').read();b=st.result.text
    A,B=N(a),N(b);d=[(' '.join(A[i:j]),' '.join(B[p:q])) for o,i,j,p,q in difflib.SequenceMatcher(None,A,B,False).get_opcodes() if o!='equal']
    if d: print(f[-9:-4],d)
