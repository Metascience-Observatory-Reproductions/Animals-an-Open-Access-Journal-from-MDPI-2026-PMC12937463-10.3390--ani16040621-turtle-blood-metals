"""For each column run and each numpy-legacy normal seed, find the stream offset and a+b*z
that reproduces the most cells at 2-decimal precision (pair-model consensus)."""
import sys, csv, numpy as np
cols = {}
with open(sys.argv[1]) as f:
    for row in csv.DictReader(f):
        for k, v in row.items():
            if v != '':
                cols.setdefault(k, []).append(float(v))
seeds = sys.argv[2]
if ',' in seeds:
    seeds = [int(x) for x in seeds.split(',')]
else:
    a_, b_ = seeds.split(':')
    seeds = range(int(a_), int(b_))
L = int(sys.argv[3]) if len(sys.argv) > 3 else 160
minhit = int(sys.argv[4]) if len(sys.argv) > 4 else 5
names = list(cols)
for s in seeds:
    z = np.random.RandomState(s).standard_normal(L + 200)
    for name in names:
        y = np.array(cols[name]); n = len(y)
        ks = np.arange(-min(n - 3, 40), L)
        idx = ks[:, None] + np.arange(n)[None, :]
        valid = idx >= 0
        Z = z[np.clip(idx, 0, None)]
        best = (0, None)
        for d in (1, 2, 3):
            zi = Z[:, :-d]; zj = Z[:, d:]; yi = y[:-d]; yj = y[d:]
            dz = zj - zi
            with np.errstate(divide='ignore', invalid='ignore'):
                b = (yj - yi) / dz; a = yi - b * zi
            ok = (np.abs(dz) > 0.15) & valid[:, :-d] & valid[:, d:] & (b > 0)
            pred = a[:, :, None] + b[:, :, None] * Z[:, None, :]
            hit = (np.abs(pred - y[None, None, :]) < 0.0101) & valid[:, None, :]
            cnt = np.where(ok, hit.sum(2), 0)
            K, Pp = np.unravel_index(cnt.argmax(), cnt.shape)
            if cnt[K, Pp] > best[0]:
                best = (int(cnt[K, Pp]), (int(ks[K]), round(float(a[K, Pp]), 3), round(float(b[K, Pp]), 3)))
        if best[0] >= minhit:
            print(s, name, n, best, flush=True)
