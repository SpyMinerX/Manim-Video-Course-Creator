"""Synthesises the original intro theme (no samples, no licensing). Usage: python tools/make_intro_music.py [out.wav]"""
import sys, wave
import numpy as np
SR=48000; DUR=19.0; N=int(SR*DUR); t=np.arange(N)/SR
rng=np.random.default_rng(7)
def note(f): return 440*2**((f-69)/12)
def env(n,a=.005,d=.3):
    x=np.arange(n)/SR; return np.minimum(1,x/a)*np.exp(-x/d)
def put(buf,start,sig,gain=1.):
    i=int(start*SR); j=min(N,i+len(sig))
    if i<N: buf[i:j]+=sig[:j-i]*gain
def pluck(f,dur=.9):
    x=np.arange(int(dur*SR))/SR; s=sum(a*np.sin(2*np.pi*f*k*x) for k,a in [(1,1),(2,.4),(3,.25),(4,.12)]); return s*env(len(x),.003,.22)
def kick(dur=.45):
    x=np.arange(int(dur*SR))/SR; ph=2*np.pi*np.cumsum(45+90*np.exp(-x*28))/SR; return np.sin(ph)*np.exp(-x*9)
def hit(dur=2.0):
    x=np.arange(int(dur*SR))/SR; ph=2*np.pi*np.cumsum(32+160*np.exp(-x*5))/SR
    nz=rng.standard_normal(len(x))*np.exp(-x*5)*.35; return np.sin(ph)*np.exp(-x*1.6)+nz
def noise_riser(a,b):
    n=int((b-a)*SR); x=np.linspace(0,1,n); nz=rng.standard_normal(n); nz=nz-np.convolve(nz,np.ones(40)/40,'same')  # crude high-pass
    sweep=np.sin(2*np.pi*np.cumsum(200+1800*x**2)/SR); return (nz*.5+sweep*.5)*x**2
def pad(freqs,start,dur,gain):
    n=int(dur*SR); x=np.arange(n)/SR; e=np.minimum(1,x/(dur*.4))*np.minimum(1,(dur-x)/(dur*.5)); s=0
    for f in freqs:
        for det in (-.003,0,.003): s=s+np.sin(2*np.pi*f*(1+det)*x)+.3*np.sin(2*np.pi*2*f*(1+det)*x)
    return s/len(freqs)/3*e*gain
L=np.zeros(N); R=np.zeros(N)
def both(start,sig,gain=1.,pan=0.):
    put(L,start,sig,gain*(1-pan)); put(R,start,sig,gain*(1+pan))
# 0-3 s: build
both(0,np.sin(2*np.pi*55*t[:int(3*SR)])*np.linspace(0,1,int(3*SR))**2,.5)
both(0,noise_riser(0,3),.35)
for k in range(8): both(1.0+k*.25,kick(),.35*(k+1)/8)
# T0 = 2.9 s: impact and zoom into system 1; one system every 1.5 s; T_OUT = 11.9 s: zoom back out to the plane
T0,STEP=2.9,1.5; T_OUT=T0+6*STEP
both(T0,hit(),.9)
roots=[45,41,48,43,45,40]; arp=[0,7,12,15,19,15]
for bar in range(6):
    t0=T0+bar*STEP; r=roots[bar]
    both(t0,pad([note(r+12),note(r+19),note(r+24),note(r+28)],0,2.0,1),.28)
    for i in range(6): both(t0+i*.25,pluck(note(r+24+arp[i])),.3,pan=(-.4 if i%2 else .4))
    for i in range(0,6,2): both(t0+i*.25,kick(),.5)
    if bar: both(t0,hit(.9),.35)   # soft thump on each zoom between systems
both(T_OUT-1.3,noise_riser(T_OUT-1.3,T_OUT),.35); both(T_OUT,hit(),.8)
# resolution chord, title bell and name bell
both(T_OUT,pad([note(45),note(52),note(57),note(60),note(64)],0,DUR-T_OUT,1),.5)
for i,m in enumerate([81,76,72,69,76,81]): both(T_OUT+1.9+i*.18,pluck(note(m),1.6),.35,pan=(i%3-1)*.4)
both(T_OUT+4.2,pluck(note(93),2.0),.4); both(T_OUT+4.2,pluck(note(81),2.0),.3)
# echo + small room
def echo(x,d=.375,fb=.35,n=3):
    y=x.copy()
    for k in range(1,n+1): y[int(d*SR*k):]+=x[:N-int(d*SR*k)]*fb**k
    return y
ir=rng.standard_normal(int(1.1*SR))*np.exp(-np.arange(int(1.1*SR))/SR*4.5); ir/=np.abs(ir).sum()
def room(x): return x+.45*np.fft.irfft(np.fft.rfft(x,N+len(ir))*np.fft.rfft(ir,N+len(ir)))[:N]*8
L=room(echo(L)); R=room(echo(R,.4))
fade=np.minimum(1,(DUR-t)/1.5)*np.minimum(1,t/.15); out=np.stack([L*fade,R*fade],1); out/=np.abs(out).max()/.85
dest=sys.argv[1] if len(sys.argv)>1 else 'videos/00_intro/music/00_00.wav'
with wave.open(dest,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes())
print('wrote',dest)
