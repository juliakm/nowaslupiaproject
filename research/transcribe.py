"""Transcribe recordings locally. Usage: transcribe.py LANG FILE..."""
import json, sys, pathlib, subprocess, tempfile, wave
import numpy as np
from faster_whisper import WhisperModel
def load(f):
    # macOS afconvert -> 16 kHz mono wav -> float array
    w=tempfile.mktemp(suffix=".wav")
    subprocess.run(["afconvert","-f","WAVE","-d","LEI16@16000","-c","1",f,w],check=True)
    with wave.open(w) as h: a=np.frombuffer(h.readframes(h.getnframes()),dtype=np.int16)
    return a.astype(np.float32)/32768
lang=None if sys.argv[1]=="auto" else sys.argv[1]
m=WhisperModel("large-v3-turbo",device="cpu",compute_type="int8")
for f in sys.argv[2:]:
    s,i=m.transcribe(load(f),language=lang,condition_on_previous_text=False,word_timestamps=True,hotwords='Nowa Slupia, Fruchtman, Opatow')
    out=[dict(start=round(x.start,2),end=round(x.end,2),text=x.text.strip(),logprob=round(x.avg_logprob,2)) for x in s]
    n=pathlib.Path(f).stem
    json.dump(out,open(f"research/{n}.json","w"),indent=1,ensure_ascii=False)
    print("##",n,i.language)
    for o in out: print(o["start"],o["logprob"],o["text"],flush=True)
