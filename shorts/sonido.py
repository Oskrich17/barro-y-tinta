# Voz, música y golpes de cada short. python sonido.py N VOCES salida.wav  (reutiliza los instrumentos del T01E03)
import numpy as np,soundfile as sf,json,re,sys
n_,O,SAL=sys.argv[1:];D=json.loads(open('tiempos.js').read()[len('const TS='):].rstrip(';\n'))[n_];P,T=D['P'],D['D']
R=44100;n=int(R*T);rng=np.random.default_rng(int(n_));mus=np.zeros((n,2),'f4');fx=np.zeros((n,2),'f4');voz=np.zeros(n,'f4')
c=open('../episodios/T01E03/sonido.py').read();exec(c[c.index('def put('):c.index('# acordes')])
L=[[38,50,57,62,65],[34,46,53,58,62],[36,48,55,60,64],[33,45,52,57,61]];t=.05;k=0;bt=60/84
fin=list(P)[-1]
while t<T-1.6:
    c=L[(k//16)%4];b=k%8
    if k%8==0: put(mus,t,cuerda(c[0],4),0,.75)
    if rng.random()<(.95 if b%2==0 else .62): put(mus,t,cuerda(c[[1,2,3,4,3,2,4,3][(b+3*(k//8%3))%8]],2.6),[-.38,.33][k%2],.34)
    if b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.1)
    t+=bt/2;k+=1
put(fx,.02,golpe(55,1.2),0,.9)
for q in list(P)[1:]: put(fx,P[q]['t']-.2,soplo(.5),0,.35);put(fx,P[q]['t']-.02,golpe(62,.8),0,.5)
put(fx,P[fin]['t']+.05,cuerda(38,4),0,.7);put(fx,P[fin]['t']+.1,cuerda(57,4),.2,.4)
for q in P:
    x,sr=sf.read(f'{O}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.76*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.4*(1-.45*np.clip(env,0,1))[:,None];o=mus+fx+voz[:,None]
f=np.ones(n);m=int(1.2*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(SAL,o/np.abs(o).max()*.85,R)
