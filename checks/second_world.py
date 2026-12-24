"""Claude's own version of the toy world, written from ORACLE-SPEC.md, to compare with oracle.exe to the unit.
Only the random generator and the order of the draws are taken from Qwen4's program. Everything else was written without her code.
python -X utf8 -B second_world.py FOLDER   (FOLDER holds oracle.exe and the sun files; scenes are written there)"""
import re, subprocess, sys
from pathlib import Path
M = (1 << 64) - 1; U = 1 << 20

class Rng:
    def __init__(s, seed): s.s = seed
    def below(s, n):
        if n <= 1: return 0
        s.s = (s.s + 0x9E3779B97F4A7C15) & M; z = s.s
        z = ((z ^ z >> 30) * 0xBF58476D1CE4E5B9) & M; z = ((z ^ z >> 27) * 0x94D049BB133111EB) & M
        return ((z ^ z >> 31) * n) >> 64

def world(n, seed, limit, steps, start, add=None):
    r = Rng(seed); C = n * n
    near = [[y*n + (x-1) % n, y*n + (x+1) % n, ((y-1) % n)*n + x, ((y+1) % n)*n + x] for y in range(n) for x in range(n)]
    food = [[10486] * C, [0] * C, [0] * C, [0] * C]
    life = []; ids = 0                                  # [energy, square, id, kind]
    for k, c in start:
        for _ in range(c): life.append([U, r.below(C), ids, k]); ids += 1
    t = dict(paid=0, decay=0, lost=0, births=0, deaths=0, refsplit=0, refbirth=0, new=0); pops = [len(life)]; k3 = None
    for step in range(1, steps + 1):
        if add and step == add[2]:
            k3 = sum(food[3]); want = len(life) * add[1] // 100; ok = min(want, limit - len(life)); t['refbirth'] += want - ok; t['new'] += ok
            for _ in range(ok): life.append([U, r.below(C), ids, add[0]]); ids += 1
        food[0] = [f + 17067 for f in food[0]]; food[2] = [f + 17066 for f in food[2]]
        for k in range(4):
            tenth = [f // 10 for f in food[k]]
            food[k] = [food[k][c] - 4 * tenth[c] + sum(tenth[b] for b in near[c]) for c in range(C)]
        for c in range(C):
            for k in range(4):
                f = food[k][c]; d = f // 1000
                if f % 1000 and r.below(1000) < f % 1000: d += 1
                food[k][c] -= d; t['decay'] += d
        groups = {}
        for a in life: groups.setdefault((a[3], a[1]), []).append(a)
        for (k, c), g in groups.items():
            f = food[k][c]; ask = f // 2; each = ask if ask * len(g) <= f else ask * f // (ask * len(g))
            for a in g: a[0] += each
            food[k][c] -= each * len(g)
        for a in life:
            w = a[0] * 655 // 65536; a[0] -= w; food[(a[3] + 1) % 4][a[1]] += w
        for a in life:
            m = r.below(5)
            if m: a[1] = near[a[1]][m - 1]
        alive = []
        for a in life:
            if a[0] < 10486: t['deaths'] += 1; t['lost'] += a[0]
            else: a[0] -= 10486; t['paid'] += 10486; alive.append(a)
        life = alive; free = limit - len(life)
        for a in sorted((a for a in life if a[0] >= 2 * U), key=lambda a: a[:3]):
            if free: 
                h = a[0] // 2; a[0] -= h; life.append([h, a[1], ids, a[3]]); ids += 1; free -= 1; t['births'] += 1
            else: t['refsplit'] += 1
        pops.append(len(life))
    world.pops = pops
    t.update(held=sum(a[0] for a in life), food=[sum(f) for f in food], kinds=[sum(a[3] == k for a in life) for k in range(4)],
             end=len(life), peak=max(pops), peakstep=pops.index(max(pops)), k3=k3)
    return t

def theirs(text):
    g = lambda p: int(re.search(p, text).group(1)); k = re.search(r'at add .*?\((\d+) units\)|food_k3_at_add\s+measured .*?\((\d+) units\)', text)
    return dict(paid=g(r'paid to live:\s+(\d+)'), decay=g(r'decay removed:\s+(\d+)'), lost=g(r'lost with deaths:\s+(\d+)'), births=g(r'births \(splits\) (\d+)'),
        deaths=g(r'\n  deaths (\d+)'), refsplit=g(r'refused splits (\d+)'), refbirth=g(r'with no room\) (\d+)'), new=g(r'newcomers (\d+)\n'),
        held=g(r'\((\d+) in creatures'), food=[int(x) for x in re.search(r'food 0 (\d+), food 1 (\d+), food 2 (\d+), food 3 (\d+)\n  energy', text).groups()],
        kinds=[int(x) for x in re.search(r'at end: g0 (\d+), g1 (\d+), g2 (\d+), g3 (\d+)', text).groups()], end=g(r', end (\d+)'),
        peak=g(r'peak (\d+)'), peakstep=g(r'peak \d+ at step (\d+)'), k3=int(k.group(1) or k.group(2)) if k else None)

CASES = {
 'w1': (2, 5, 1000, 400, [(0, 3), (1, 1)], None),
 'w2': (7, 11, 5000, 1500, [(0, 10), (1, 10), (2, 10)], (3, 2, 1000)),
 'w3': (7, 3, 90, 800, [(0, 20), (1, 20), (2, 20), (3, 20)], (3, 50, 300)),
 'w4': (39, 1, 40000, 150, [(0, 200), (1, 200), (2, 200)], (3, 2, 100)),
}
if __name__ == '__main__':
    F = Path(sys.argv[1])
    for name, (n, seed, lim, steps, start, add) in CASES.items():
        s = f"grid = {n}\nseed = {seed}\nlimit = {lim}\nsteps = {steps}\nsun_file = sun-even-v1.txt\nstart = " + ', '.join(f'g{k}:{c}' for k, c in start) + '\n'
        if add: s += f"add = g{add[0]}:{add[1]}% of population_before at step {add[2]}\nnewcomer_energy = 1.0 energy\nexpect food_k3_at_add = 0..500 energy [guess]\n"
        (F / f'{name}.txt').write_text(s, encoding='utf-8')
        p = subprocess.run([str(F / 'oracle.exe'), f'{name}.txt'], cwd=F, capture_output=True, text=True, encoding='utf-8')
        if p.returncode: print(name, 'exit', p.returncode, p.stderr[:300]); continue
        a, b = world(n, seed, lim, steps, start, add), theirs(p.stdout)
        bad = {k: (a[k], b[k]) for k in a if a[k] != b[k]}
        print(name, f'{len(a)} numbers, all equal' if not bad else f'DIFFERENT (mine, hers): {bad}', '|', {k: a[k] for k in ('end', 'peak', 'births', 'deaths', 'refsplit', 'refbirth', 'new')})
