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
for q,d in(('01_01',.7),('02_02',.8),('03_01',.6),('03_02',.4),('03_02',2.6),('04_02',.5),('05_06',3.4),('06_01',.6),('09_02',.6),('10_05',.8),('11_03',.4),('12_07',.6)): eco(fx,A(q,d),gota(800),.4,.14)
B={'01_01': 'Lo pintado', '01_03': 'nadie dudó', '01_04': 'Más de', '01_05': 'solo había', '01_06': 'cuarenta', '02_01': 'tres cuevas', '02_04': 'Todas', '02_05': 'Al menos', '02_06': 'esto lo', '02_07': 'los nuestros', '03_03': 'torio', '03_05': 'mínima', '03_06': 'cuarenta mil', '03_07': 'O quizá', '04_01': 'muchas', '04_04': 'dos métodos', '04_06': 'En la misma', '04_07': 'A veces', '05_02': 'unos tres mil', '05_03': 'solo una', '05_06': 'Solo dice', '06_01': 'cinco muestras', '06_02': 'Muy dispersas', '06_05': 'cuarenta y siete', '06_06': 'A este último', '07_01': 'Málaga', '07_02': 'Podían', '07_04': 'Alguien', '07_07': 'Iban', '07_08': 'Convendría', '08_01': 'Ahí hay', '08_04': 'ciento quince', '08_05': 'coinciden', '09_01': 'También', '09_02': 'Encima', '09_04': 'Quedó', '09_06': 'Pero alguien', '10_02': 'Al menos', '10_03': 'es casi', '10_04': 'Tampoco', '10_05': 'La misma', '10_06': 'dos especies', '11_01': 'Alguien', '11_03': 'Maltravieso', '11_04': 'Solo una', '11_05': 'Pudieron', '11_06': 'Es una puerta', '12_06': 'La misma', '12_07': 'Y todavía'}
for q,w in B.items(): bien(q,w,.55)
for q,w,f in [('02_01', 'La mano', 330), ('02_02', 'un signo', 360), ('02_03', 'manchas', 330), ('03_04', 'es anterior', 360), ('04_05', 'El del', 360), ('04_05', 'El carbono', 330), ('05_02', 'dio al menos', 440), ('05_04', 'hace menos', 330), ('05_07', 'dos lecturas', 360), ('05_07', 'razonables', 440), ('07_05', 'sesenta y cinco', 330), ('07_05', 'cuarenta y cinco', 440), ('08_02', 'conchas', 440), ('09_03', 'trazos', 360), ('10_03', 'Le quita', 440), ('12_06', 'dos métodos', 360), ('12_06', 'dos laboratorios', 440)]: toc(q,w,.33,f)
# soplido del pigmento, reloj, firmas, muestras y excavación
u=np.arange(int(1.7*R))/R;put(fx,W('01_02','sopló',-.2),bp(rng.normal(0,1,len(u)),500,4200)*np.sin(np.pi*u/1.7)**.7,-.2,.5)
for q,a,b in(('03_03',.2,6),('04_03',.3,5),('04_07',.2,5)):
    for i in range(int((min(P[q]['d'],b)-a)/.5)): put(fx,A(q,a+i*.5),barro([900,760][i%2],.08),.3*(-1)**i,.22)
for q,w in(('01_06','cuarenta'),('04_01','Cuarenta')):
    for i in range(18): put(fx,W(q,w,-.2+i*.1),soplo(.08,1500,5000),-.3+i*.03,.12)
for i in range(28): put(fx,A('05_03',.1+i*.12),barro(620+rng.uniform(0,300),.12),.5-i*.03,.16)
for i in range(5): put(fx,W('06_01','cinco muestras',-.1+i*.2),golpe(95,.35),-.3+i*.15,.35)
for i in range(9): put(fx,W('07_06','decenas',-.2+i*.18),barro(620+rng.uniform(0,240),.18),-.4+i*.1,.3)
for i in range(8): put(fx,A('09_03',1+i*.42),soplo(.3,300,1600),-.4+i*.1,.26)
for i in range(24): put(fx,W('11_02','veinticuatro',-.4+i*.07),barro(700+rng.uniform(0,300),.12),-.5+i*.04,.17)
u=np.arange(int(3*R))/R;put(fx,A('09_04',.4),lp(rng.normal(0,1,len(u)),500)*np.sin(np.pi*u/3)**2,0,.6)
u=np.arange(int(2.6*R))/R;put(fx,A('10_02',.0),bp(rng.normal(0,1,len(u)),300,1400)*np.sin(np.pi*u/2.6)**2,0,.4)
for i,q in enumerate(('12_02','12_03','12_04','12_05')): put(fx,A(q),golpe(70,.7),-.4+i*.27,.4);put(fx,A(q),barro(440),0,.35)
for q in P:
    x,sr=sf.read(f'{sys.argv[1]}/{q}.wav');m=int(len(x)*R/sr);x=np.interp(np.arange(m)*sr/R,np.arange(len(x)),x);x-=lp(x,75);x*=.12/np.sqrt((x[np.abs(x)>.02]**2).mean());a=int(P[q]['t']*R);voz[a:a+m]+=x
env=lp((np.abs(voz)>.01).astype(float),1.6);duck=1-.8*np.clip(env*1.3,0,1)
mus*=(.36/np.percentile(np.abs(mus),99.9)*duck)[:,None];fx=np.tanh(fx*.8)*.42*(1-.45*np.clip(env,0,1))[:,None];base=mus+fx;o=base+voz[:,None]
for i,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))): d=int(q*R);o[d:,i%2]+=base[:-d].mean(1)*a*2
f=np.ones(n);m=int(2.5*R);f[-m:]=np.linspace(1,0,m);o=np.tanh(o*f[:,None]*1.1);sf.write(sys.argv[2],o/np.abs(o).max()*.85,R)
