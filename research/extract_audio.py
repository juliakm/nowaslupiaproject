"""FLV/any video -> 16 kHz mono wav. Usage: extract_audio.py IN OUT.wav"""
import av, sys, wave
c=av.open(sys.argv[1]); print(c.streams, c.duration and c.duration/1e6)
r=av.AudioResampler(format="s16",layout="mono",rate=16000)
w=wave.open(sys.argv[2],"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(16000)
for f in c.decode(audio=0):
    for o in r.resample(f): w.writeframes(o.to_ndarray().tobytes())
w.close()
