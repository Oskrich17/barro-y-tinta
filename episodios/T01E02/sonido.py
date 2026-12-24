# Música y efectos sintetizados desde cero, más la voz. python sonido.py VOCES salida.wav
import numpy as np,soundfile as sf,json,re,sys
R=44100;j=open('tiempos.js').read();P=json.loads(re.search(r'const P=(\{.*?\}),TIT=',j)[1]);T=float(re.search(r'DUR=([\d.]+)',j)[1]);n=int(R*T);rng=np.random.default_rng(7);mus=np.zeros((n,2),'f4');fx=np.zeros((n,2),'f4');voz=np.zeros(n,'f4')
def put(b,t,x,pan=0,g=1):
    i=int(t*R);m=min(len(x),n-i)
    if m>0 and i>=0: b[i:i+m,0]+=x[:m]*g*np.cos((pan+1)*np.pi/4);b[i:i+m,1]+=x[:m]*g*np.sin((pan+1)*np.pi/4)
def lp(x,fc):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/(1+(f/fc)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
C={}
def cuerda(k,d=3.5):
    if (k,d) in C: return C[k,d]
    f=440*2**((k-69)/12);N=int(R/f);b=np.convolve(rng.uniform(-1,1,2*N),np.ones(5)/5,'same')[:N];m=int(d*R);o=np.empty(m+N);o[:N]=b
    for i in range(N,m+N,N):
        q=o[i-N:i];q=.996*(.5*q+.5*np.roll(q,1));e=min(N,m+N-i);o[i:i+e]=q[:e]
    o=o[:m]*np.exp(-np.arange(m)/R*1.1);o[-2000:]*=np.linspace(1,0,2000);C[k,d]=o;return o
def golpe(f=70,d=.9):
    t=np.arange(int(d*R))/R;return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*28))/28*4))*np.exp(-t*6)+bp(rng.normal(0,1,len(t)),300,2200)*np.exp(-t*45)*.6
def barro(f,d=.5):
    t=np.arange(int(d*R))/R;return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(14+9*i))/(i+1) for i,k in enumerate((1,1.52,2.41)))
def soplo(d,a=300,b=2500):
    m=int(d*R);return bp(rng.normal(0,1,m),a,b)*np.sin(np.linspace(0,np.pi,m))**2
# acordes por ambiente: principal, inquieto, luminoso
AM=dict(a=[[38,50,57,62,65],[34,46,53,58,62],[36,48,55,60,64],[33,45,52,57,61]],b=[[38,50,53,57,62],[37,49,53,58,61],[36,48,51,57,60],[33,45,51,55,61]],c=[[41,53,60,65,69],[36,48,55,60,64],[38,50,57,62,65],[34,46,53,58,62]])
CA={1:'b',2:'a',3:'a',4:'b',5:'a',6:'a',7:'b',8:'c',9:'b',10:'c',11:'a',12:'c'}
ini={s:P[f'{s:02d}_01']['t']-(2.35 if s>1 else 1.6) for s in CA};den={4:.4,9:.25,1:.5}
s=1;t=.2;k=0
while t<T-6:
    while s<12 and t>=ini[s+1]-.05:
        s+=1;t=ini[s];k=0
    bt=60/(64 if s in(4,9) else 72);L=AM[CA[s]];c=L[(k//16)%4];b=k%8
    if k%16==0: put(mus,t,cuerda(c[0],5),0,.7)
    elif k%16==8 and s not in(4,9): put(mus,t,cuerda(c[0]+12,4),0,.35)
    if rng.random()<den.get(s,.62)+(.35 if b%4==0 else 0) and not(s in(4,9) and b%2): put(mus,t+rng.uniform(0,.014),cuerda(c[[1,2,3,4,3,2,4,3][(b+3*(k//8%3))%8]]+(12 if s in(8,10,12) and rng.random()<.22 else 0),2.8),[-.38,.33][k%2],.3+.07*rng.random())
    if s in(2,3,5,6,11) and b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.07)
    t+=bt/2;k+=1
tt=np.arange(n)/R
pad=sum(np.sin(2*np.pi*440*2**((q-69)/12)*tt+i)*(.5+.5*np.sin(tt*.17*(i+1)))for i,q in enumerate((38,45,50)));mus+=np.c_[pad,pad]*.03
# efectos en capítulos y momentos
for s in range(2,13): put(fx,ini[s]-.1,soplo(.9),0,.4);put(fx,ini[s]+.4,golpe(58,1.3),0,.6);put(fx,ini[s]+.42,barro(196),-.2,.3)
z=P['01_06']['t']-1.1;put(fx,z+.5,golpe(52,1.4),-.2,1.);put(fx,z+.75,cuerda(38,5),0,.8);put(fx,z+.8,cuerda(57,5),.2,.4)
A=lambda q,d=0:P[q]['t']+d
for i in range(7): put(fx,A('01_01',3.8+i*.4),soplo(.3,1800,6000),.3,.14)
def corte(q,d,g=.16): put(fx,A(q,d),soplo(.16,2500,7000),.15,g)
for i in range(3): corte('01_03',.7+i*.6)
for q,d in(('02_03',5.9),('02_06',1.6),('03_03',9),('10_07',.4),('05_05',4.6),('08_02',3.8),('11_02',.8),('11_02',3),('11_02',5.4)): put(fx,A(q,d),golpe(85,.6),0,.5)
for i in range(16): put(fx,A('02_05',.1+i*.12),barro(rng.uniform(280,800),.25),rng.uniform(-.6,.6),.12)
for i in range(4): put(fx,A('03_01',[3.5,4.3,5.3,6.6][i]),barro(400+i*50),-.4+i*.27,.3)
for i in range(3): put(fx,A('03_04',[.1,.7,2.6][i]),barro(520),0,.3)
for q in('03_05','03_07','03_08'): put(fx,A(q,.1 if q!='03_05' else 2),golpe(75,.6),-.3,.45)
for i in range(3): corte('03_06',2.2+i*.6)
for i in range(20): put(fx,A('04_01',1.6+i*.16),barro(700+i*20,.15),rng.uniform(-.2,.6),.08)
put(fx,A('04_04',1.15),golpe(95,.6),0,.8);put(fx,A('04_04',1.17),barro(260,.4),0,.5)
put(fx,A('05_01',5.2),golpe(46,1.6),0,.9)
for i in range(7): put(fx,A('05_01',5.4+i*.14),barro(rng.uniform(200,500),.3),-.6+i*.2,.2)
put(fx,A('06_01',1.2),golpe(50,1.4),0,.8);put(fx,A('06_02',.2),soplo(7,200,900),0,.5)
for i in range(6): put(fx,A('06_04',2.6+i*.55),golpe(60+i*5,.6),0,.35)
for i in range(11): put(fx,A('07_02',2+i*.07),barro(380+i*30,.25),-.6+i*.11,.15)
for d in(4.4,6.8,8.6): put(fx,A('07_02',d),barro(440),0,.35)
for i in range(3): put(fx,A('08_05',6.4+i*.35),barro(300-i*30,.6),.2,.25)
for i in range(6): put(fx,A('10_03',2+i*.15),barro(420+i*25,.3),-.5+i*.2,.2)
put(fx,A('10_01',.2),golpe(55,1.3),0,.7)
for i,q in enumerate(('12_02','12_03','12_04','12_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
