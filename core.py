"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    cps=number(d["max_cps"],1,100); width=integer(d["max_chars_line"],1,200); lines=integer(d["max_lines"],1,10)
    mind=integer(d["min_duration_ms"],1); maxd=integer(d["max_duration_ms"],mind)
    cues=sequence(d["cues"])
    if not cues: raise ValueError("empty cues")
    last_end=0; flags=[]
    for i,c in enumerate(cues):
        start=integer(c["start_ms"],0); end=integer(c["end_ms"],start+1)
        if not isinstance(c["text"],str) or not c["text"].strip(): raise ValueError("empty caption")
        ls=c["text"].splitlines(); dur=end-start; reasons=[]
        if start<last_end: reasons.append("overlap")
        last_end=max(last_end,end)
        if not mind<=dur<=maxd: reasons.append("duration")
        if len(ls)>lines: reasons.append("lines")
        if any(len(l)>width for l in ls): reasons.append("line_length")
        if sum(len(l) for l in ls)*1000/dur>cps: reasons.append("reading_speed")
        if reasons: flags.append({"cue":i,"reasons":reasons})
    return {"needs_review":bool(flags),"flags":flags}
