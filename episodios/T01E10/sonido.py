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
z=P['01_06']['t']-1.1;put(fx,z+.5,golpe(52,1.4),-.2,1.);put(fx,z+.75,cuerda(38,5),0,.8);put(fx,z+.8,cuerda(57,5),.2,.4)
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
for q,d in(('02_01',3.),('10_02',.4),('10_02',2.2),('09_02',5.)): eco(fx,A(q,d),gota(800),.4,.14)
B={'01_01':'Se cultivó','01_03':'en la otra punta','02_01':'el esqueleto','02_02':'los ojos azules','02_04':'En una cueva','02_05':'dos milenios','02_06':'Pero en algunas','03_01':'una mañana','03_03':'al menos','03_05':'Guardar','04_03':'no da tiempo','04_04':'De trescientos','04_05':'han aparecido','04_06':'Está hecha','04_07':'ochocientos','04_08':'Pero prueban','05_01':'una mujer','05_02':'Barro y mar','05_04':'en los Balcanes','05_06':'Viajaron personas','05_07':'se parecían','06_01':'un poblado','06_03':'el agua salvó','06_04':'encender','06_06':'Casi diez','07_01':'Abrían','07_02':'Una de ellas','07_03':'Con el microscopio','07_04':'No copiaban','07_05':'Los campos','07_06':'Llegó aprendida','08_02':'Aún no','08_03':'traídos por mar','08_04':'En una vasija','08_05':'no tenía','08_06':'Lo peligroso','09_01':'El ADN','09_02':'una cueva','09_06':'Y una cueva','10_03':'lo quemaban','10_04':'Las que se han fechado','10_05':'Quizá','10_06':'Tenían trigo','11_01':'Pero más gente','11_02':'ciento sesenta','11_03':'casi cuatro','11_05':'la diferencia','11_06':'ni progreso','12_06':'Pero llevas'}
for q,w in B.items(): bien(q,w,.55)
for q,w,f in[('01_05','¿Cómo',360),('01_05','¿Y qué',392),('02_02','la piel oscura',360),('02_03','la leche',360),('02_03','el almidón',330),('03_04','el trigo',330),('03_04','la cebada',360),('03_04','las ovejas',392),('03_04','las cabras',440),('05_05','el Danubio',360),('05_05','la costa',392),('06_03','vigas',330),('06_03','mangos',360),('06_03','cestas',392),('07_02','una hoja de sílex',392),('08_06','con una infección',330),('10_02','cestas',360),('10_02','herramientas',392),('10_05','Otras',392),('10_06','una cuerda',360),('11_04','o enfermaban',330)]: toc(q,w,.33,f)
# pasos, tejido, saltos por la costa, cavar, pico, sandalias, granos y puntos
for q,a,k in(('01_04',.1,5),('04_03',.2,8),('05_06',2.2,4)):
    for i in range(k): put(fx,A(q,a+i*.42),golpe(110,.18),.25*(-1)**i,.16)
for i in range(16): put(fx,W('02_04','En una cueva',.2+i*.27),barro(300+(i%3)*40,.1),-.4+i*.05,.13)
for i in range(8): put(fx,A('04_04',.9+i*.62),barro(392+i*22,.2),.5-i*.13,.26)
for i in range(6): put(fx,W('04_02','ese salto',i*.26),barro(330+i*26,.2),-.4+i*.16,.24)
for i in range(4): put(fx,A('07_01',.3+i*1.3),golpe(120,.3),-.2+i*.13,.3)
for i in range(int(P['10_01']['d']/.98)): put(fx,A('10_01',.4+i*.98),golpe(160,.25),.3,.42);put(fx,A('10_01',.41+i*.98),barro(720,.14),.3,.28)
for i in range(22): put(fx,A('10_04',.2+i*.12),barro(360+i*14,.1),-.5+i*.045,.16)
for i in range(20): put(fx,A('06_05',i*.14),barro(420+i*16,.1),-.5+i*.05,.12)
for i in range(18): put(fx,A('11_01',.2+i*.15),barro(420+i*18,.1),-.4+i*.045,.12)
for i in range(3): put(fx,W('03_05','y enterrarlo',i*.27),barro(280-i*20,.25),-.3+i*.3,.3)
for q in('04_07','07_06','08_01','08_03','05_05'): olas(q)
for q in('06_01','06_02'): olas(q,.06)
lumbre('10_03',.42);lumbre('06_04',.2)
put(fx,A('06_03'),soplo(2.6,120,900),0,.4)
for q in('03_01','03_02','07_05','07_02','12_06'): put(fx,A(q,-.3),soplo(P[q]['d']+.6,200,900),0,.18)
for i,q in enumerate(('12_02','12_03','12_04','12_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4);put(fx,A(q),barro(440),0,.35)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
