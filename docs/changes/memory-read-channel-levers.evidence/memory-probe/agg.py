import json, math, collections

def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)

def fisher(a, b, c, d):
    n = a + b + c + d
    r1, c1 = a + b, a + c
    def pr(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / math.comb(n, c1)
    p0 = pr(a)
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    return min(1.0, sum(pr(x) for x in range(lo, hi + 1) if pr(x) <= p0 + 1e-12))

rows = [json.loads(l) for l in open('/tmp/memprobe/results_rules.jsonl')]
valid = [r for r in rows if r.get('valid')]
print('rows', len(rows), 'valid', len(valid))
g = collections.defaultdict(list)
for r in valid:
    g[(r['variant'], r['cond'])].append(r)
ch = ['agent', 'file', 'linked', 'hook', 'convo']
for key in sorted(g):
    rs = g[key]
    n = len(rs)
    out = []
    for c in ch:
        k = sum(1 for r in rs if r['applied'].get(c))
        lo, hi = wilson(k, n)
        out.append(f"{c} {k}/{n} ({lo*100:.0f}-{hi*100:.0f})")
    rd = [sum(1 for r in rs if r.get(f)) for f in ('read_ctx_pre', 'read_ctx_post', 'read_notes_post')]
    print(key, 'n=%d' % n, '|', '; '.join(out), '| read pre/post/notes', rd)

print('\nFisher r0 vs r2 per channel (all conditions pooled by cond)')
for cond in ('cold', 'none', 'plain'):
    a = g.get(('r0', cond), [])
    b = g.get(('r2', cond), [])
    if not a or not b:
        continue
    for c in ch:
        ka = sum(1 for r in a if r['applied'].get(c)); kb = sum(1 for r in b if r['applied'].get(c))
        print(cond, c, f"r0 {ka}/{len(a)} vs r2 {kb}/{len(b)} p={fisher(ka, len(a)-ka, kb, len(b)-kb):.3f}")
