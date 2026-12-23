"""Trim and clean a voice recording to match the others.
Usage: clean_audio.py IN OUT.mp3 START END [TARGET_DB]
Cuts START..END seconds, removes rumble and steady background noise, evens out the level,
then sets speech loudness to TARGET_DB (default -16.8, the average of the 2006 recordings)."""
import sys, av, av.filter, numpy as np
from fractions import Fraction
src,dst,t0,t1=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); target=float(sys.argv[5]) if len(sys.argv)>5 else -16.8
R=44100
c=av.open(src); r=av.AudioResampler(format='flt',layout='mono',rate=R)
x=np.concatenate([o.to_ndarray().reshape(-1) for f in c.decode(audio=0) for o in r.resample(f)])[int(t0*R):int(t1*R)]
def run(x,chain):
    g=av.filter.Graph(); a=g.add_abuffer(format='flt',sample_rate=R,layout='mono'); prev=a
    for name,arg in chain: n=g.add(name,arg); prev.link_to(n); prev=n
    s=g.add('abuffersink'); prev.link_to(s); g.configure()
    out=[]; step=4096
    for i in range(0,len(x),step):
        fr=av.AudioFrame.from_ndarray(x[i:i+step].reshape(1,-1).astype(np.float32),format='flt',layout='mono'); fr.sample_rate=R; fr.pts=i; fr.time_base=Fraction(1,R)
        g.push(fr)
        while True:
            try: out.append(g.pull().to_ndarray().reshape(-1))
            except (av.BlockingIOError, av.EOFError, BlockingIOError, EOFError): break
    g.push(None)
    while True:
        try: out.append(g.pull().to_ndarray().reshape(-1))
        except Exception: break
    return np.concatenate(out)
d=len(x)/R
y=run(x,[('highpass','f=80'),('afftdn','nr=24:nf=-46:tn=1'),('agate','threshold=0.02:ratio=3:range=0.25:attack=5:release=250'),('acompressor','threshold=-24dB:ratio=3:attack=10:release=200'),('afade',f't=in:d=0.15'),('afade',f't=out:st={d-0.5:.2f}:d=0.5')])
y=y[:len(x)]
def speech_db(z):
    f=z[:len(z)//4410*4410].reshape(-1,4410); e=np.sqrt((f**2).mean(1)); s=e[e>np.percentile(e,40)]; return 20*np.log10(np.sqrt((s**2).mean()))
y=y*10**((target-speech_db(y))/20); y=np.clip(y,-0.89,0.89)
f=y[:len(y)//4410*4410].reshape(-1,4410); e=np.sqrt((f**2).mean(1))
print('length %.1fs, speech %.1f dB, floor %.1f dB, peak %.2f'%(len(y)/R,speech_db(y),20*np.log10(np.percentile(e,5)+1e-9),np.abs(y).max()))
o=av.open(dst,'w'); st=o.add_stream('libmp3lame',rate=R); st.bit_rate=96000; st.layout='mono'
for i in range(0,len(y),1152):
    fr=av.AudioFrame.from_ndarray(y[i:i+1152].reshape(1,-1).astype(np.float32),format='flt',layout='mono'); fr.sample_rate=R; fr.pts=i
    for p in st.encode(fr): o.mux(p)
for p in st.encode(): o.mux(p)
o.close()
