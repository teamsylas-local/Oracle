"""Plants one known mistake at a time in a copy of src/main.rt, builds each copy and runs the scenes.
Every copy except 0-correct is wrong ON PURPOSE. This tests whether the report notices a mistake. It scores nobody: not the program's author, not the
mistakes' author, not the reader. Bugs 1 to 8 are Muse's, 9 is Claude's. src/main.rt itself is never changed.
python -X utf8 -B planted.py FOLDER BUILD_SCRIPT
FOLDER gets the copies and their reports. BUILD_SCRIPT is a PowerShell script that takes -Source FILE.rt -Out FILE.exe -Fast; none is included here."""
import re, shutil, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
O = Path(__file__).resolve().parent.parent; W = Path(sys.argv[1]).resolve(); W.mkdir(parents=True, exist_ok=True)
KIT = str(Path(sys.argv[2]).resolve())
SRC = (O / "src" / "main.rt").read_text(encoding="utf-8")
eat = SRC[SRC.index("            let n = counts[cell][k];"):SRC.index("            got[i] = got_each;")]
BUGS = {
 "0-correct": [],
 "1-sequential-eating": [("            let store = food[cell][k];\n", "            let store = food[cell][k] - taken[cell][k];\n"), (eat, "            let got_each = store / 2;\n")],
 "2-spread-east": [("let nb = neighbour_square(scene.grid, cell as u64, d) as usize;", "let nb = neighbour_square(scene.grid, cell as u64, if d < 9 { 1 } else { d }) as usize;")],
 "3-waste-before-eating": [("        for creature in &mut creatures {\n            let waste = (creature.energy as u128",
                            "        for (i, creature) in creatures.iter_mut().enumerate() {\n            let waste = ((creature.energy - got[i]) as u128")],
 "4-sun-remainder": [("food[cell][k] += sun.split[k];", "food[cell][k] += if sun.split[k] > 0 { sun.per_square / 2 } else { 0 };")],
 "5-change-by-limit": [("(pop[s] as f64 - prev).abs() / prev) * 100.0", "(pop[s] as f64 - prev).abs() / 40000.0) * 100.0")],
 "6-pay-10485": [("const LIVING_COST: u64 = 10_486;", "const LIVING_COST: u64 = 10_485;")],
 "7-newcomers-half-up": [("let want = pop_before * pct / 100;", "let want = (pop_before * pct + 50) / 100;")],
 "9-claude-dies-too-early": [("            if creature.energy >= LIVING_COST {", "            if creature.energy >= 50 * LIVING_COST {")],
 "8-g4-as-g0": [("    if v > 3 {\n", "    if v > 4 {\n"), ("    Ok(v)\n}\n\nfn parse_energy", "    Ok(v % 4)\n}\n\nfn parse_energy")],
}
for f in [*(O / "scenes").glob("*.txt")]: shutil.copy(f, W)
(W / "g4.txt").write_text(re.sub(r"(?m)^start = .*", "start = g4:200", (W / "good.txt").read_text(encoding="utf-8")), encoding="utf-8")
SCENES = ["hand", "hand2", "spread", "limit", "newcomers", "good", "bad", "early", "g4"]

BUILD = threading.Lock()


def make(item):
    """Build one copy, then run every scene. One build at a time (a fast build reserves about 9 GB); the runs go on next to it."""
    name, edits = item
    code = SRC
    for a, b in edits:
        assert code.count(a) == 1, (name, code.count(a), a)
        code = code.replace(a, b)
    (W / f"{name}.rt").write_text(code, encoding="utf-8", newline="\n"); exe = W / f"{name}.exe"
    with BUILD:
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", KIT, "-Source", str(W / f"{name}.rt"), "-Out", str(exe), "-Fast"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    if r.returncode: return name, None, (r.stdout + r.stderr)[:1500]
    out = {s: subprocess.run([str(exe), f"{s}.txt"], cwd=W, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300).stdout.decode("utf-8") for s in SCENES}
    return name, out, ""


with ThreadPoolExecutor(3) as pool: results = list(pool.map(make, BUGS.items()))
if results[0][1] is None: raise SystemExit("the correct copy did not build:\n" + results[0][2])
base = {s: t.splitlines() for s, t in results[0][1].items()}
main = lambda Q: [x for x in Q if not x.startswith("    step ")]
for name, out, err in results:
    print(f"\n##### {name}")
    if out is None: print("BUILD FAILED", err); continue
    for s in SCENES:
        (W / f"{name}.{s}.out").write_text(out[s], encoding="utf-8")
        L = out[s].splitlines()
        if name == "0-correct": print(s, "|", L[0]); continue
        if L == base[s]: print(f"[{s}] identical"); continue
        A, B = main(base[s]), main(L)
        new = [x.strip() for x in B if x not in A]
        print(f"[{s}] first line: {A[0]}  ->  {B[0]}; {len(new)} lines differ")
        for x in new[:40]: print("     ", re.sub(r" {2,}", "  ", x)[:190])
