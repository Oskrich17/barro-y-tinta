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
CA={1:'a',2:'a',3:'b',4:'c',5:'a',6:'c',7:'a',8:'b',9:'a',10:'c',11:'b',12:'a',13:'c'}
ini={s:P[f'{s:02d}_01']['t']-(2.35 if s>1 else 1.6) for s in CA};den={8:.35,5:.8,3:.75}
s=1;t=.2;k=0
while t<T-6:
    while s<13 and t>=ini[s+1]-.05:
        s+=1;t=ini[s];k=0
    bt=60/(66 if s==8 else 74);L=AM[CA[s]];c=L[(k//16)%4];b=k%8
    if k%16==0: put(mus,t,cuerda(c[0],5),0,.7)
    elif k%16==8 and s!=8: put(mus,t,cuerda(c[0]+12,4),0,.35)
    if rng.random()<den.get(s,.62)+(.35 if b%4==0 else 0) and not(s==8 and b%2): put(mus,t+rng.uniform(0,.014),cuerda(c[[1,2,3,4,3,2,4,3][(b+3*(k//8%3))%8]]+(12 if s in(4,10,13) and rng.random()<.22 else 0),2.8),[-.38,.33][k%2],.3+.07*rng.random())
    if s in(2,5,7,9,11,12) and b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.07)
    t+=bt/2;k+=1
tt=np.arange(n)/R
pad=sum(np.sin(2*np.pi*440*2**((q-69)/12)*tt+i)*(.5+.5*np.sin(tt*.17*(i+1)))for i,q in enumerate((38,45,50)));mus+=np.c_[pad,pad]*.03
# efectos en capítulos y momentos
for s in range(2,14): put(fx,ini[s]-.1,soplo(.9),0,.4);put(fx,ini[s]+.4,golpe(58,1.3),0,.6);put(fx,ini[s]+.42,barro(196),-.2,.3)
z=P['01_07']['t']-1.1;put(fx,z+.5,golpe(52,1.4),-.2,1.);put(fx,z+.75,cuerda(38,5),0,.8);put(fx,z+.8,cuerda(57,5),.2,.4)
A=lambda q,d=0:P[q]['t']+d
put(fx,A('01_01',6.05),golpe(95,.4),0,.35);put(fx,A('01_01',6.1),barro(620),0,.3)
for i in range(9): put(fx,A('01_03',-.1+i*.42),golpe(62+i*3,.6),0,.22)
for q,d in(('01_04',3.6),('02_06',.7),('02_06',1.25),('07_01',1.6),('12_02',1.6),('09_04',3.3)): put(fx,A(q,d),barro(440),.1,.4);put(fx,A(q,d),golpe(80,.6),0,.3)
for d in(4.2,5.6,7,8.4): put(fx,A('04_02',d),barro(1350,.3),.3,.5);put(fx,A('04_02',d),golpe(150,.25),.3,.3)
for i in range(5): put(fx,A('04_03',2.2+i*.2),barro(900+i*90,.3),.3,.22)
for q,d in(('03_01',7.25),('08_04',.45),('09_08',P['09_08']['d']*.89)): put(fx,A(q,d),golpe(90,.5),.2,.6)
for i in range(60): put(fx,A('05_02',rng.uniform(0,8)),barro(rng.uniform(1200,3000),.12),rng.uniform(-.8,.8),.025)
for d in(.6,3,5): put(fx,A('05_03',d),soplo(1.5,90,500),0,.7)
for i in range(45): put(fx,A('05_05',3+i%30*.03),barro(300+rng.uniform(0,200),.15),rng.uniform(-.6,.6),.05)
put(fx,A('07_05',.9),golpe(48,1.4),0,.9)
for i in range(8): put(fx,A('07_05',1+i*.12),barro(rng.uniform(250,700),.3),rng.uniform(-.5,.5),.18)
for i in range(7): put(fx,A('08_01',2+i*.55),soplo(.14,2500,7000),.2,.16)
put(fx,A('11_05',.05),golpe(55,1.4),0,.9);put(fx,A('11_05',.1),cuerda(38,5),0,.6)
for i,q in enumerate(('13_02','13_03','13_04','13_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
