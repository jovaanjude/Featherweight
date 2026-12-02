import json,os,sys
H=os.path.expanduser('~')
COLS=['date','vendor','amount','category','note']
def load(p): return json.load(open(p))
seeds=[(s,f'{H}/fight-cards/seed-{s}/fight-card.json','~/fight-cards (submitted)') for s in (12345,777,4242)]
seeds+=[(s,f'{H}/fight-lab/results/seed-{s}/fight-card.json','~/fight-lab') for s in (1001,2002,3003,5005)]
out=['# Lab results','','All runs: ROWS=50, PRESET=medium, same machine (RTX 5050 8 GB, WSL2). Team = `team.yml` (sha `af3db576ca23`) unless noted.','']
out+=['## A) Seed table','','| Seed | Ours | Stock | Delta | Broken (ours/stock) | Dup kept (ours/stock) | Junk kept (ours/stock) | Seconds (ours/stock) | Source |','|---|---|---|---|---|---|---|---|---|']
deltas=[];ours=[];stock=[];percol=[];missing=[]
for s,p,src in seeds:
    if not os.path.exists(p): missing.append(s); out.append(f'| {s} | missing | | | | | | | {src} |'); continue
    d=load(p); t,k=d['team'],d['stock']
    assert d['dataset']['rows']==50 and d['dataset']['preset']=='medium'
    dl=round(t['repair_pct']-k['repair_pct'],1); deltas.append(dl); ours.append(t['repair_pct']); stock.append(k['repair_pct'])
    out.append(f"| {s} | {t['repair_pct']}% | {k['repair_pct']}% | {dl:+.1f} | {t['broken']} / {k['broken']} | {t['dup_kept']} / {k['dup_kept']} | {t['junk_kept']} / {k['junk_kept']} | {t['seconds']:.0f} / {k['seconds']:.0f} | {src} |")
    percol.append((f'seed {s}',d))
n=len(deltas)
out+=['',f"**Average ours {sum(ours)/n:.1f}%, average stock {sum(stock)/n:.1f}%, average delta {sum(deltas)/n:+.1f}, worst delta {min(deltas):+.1f}, seeds won {sum(1 for x in deltas if x>0)}/{n}.**",'']
full=load(f'{H}/fight-cards/seed-12345/fight-card.json')
variants=[('full team','(submitted card)',full)]
for v in ['no-collapse','no-junk','no-amount','no-vendor','no-category','no-date','no-note','batch4']:
    p=f'{H}/fight-lab/results/ablation/{v}/fight-card.json'
    variants.append((v,'',load(p) if os.path.exists(p) else None))
out+=['## B) Ablation (seed 12345)','','| Variant | Net repair | Change vs full team | Column(s) that dropped | Broken | Dup/junk kept | Seconds | Stock in same run |','|---|---|---|---|---|---|---|---|']
ft=full['team']
for v,_,d in variants:
    if d is None: out.append(f'| {v} | missing | | | | | | |'); missing.append(v); continue
    t=d['team']
    drops=[f"{c} {ft['per_column_repair_pct'][c]:.0f}->{t['per_column_repair_pct'][c]:.0f}" for c in COLS if t['per_column_repair_pct'][c] < ft['per_column_repair_pct'][c]-0.05]
    ch='—' if v=='full team' else f"{t['repair_pct']-ft['repair_pct']:+.1f}"
    out.append(f"| {v} | {t['repair_pct']}% | {ch} | {', '.join(drops) or 'none'} | {t['broken']} | {t['dup_kept']} / {t['junk_kept']} | {t['seconds']:.0f} | {d['stock']['repair_pct']}% |")
    if v!='full team': percol.append((f'ablation {v}',d))
out+=['','SUMMARY_PLACEHOLDER','']
out+=['## C) Per-column repair rates, every run','','| Run | Team | date | vendor | amount | category | note | Stock date | vendor | amount | category | note |','|---|---|---|---|---|---|---|---|---|---|---|---|']
percol.insert(len(seeds)-len([m for m in missing if isinstance(m,int)]),('ablation full team (= seed 12345)',full))
for name,d in percol:
    t,k=d['team']['per_column_repair_pct'],d['stock']['per_column_repair_pct']
    out.append(f"| {name} | {d['team']['name']} | "+' | '.join(f'{t[c]:.1f}' for c in COLS)+' | '+' | '.join(f'{k[c]:.1f}' for c in COLS)+' |')
open(f'{H}/fight-lab/RESULTS.md','w').write('\n'.join(out)+'\n')
print('missing:',missing)
