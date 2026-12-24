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
CA={1:'b',2:'a',3:'a',4:'b',5:'b',6:'c',7:'a',8:'c',9:'c',10:'b',11:'b',12:'c'}
ini={s:P[f'{s:02d}_01']['t']-(2.35 if s>1 else 1.6) for s in CA};den={5:.3,10:.4,1:.45}
s=1;t=.2;k=0
while t<T-6:
    while s<12 and t>=ini[s+1]-.05:
        s+=1;t=ini[s];k=0
    bt=60/(64 if s in(5,10) else 72);L=AM[CA[s]];c=L[(k//16)%4];b=k%8
    if k%16==0: put(mus,t,cuerda(c[0],5),0,.7)
    elif k%16==8 and s not in(6,8): put(mus,t,cuerda(c[0]+12,4),0,.35)
    if rng.random()<den.get(s,.62)+(.35 if b%4==0 else 0) and not(s in(5,10) and b%2): put(mus,t+rng.uniform(0,.014),cuerda(c[[1,2,3,4,3,2,4,3][(b+3*(k//8%3))%8]]+(12 if s in(6,8,9,12) and rng.random()<.22 else 0),2.8),[-.38,.33][k%2],.3+.07*rng.random())
    if s in(2,3,7,8) and b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.07)
    t+=bt/2;k+=1
tt=np.arange(n)/R
pad=sum(np.sin(2*np.pi*440*2**((q-69)/12)*tt+i)*(.5+.5*np.sin(tt*.17*(i+1)))for i,q in enumerate((38,45,50)));mus+=np.c_[pad,pad]*.03
# efectos en capítulos y momentos
for s in range(2,13): put(fx,ini[s]-.1,soplo(.9),0,.4);put(fx,ini[s]+.4,golpe(58,1.3),0,.6);put(fx,ini[s]+.42,barro(196),-.2,.3)
z=P['01_08']['t']-1.1;put(fx,z+.5,golpe(52,1.4),-.2,1.);put(fx,z+.75,cuerda(38,5),0,.8);put(fx,z+.8,cuerda(57,5),.2,.4)
A=lambda q,d=0:P[q]['t']+d
W=lambda q,w,l=0:P[q]['t']+P[q]['d']*P[q]['x'].index(w)/len(P[q]['x'])+l
def gota(f=900):
    u=np.arange(int(.35*R))/R;return np.sin(2*np.pi*(f*u+260*u*u))*np.exp(-u*16)
def eco(b,t,x,pan,g):
    for i in range(4): put(b,t+i*.31,lp(x,6000/(i+1)),pan*(-1)**i,g*.45**i)
bien=lambda q,w,g=.5,l=0:put(fx,W(q,w,l),golpe(75,.7),0,g)
toc=lambda q,w,g=.3,f=440,l=0:put(fx,W(q,w,l),barro(f),.1,g)
# la cueva: gotas con eco y aire
for q,d in(('01_01',.6),('01_01',3.1),('01_02',.7),('04_01',.5),('04_01',3.),('04_05',1.),('09_06',.6),('12_07',.8),('12_07',4.)): eco(fx,A(q,d),gota(700+(d*137)%400),.4,.16)
put(fx,A('01_01'),soplo(9,120,500),0,.35)
bien('01_01','dos medias',.7);toc('01_02','Guardia Civil');bien('01_04','Tenían',.7);bien('01_05','otras',.5);bien('01_06','les sacó',.8)
for i in range(6): put(fx,W('01_06','cortes',i*.26),soplo(.16,2500,7000),-.4+i*.05,.3)
for w in('dijeron que eran neandertales','humanos como nosotros'):
    if w in P['02_03']['x']: bien('02_03',w,.6)
bien('02_04','Neandertales' if 'Neandertales' in P['02_04']['x'] else 'neandertales',.6);toc('02_05','seis');bien('02_06','dos mil',.5)
for q,w in(('03_02','once mil'),('03_03','treinta'),('03_03','cuarenta'),('03_06','más antigua')): toc(q,w,.35,300)
bien('03_02','Imposible',.7)
# el derrumbe y la tormenta
z=W('04_02','Entró');u=np.arange(int(4*R))/R;put(fx,z,bp(rng.normal(0,1,len(u)),40,420)*np.exp(-((u-1.5)/1.1)**2),0,1.5)
for i in range(26): put(fx,z+.6+i*.11,barro(rng.uniform(220,700),.25),rng.uniform(-.6,.6),.13)
z=A('04_03');d=P['04_03']['d']+.5;m=int(d*R);put(fx,z-.3,bp(rng.normal(0,1,m),900,6500)*np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/(.6*R)),0,.16)
u=np.arange(int(3*R))/R;put(fx,W('04_03','gran tormenta'),lp(rng.normal(0,1,len(u)),110)*np.exp(-u*1.3)*(1+.6*np.sin(u*11)),0,1.6)
for i in range(12): put(fx,W('04_06','cuatrocientas',i*.1),barro(500+i*40,.2),-.5+i*.09,.1)
toc('04_07','encaja',.35,520)
bien('05_02','Doscientos',.7);bien('05_05','golpes',.9);bien('05_05','golpes',.7,.45);toc('05_07','neandertales');toc('05_08','un pie');bien('05_10','no demuestra',.7)
for i in range(4): put(fx,W('05_03','quitar',i*.35),soplo(.2,2500,7000),.2,.22)
for w in('Siete','Tres','Dos','una criatura'): toc('06_02',w,.3,330)
for i in range(5): put(fx,W('06_04','la piedra rozaba',i*.22),soplo(.14,3000,8000),.2,.25)
bien('06_07','se rompió',.6);bien('07_02','Solo',.6);toc('07_03','compartían');bien('07_05','no se puede',.6);toc('07_08','a un padre');bien('07_10','No la',.6)
bien('08_01','el sarro',.4)
for w in('manzanilla','milenrama'): toc('08_03',w,.3,520)
for w in('setas','piñones','musgo'): toc('08_06',w,.3,440)
toc('08_07','podía');toc('09_03','un cambio');bien('09_05','nadie',.5);bien('09_07','noventa',.5);toc('09_07','menos del')
bien('10_01','Quién',.8)
def puerta(q,w):
    u=np.arange(int(.9*R))/R;f=170+50*np.sin(u*7)+30*np.sin(u*17);put(fx,W(q,w),np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*lp(rng.uniform(0,1,len(u)),30)*np.sin(np.linspace(0,np.pi,len(u))),0,.1);put(fx,W(q,w),golpe(80,.5),0,.4)
puerta('10_02','su propio');puerta('10_02','otro');puerta('10_07','supervivencia');bien('10_09','No pueden',.6);toc('10_10','No dicen')
for i in range(16): put(fx,W('11_06','desaparecieron',-.6+i*.1),barro(620-i*22,.35),-.6+i*.07,.12)
bien('11_01','Diecisiete',.6);bien('11_04','no mostró',.5)
for i,q in enumerate(('12_02','12_03','12_04','12_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4);put(fx,A(q),barro(440),0,.35)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
