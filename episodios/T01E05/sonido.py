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
CA={1:'b',2:'a',3:'c',4:'a',5:'b',6:'a',7:'b',8:'a',9:'c',10:'b',11:'b',12:'c'}
ini={s:P[f'{s:02d}_01']['t']-(2.35 if s>1 else 1.6) for s in CA};den={5:.4,10:.4,1:.4,7:.5}
s=1;t=.2;k=0
while t<T-6:
    while s<12 and t>=ini[s+1]-.05:
        s+=1;t=ini[s];k=0
    bt=60/(64 if s in(5,10) else 72);L=AM[CA[s]];c=L[(k//16)%4];b=k%8
    if k%16==0: put(mus,t,cuerda(c[0],5),0,.7)
    elif k%16==8 and s not in(3,9): put(mus,t,cuerda(c[0]+12,4),0,.35)
    if rng.random()<den.get(s,.62)+(.35 if b%4==0 else 0) and not(s in(5,10) and b%2): put(mus,t+rng.uniform(0,.014),cuerda(c[[1,2,3,4,3,2,4,3][(b+3*(k//8%3))%8]]+(12 if s in(3,9,12) and rng.random()<.22 else 0),2.8),[-.38,.33][k%2],.3+.07*rng.random())
    if s in(2,3,7,8) and b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.07)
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
for q,g in(('01_01',.4),('05_01',.3),('07_04',.22),('07_05',.3),('07_07',.25),('12_07',.35)): lumbre(q,g)
for q in('01_04','03_01','03_03','12_05'): olas(q)
for q,d in(('05_01',1.),('07_06',1.2),('12_07',4.5)): eco(fx,A(q,d),gota(800),.4,.14)
bien('01_02','veintidós',.6);bien('01_05','no demuestran',.7);bien('01_06','último',.5)
bien('02_03','tres de marzo',.5);toc('02_04','cara grande');toc('02_04','la nariz');bien('02_05','Faltaban',.5);toc('02_06','Charles Darwin',.35);toc('02_07','un niño',.35,520);bien('02_08','cuándo',.6)
for w in('Vanguard','Gorham'): toc('03_01',w,.35,330)
for w in('sapos','lagartijas'): toc('03_02',w)
for w in('moluscos','peces','focas','delfines'): toc('03_03',w,.3,520)
for w in('ciervo','cabra'): toc('03_04',w,.3,330)
for i in range(9): put(fx,W('03_05','palomas',-.1+i*.1),soplo(.13,500,2600),-.5+i*.12,.35)
for w in('con cortes','quemados','dientes'): toc('03_06',w,.3,360)
for i in range(8): put(fx,W('03_07','Cabe ahí',i*.14),barro(330+i*40,.3),-.4+i*.1,.2)
bien('04_02','seiscientos',.5);bien('04_02','Treinta y tres',.6)
for i in range(9): put(fx,W('04_04','Trece',i*.23),soplo(.17,1800,6500),-.2+i*.05,.3)
for i in range(16): put(fx,W('04_05','ciento ochenta',-.2+i*.21),soplo(.15,2200,7500),(-1)**i*.2,.24)
bien('04_06','Nadie',.7);toc('04_08','no lo sabemos',.35,330)
toc('05_02','nivel cuatro',.35,330);bien('05_03','ciento tres',.5);toc('05_04','veinticuatro');toc('05_04','treinta y tres mil');bien('05_05','veintiocho',1.);bien('05_07','último refugio',.6)
bien('06_01','trampa',.9);bien('06_02','no son',.6);toc('06_03','varios miles',.35);bien('06_04','treinta y ocho',.4);bien('06_05','ya no son',.7)
for i in range(14): put(fx,W('07_02','Allí no',i*.07),barro(300+rng.uniform(0,320),.25),rng.uniform(-.5,.5),.13)
toc('07_03','lombrices son',.35,300);toc('07_03','raíces son',.35,260);bien('07_04','En la entrada',.6);bien('07_05','ellos',.6);toc('07_06','cómo entraban',.35);bien('07_07','No te dice',.6)
bien('08_02','dos de cada tres',.5);bien('08_03','Solo en dos',.6);bien('08_04','no pudieron',.6);bien('08_05','diez mil',.7);bien('08_06','se da por mala',.9);bien('08_07','cuarenta y un',.6)
for i in range(10): put(fx,A('08_08',.8+i*.38),barro(560-i*28,.35),-.5+i*.1,.14)
bien('09_01','No.',1.);toc('09_03','Cueva Antón',.35);toc('09_04','Corregido');bien('09_05','Con el Ebro',.4);bien('09_06','Málaga',.5);bien('09_07','se rompe',.8)
for w in('Oliveira','Cueva Antón','Gorham'): toc('09_08',w,.35,330)
bien('10_01','última',.6);toc('10_02','una mujer',.35,520);toc('10_02','El niño',.35,440);bien('10_04','antigua',.5);bien('10_05','Thorin',.7);bien('10_07','reciente',.5)
bien('11_01','Por qué',.8);u=np.arange(int(1.8*R))/R;put(fx,W('11_02','Empieza'),np.sin(2*np.pi*(240*u-45*u*u))*np.sin(np.pi*u/1.8)**2,0,.22);toc('11_03','aislados',.35,300)
for w in('menos lluvia','menos bosque','menos sitio'): toc('11_04',w,.35,330)
bien('11_06','no es',.7);bien('11_07','hubo hijos',.5);toc('11_07','dos por ciento',.35,520)
for i,q in enumerate(('12_02','12_03','12_04','12_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4);put(fx,A(q),barro(440),0,.35)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
