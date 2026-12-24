# Música y efectos sintetizados desde cero: sin muestras ni derechos de terceros
import numpy as np,soundfile as sf
R=44100;T=62.6;n=int(R*T);rng=np.random.default_rng(7);mus=np.zeros((n,2));fx=np.zeros((n,2));voz=np.zeros(n)
def put(b,t,x,pan=0,g=1):
    i=int(t*R);m=min(len(x),n-i)
    if m>0: b[i:i+m,0]+=x[:m]*g*np.cos((pan+1)*np.pi/4);b[i:i+m,1]+=x[:m]*g*np.sin((pan+1)*np.pi/4)
def cuerda(f,d=3.5,br=.5):
    N=int(R/f);b=rng.uniform(-1,1,N);b=np.convolve(np.r_[b,b],np.ones(5)/5,'same')[:N]
    m=int(d*R);o=np.empty(m+N);o[:N]=b
    for i in range(N,m+N,N):  # Karplus-Strong por bloques
        p=o[i-N:i];q=.996*(br*p+(1-br)*np.roll(p,1));e=min(N,m+N-i);o[i:i+e]=q[:e]
    o=o[:m];return o*np.exp(-np.arange(m)/R*1.1)
def lp(x,fc):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/(1+(f/fc)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
def golpe(f=70,d=.9):
    t=np.arange(int(d*R))/R;return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*28))/28*4))*np.exp(-t*6)+bp(rng.normal(0,1,len(t)),300,2200)*np.exp(-t*45)*.6
def barro(f):
    t=np.arange(int(.5*R))/R;return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(14+9*i))/(i+1) for i,k in enumerate((1,1.52,2.41)))
def soplo(d,a=300,b=2500):
    m=int(d*R);return bp(rng.normal(0,1,m),a,b)*np.sin(np.linspace(0,np.pi,m))**2
M=lambda k:440*2**((k-69)/12)
AC=[[38,50,57,62,65],[38,50,57,62,65],[34,46,53,58,62],[36,48,55,60,64],[38,50,57,62,65],[31,43,50,58,62],[33,45,52,57,61],[38,50,57,62,65]]
bt=60/76;k=0;t=0.
while t<T-3:
    c=AC[int(t//(bt*8))%8 if t<21 or t>25 else 0];b=k%8
    if not(20<t<21.6 or 24.6<t<25.4):
        if b==0: put(mus,t,cuerda(M(c[0]),5),0,.75)
        pt=[1,2,3,4,3,2,4,3][b]
        if (b%2==0 or 14.3<t<20 or 39.9<t<54.9): put(mus,t+rng.uniform(0,.012),cuerda(M(c[pt]),2.8),[-.35,.3][b%2],.34)
        if t>25 and b in(3,6): put(mus,t,barro([330,262][b==6]),.45,.09)
    t+=bt/2;k+=1
tt=np.arange(n)/R;pad=sum(np.sin(2*np.pi*M(k)*tt+i)*(.5+.5*np.sin(tt*.21*(i+1))) for i,k in enumerate((38,45,50)));mus+=np.c_[pad,pad]*.035
for q in(4.75,8.6,14.3,25.1,33.9,39.9,54.9): put(fx,q-.35,soplo(.8),0,.35)
put(fx,1.6,barro(520),0,.35);put(fx,6.95,golpe(85),0,.4);put(fx,12.72,golpe(75),.2,.45)
for i in range(26): put(fx,7+rng.uniform(0,1.1),barro(rng.uniform(900,2200))[:4000],rng.uniform(-.6,.6),.05)
for i in range(34): put(fx,14.35+2.6*(i/34)**.8,barro(700+i*18)[:3000],0,.08)
put(fx,21.5,golpe(52,1.4),-.2,1.0);put(fx,21.52,barro(196),-.3,.5);put(fx,21.75,cuerda(M(38),5),0,.9);put(fx,21.78,cuerda(M(50),5),-.2,.5);put(fx,21.8,cuerda(M(57),5),.2,.5)
for i in range(7): put(fx,21.9+i*.17,soplo(.16,2500,7000),.5,.22)
for i in range(60): put(fx,26+rng.uniform(0,7),barro(rng.uniform(1200,3000))[:2500],rng.uniform(-.8,.8),.022)
put(fx,36.7,soplo(1.6,90,500),0,.9);put(fx,38.1,golpe(60),0,.5);put(fx,45.8,golpe(70),.2,.45)
for q in(48.5,49.1,49.7): put(fx,q,barro(420),-.4,.28)
put(fx,52.5,golpe(64),0,.4);put(fx,55.8,barro(300),.2,.3);put(fx,57.6,soplo(1.1,2500,7000),.3,.16)
ini=[1.2,6.55,14.5,25.5,34.1,40.2,48.2,55.4]
for i,q in enumerate(ini):
    x,s=sf.read(f'voz/kokoro29_{i}.wav');x=np.interp(np.arange(int(len(x)*R/s))*s/R,np.arange(len(x)),x);x-=lp(x,75);a=int(q*R);e=min(len(x),n-a);voz[a:a+e]+=x[:e]*.12/np.sqrt((x[np.abs(x)>.02]**2).mean());print(i,q,round(q+len(x)/R,2))
env=lp((np.abs(voz)>.01).astype(float),2.2);duck=1-.62*np.clip(env*1.3,0,1)
mus=mus/np.abs(mus).max()*.42*duck[:,None];fx=np.tanh(fx*.8)*.5*(1-.25*np.clip(env,0,1))[:,None]
d=int(.021*R);sala=np.zeros((n,2))
for j,(q,a) in enumerate(((.021,.2),(.037,.16),(.053,.12),(.089,.09),(.13,.06))):
    s=int(q*R);sala[s:,j%2]+=(mus+fx)[:-s].mean(1)*a*2
o=mus+fx+sala+voz[:,None]*np.array([1,1]);f=np.ones(n);f[-int(1.4*R):]=np.linspace(1,0,int(1.4*R));o*=f[:,None]
o=np.tanh(o*1.1);sf.write('mezcla.wav',o/np.abs(o).max()*.9,R)
