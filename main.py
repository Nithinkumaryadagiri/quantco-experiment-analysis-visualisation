import json, math, random, statistics
def generate(n=6000,seed=5):
    rng=random.Random(seed); rows=[]
    for i in range(n):
        segment=rng.choice(["new","returning","loyal"]); treated=rng.random()<0.5
        base={"new":0.08,"returning":0.14,"loyal":0.22}[segment]
        effect={"new":0.03,"returning":0.015,"loyal":0.0}[segment]
        p=base+(effect if treated else 0)
        rows.append({"segment":segment,"treated":treated,"converted":int(rng.random()<p),"revenue":round(rng.uniform(0,120),2) if rng.random()<p else 0.0})
    return rows
def segment_effects(rows):
    out={}
    for seg in ["new","returning","loyal"]:
        t=[r["converted"] for r in rows if r["segment"]==seg and r["treated"]]
        c=[r["converted"] for r in rows if r["segment"]==seg and not r["treated"]]
        pt,pc=statistics.mean(t),statistics.mean(c)
        se=math.sqrt(pt*(1-pt)/len(t)+pc*(1-pc)/len(c))
        out[seg]={"lift":round(pt-pc,4),"ci_low":round(pt-pc-1.96*se,4),"ci_high":round(pt-pc+1.96*se,4),"n":len(t)+len(c)}
    return out
def bar(value,scale=400):
    return "#" * max(0,int(abs(value)*scale))
def render_summary(effects):
    lines=[]
    for seg,v in effects.items():
        lines.append(f"{seg:10s} lift {v['lift']:+.3f} [{v['ci_low']:+.3f}, {v['ci_high']:+.3f}] {bar(v['lift'])}")
    return lines
def interpret(effects):
    best=max(effects,key=lambda s:effects[s]["lift"])
    return f"Largest estimated lift is in the {best} segment. Check interval width and guardrails before scaling."
def run():
    rows=generate(); effects=segment_effects(rows)
    return {"rows":len(rows),"effects":effects,"visual_summary":render_summary(effects),"interpretation":interpret(effects)}
if __name__=="__main__": print(json.dumps(run(),indent=2))
