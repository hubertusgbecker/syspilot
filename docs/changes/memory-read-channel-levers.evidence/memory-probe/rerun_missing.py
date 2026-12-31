import json, collections, concurrent.futures as cf, probe2
rows=[json.loads(l) for l in open('/tmp/memprobe/results_rules.jsonl')]
have=collections.Counter((r['variant'],r['cond']) for r in rows if r.get('valid'))
jobs=[]
for v in ('r0','r2'):
    for c in ('cold','none','plain'):
        for i in range(10-have.get((v,c),0)): jobs.append((v,c,200+i))
print('rerun jobs',len(jobs),flush=True)
with cf.ThreadPoolExecutor(5) as ex: res=list(ex.map(probe2.trial,jobs))
print('done valid=',sum(bool(r.get('valid')) for r in res),'of',len(res))
