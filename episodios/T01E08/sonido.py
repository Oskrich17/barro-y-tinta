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
CA={1:'b',2:'c',3:'b',4:'a',5:'c',6:'a',7:'b',8:'a',9:'b',10:'c',11:'b',12:'c'}
ini={s:P[f'{s:02d}_01']['t']-(2.35 if s>1 else 1.6) for s in CA};den={3:.45,9:.45,1:.4,7:.5}
s=1;t=.2;k=0
while t<T-6:
    while s<12 and t>=ini[s+1]-.05:
        s+=1;t=ini[s];k=0
    bt=60/(64 if s in(3,9) else 72);L=AM[CA[s]];c=L[(k//16)%4];b=k%8
    if k%16==0: put(mus,t,cuerda(c[0],5),0,.7)
    elif k%16==8 and s not in(2,10): put(mus,t,cuerda(c[0]+12,4),0,.35)
    if rng.random()<den.get(s,.62)+(.35 if b%4==0 else 0) and not(s in(3,9) and b%2): put(mus,t+rng.uniform(0,.014),cuerda(c[[1,2,3,4,3,2,4,3][(b+3*(k//8%3))%8]]+(12 if s in(2,10,12) and rng.random()<.22 else 0),2.8),[-.38,.33][k%2],.3+.07*rng.random())
    if s in(2,4,6,8,10) and b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.07)
    t+=bt/2;k+=1
tt=np.arange(n)/R
pad=sum(np.sin(2*np.pi*440*2**((q-69)/12)*tt+i)*(.5+.5*np.sin(tt*.17*(i+1)))for i,q in enumerate((38,45,50)));mus+=np.c_[pad,pad]*.03
# efectos en capítulos y momentos
for s in range(2,13): put(fx,ini[s]-.1,soplo(.9),0,.4);put(fx,ini[s]+.4,golpe(58,1.3),0,.6);put(fx,ini[s]+.42,barro(196),-.2,.3)
z=P['01_07']['t']-1.1;put(fx,z+.5,golpe(52,1.4),-.2,1.);put(fx,z+.75,cuerda(38,5),0,.8);put(fx,z+.8,cuerda(57,5),.2,.4)
A=lambda q,d=0:P[q]['t']+d
W=lambda q,w,l=0:P[q]['t']+P[q]['d']*P[q]['x'].index(w)/len(P[q]['x'])+l
def gota(f=900):
    u=np.arange(int(.35*R))/R;return np.sin(2*np.pi*(f*u+260*u*u))*np.exp(-u*16)
def eco(b,t,x,pan,g):
    for i in range(4): put(b,t+i*.31,lp(x,6000/(i+1)),pan*(-1)**i,g*.45**i)
bien=lambda q,w,g=.5,l=0:put(fx,W(q,w,l),golpe(75,.7),0,g)
toc=lambda q,w,g=.3,f=440,l=0:put(fx,W(q,w,l),barro(f),.1,g)
# fuego: aire grave y chasquidos
def lumbre(q,g=.3,d=None,l=-.2):
    d=d or P[q]['d']+.5;m=int(d*R);put(fx,A(q,l),lp(rng.normal(0,1,m),260)*np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/(.5*R)),0,g*1.6)
    for i in range(int(d*5)):
        u=np.arange(int(.03*R))/R;put(fx,A(q,l+.3)+rng.uniform(0,max(.1,d-.7)),bp(rng.normal(0,1,len(u)),1200,7000)*np.exp(-u*260),rng.uniform(-.5,.5),g*rng.uniform(.5,1.6))
def olas(q,g=.12):
    d=P[q]['d']+.6;m=int(d*R);u=np.arange(m)/R;put(fx,A(q,-.3),bp(rng.normal(0,1,m),200,2600)*(.35+.65*np.sin(u*1.1)**2)*np.minimum(1,np.minimum(np.arange(m),np.arange(m)[::-1])/(.6*R)),0,g)
for q,d in(('01_01',.7),('02_03',.4),('02_03',3.2),('03_02',.4),('04_04',1.2),('06_03',1.2),('09_02',.5),('10_04',.9),('10_05',.4),('10_05',1.7),('10_05',3),('12_06',.7)): eco(fx,A(q,d),gota(800),.4,.14)
B={'01_01':'Rojos','01_02':'un aficionado','01_03':'los había pintado','01_04':'murió','01_05':'pidió perdón','01_06':'Los que dudaron','02_01':'Modesto','02_02':'Marcelino','02_06':'no iba solo','03_01':'María','03_02':'Ella miró','03_04':'Nadie apuntó','03_06':'ese detalle','04_02':'ocre','04_03':'de un golpe','04_05':'los bultos','04_06':'sin género','05_01':'Juan Vilanova','05_02':'No consta','05_03':'No está','05_04':'Darwin','05_05':'por qué','05_07':'Acertó','06_01':'Édouard','06_02':'ninguna tontería','06_07':'son recientes','07_01':'un nombre','07_02':'sordomudo','07_04':'las había hecho','07_05':'mediano discípulo','07_07':'lo descartan','08_01':'Eso no pasó','08_02':'silencio','08_03':'Pero no','08_04':'ni una palabra','08_05':'No le hizo','08_06':'ochenta y ocho','09_01':'Había animales','09_02':'Nadie moderno','09_03':'Tampoco','09_05':'mamut','09_06':'Le faltaba','10_01':'Mea culpa','10_02':'injusticia','10_03':'catorce','10_06':'mundo nuevo','11_01':'entre dieciocho','11_02':'treinta y dos mil','11_03':'La misma','11_04':'miles de años','11_05':'ciento setenta','11_06':'cerrada','12_06':'El error fue'}
for q,w in B.items(): bien(q,w,.55)
for q,w,f in[('02_04','París',440),('02_05','setenta y nueve',330),('03_04','bueyes',330),('03_04','toros',360),('03_04','vacas',440),('04_01','veintisiete',360),('05_02','Lisboa',360),('06_03','Primera',330),('06_04','Segunda',360),('06_05','Tercera',392),('06_06','cuarta',440),('07_07','Nadie',330),('08_06','Vilanova',330),('10_04','Henri',440),('11_02','Pero',330)]: toc(q,w,.33,f)
# pluma sobre papel, pala, pasos, público, años y fuego
def pluma(q,w,l,k):
    for i in range(k): put(fx,W(q,w,l+i*.16),soplo(.12,2500,8000),.2,.2)
pluma('01_05','pidió',0,8);pluma('04_01','un mero',0,7);pluma('08_03','le escribió',0,8);pluma('10_01','Mea culpa',-.2,9)
for i in range(5): put(fx,A('02_05',2.6+i*.55),soplo(.3,300,1800),.2-i*.1,.26)
for q,a,k in(('02_03',.3,7),('02_05',2.4,4),('09_01',2.4,8),('10_04',.4,8)):
    for i in range(k): put(fx,A(q,a+i*.42),golpe(110,.18),.25*(-1)**i,.16)
for i in range(14): put(fx,A('10_03',-.1+i*.17),barro(480+i*26,.12),-.5+i*.07,.22)
for i in range(34): put(fx,W('11_05','En mil novecientos',i*.14),barro(520+rng.uniform(0,300),.12),-.6+i*.035,.14)
for q in('06_03','12_07'): lumbre(q,.24)
for q in('01_04','08_06'):
    put(fx,W(q,'murió',.2),soplo(.7,300,2200),0,.4)
for i,q in enumerate(('12_02','12_03','12_04','12_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4);put(fx,A(q),barro(440),0,.35)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
