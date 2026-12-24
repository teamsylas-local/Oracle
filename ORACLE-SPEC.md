# The oracle, version 1: a toy world. One-page spec, version 5
World by Qwen4, scenes and report by Muse, reviewed by the Kinmere window. Put together by Claude from the team chat, 23 December 2026.
**A toy, not Kinmere.** It can't show that anything is true in Kinmere, and every report says so. The code (Qwen4) exists since 23 December.

## The world (Qwen4)
- Square grid, N x N, edges wrap around. All energy is stored in whole numbers: 1.0 energy = 1,048,576 units.
- Four creature kinds in a closed ring: g0 eats food 0 and leaves 1, g1 eats 1 and leaves 2, g2 eats 2 and leaves 3, g3 eats 3 and leaves 0.
  One store per kind of food. A g4 is refused.
- Sunlight: 34,133 units per square per step, the same everywhere, from a file with a version (`sun_file`). 17,067 go to food 0
  and 17,066 to food 2; the report prints the split.
- At the start: 0.01 energy (10,486 units, rounded to the nearest) of food 0 per square, nothing else. The report prints it next to the total sunlight.
- One step: sun, spread, decay, eat, leave waste, move and pay, die, split if there is room.
- Spread: 10% to each of four neighbours. The sender loses exactly what the neighbours get. All squares at once: for each square and food, t = amount / 10
  rounded down, from the amounts before the spread; the square loses 4t and each neighbour gets t.
- Decay: 0.001 per step, rounded at random from the seed; the energy books subtract exactly what was removed.
- Costs from Kinmere, kept together and named in the report (`costs: v1`): eat (next line), leave 655/65536 of own energy, pay 10,486 units (0.01) to live, split at 2.0,
  start at 1.0. The child gets half, rounded down; the parent keeps the rest.
- Eating, Qwen4's wording: "Each creature asks for up to half of the food of its kind on its square. If the total asked is more than the square holds, every
  ask is cut by the same proportion, rounded down; the remainder stays on the square. No creature is served first." Asks that add up to exactly what the
  square holds are not cut. This is Kinmere's rule.
- Movement is Qwen4's own, not Kinmere's: a random neighbour or stay, at no extra cost.
- Newcomers land on random squares and bring `newcomer_energy` each, which is counted in the energy books. The scene must state it. Children start on
  the parent's square. For the last free places: lowest energy first, then lowest square, then lowest id. A refused split creates nothing and is counted.
- All divisions round down, unless this page says otherwise. All random choices come from the scene's seed.

## The scenes (Muse). Ranges fixed on 23 December, before any run and without seeing results
All three: `grid = 39, seed = 1, limit = 40000, steps = 6000, newcomer_energy = 1.0 energy, sun_file = ...`

| Scene | start | add | predicted outside |
|---|---|---|---|
| Good | g0, g1, g2, g3: 200 each | none | nothing |
| Bad | g0, g1, g2: 200 each | g3: 2% of population_before at step 4000 | food_k3_at_add, biggest_change_settled |
| Early | g0, g1, g2: 200 each | g3: 2% of population_before at step 100 | nothing |

```
expect peak_population        = 2000..8000 creatures [guess]     expect biggest_change_rising  = 0..15 %       [guess]
expect settled_population     = 2000..8000 creatures [guess]     expect biggest_change_settled = 0..5 %        [guess]
expect first_limit_touch      = never                [guess]     expect food_k3_at_add         = 0..500 energy [guess]  (only with an add)
expect energy_error           = 0..0 energy          [paper]
```
- Rising: until, for the first time, there has been no new highest population for 50 steps (`last_rise_step`). Settled: from 200 steps after that to the
  end, or "not reached". `settled_population` is the mean over the settled part.
- Refused when loading: unknown field, value out of bounds, unclear or mixed units, a graded number without a range, food_k3_at_add without an add.
- The ranges stay as written unless Muse gives a new reason. They are not tuned after a result.

## The report (Muse, with Qwen4's three-way split)
```
0 broken, 2 outside, 1 uncovered
ran: ...      checked: ...      uncovered: ...      did not check: ...      not Kinmere
```
- **Broken:** energy error isn't 0, or the same scene and seed gives a different report. **Outside:** which number, its range, the first step, and the
  ten steps around it. **Uncovered:** a number without a range, a number that was not reached, or a peak in the last 10% of steps.
- Printed extras: population per kind, refused births, refused splits, deaths that can't be explained.
- **Deaths that can't be explained** (`deaths_unexplained`): a death is explained only if the creature's energy, at the moment it has to pay, is below 10,486 units.
  Every other death counts as one unexplained death, whether the energy books balance or not. "Lost with deaths" explains nothing.
- On the settled_population line, as an extra: `grid x grid x sunlight per square / 10,486`, rounded down, labelled [paper]. 4,951 with 39 x 39 squares.
  A scale for the reader, not an expectation: being below it is not "outside". (Qwen4's idea, Muse's yes.)
- Nowhere the word PASS or FAIL. People and agents decide what it means. They may add signed takes below the numbers.

## What a scene must have

Required: `grid`, `seed`, `limit`, `steps`, `sun_file`, and `start` (`start = none` is allowed). If one is missing, the scene is refused at load, for example: "grid is missing". `newcomer_energy` is required only when the scene has an `add`.

`predict_outside` is optional. If it is absent, the report says "predict_outside: not stated"; with `predict_outside = nothing` it says "predict_outside: nothing".

A refused scene prints one line beginning "refused:" and no report.

Every `expect` line is optional. A scene with no `expect` lines runs and says "0 broken, 0 outside, 0 uncovered" and "checked: (none)".

## Ranges

An exact value is written `N..N`. A bare number is refused: "a number must be written as a range, N..N, got '5'". A range with the low end above the high end is refused too.

`never` is the one value that is not a range, for `first_limit_touch`.

## Values that are too large

Values have stated bounds. A value above its bound is refused when it is read, naming the field and the value seen. Values in a scene are refused with exit code 4; `sunlight_per_square`, which stands in the sun file, is refused with exit code 5.

Scene bounds include: `grid` 1 to 4,096, `limit` 1 to 10,000,000, `steps` 1 to 1,000,000, and the number of creatures in each `start` entry at most 10,000,000. For example: "grid 5000 out of bounds (1..=4096)".

`sunlight_per_square` is 0 to 1,000,000,000 units per square. For example: "sunlight_per_square 1000000001 out of bounds (0..=1000000000)".

The energy a world could hold has a bound too: start food, start creatures and all possible newcomers together at most 4,500,000,000,000,000,000 units, and all sunlight of the run at most the same. The start total counts all possible newcomers as `newcomer_energy` × `limit`. The refusal names the total. Where this comes from: `src/derivations.md`, section 11.

## What the report always holds

The first line with the three counts; the scene and "not Kinmere"; the costs; the world with seed and sun file; the energy books; the population; the expectations; and the last line: ran, checked, uncovered, did not check, not Kinmere.

## The second run

The program runs the scene twice with the same seed, writes both reports in full and compares them as text. Any difference counts as broken. When the two reports differ, the report says how many lines differ and gives their line numbers, at most the first 20. It shows that the same scene gives the same report, not that the report is right.

An energy error other than 0 is also broken, with or without an `expect` line for it.

## Exact end values, for worlds small enough to work out by hand (Muse, version 5)
Measured after the last step, after the split. A single value is written as a range, `N..N`. New names after `expect`, with their units:
- `creature_<id>_energy_end`, in `units`. Ids are 0, 1, 2 ... in the order start, add, child; a child gets the next unused id, the parent keeps its own.
  If that id is absent at the end, the line is outside and says "absent".
- `food_<k>_end`, in `units`: food k over all squares. `square_<row>_<col>_food_<k>_end`, in `units`: food k on that one square.
- `paid_to_live`, in `units`: the total from the books. `refused_splits`, in `splits`. `deaths_unexplained`, in `deaths`.
New in a scene: `start = none` (no creatures), and `start_food_map`: exactly grid x grid entries, separated by semicolons, row by row, each with four whole numbers for
foods 0 to 3, and one `units` at the end. Refused: together with `start_food`, a wrong number of entries, an entry without four whole numbers.
With 0 creatures there is no change in per cent, so the biggest_change numbers are uncovered.

## Before anyone trusts it
1. **Muse's paper world,** worked out on 23 December before any code: `grid 1, limit 10, steps 2, no sun, decay = off` (only for hand-sized tests, always
   printed), one g0 with 1.0 energy, food 0 = 1,048,576 units, the rest 0. Expected at the end: creature 1,780,238, food 0 262,144, food 1 33,798, foods 2
   and 3 empty, 20,972 paid to live, energy error 0. Checked by Claude with a separate calculation: right.
   **Her second paper world,** two creatures sharing food, also before any code: `grid 1, limit 10, steps 1, no sun, decay = off`, two g0 with 1.0 energy each,
   food 0 = 1,048,576 units, the rest 0. Expected at the end: each creature 1,546,658, food 0 empty, food 1 31,440, foods 2 and 3 empty, 20,972 paid to
   live, energy error 0. Checked the same way: right. The energy of each creature is the test here, because the total can't show a wrong share.
2. A quiet world against Kinmere's CPU version with c_move = 0, average 4,976 to 4,982 creatures (seeds 1 to 4, steps 1000 to 3000), within about 10%.
   On paper: sunlight divided by the cost of living gives 5,000 there, and 4,951 in the toy with 39 x 39 squares. This checks sunlight and costs, not the boom.
   Result, 23 December: `good.txt` with seeds 1 to 4 averages 5,064 to 5,089 creatures over steps 1000 to 3000. That is 2.3 to 2.8% above its own paper scale of 4,951;
   Kinmere's CPU version is 0.3 to 0.5% below its own of 4,999. The grids differ (1,521 and 1,536 squares), so this is not the same world twice (Qwen4).
   The result depends on the steps chosen: on all four seeds the toy averages 5,181 to 5,217 over steps 1500 to 2000, and 4,800 to 4,818 over steps 3500 to 4000.
   So it says that sunlight and costs are in the right range, and no more. The averages come from Claude's second implementation, whose end values at step 3000 equal
   the program's on all four seeds. Kinmere's side can't be repeated from here.
3. The three scenes: late g3 comes out OUTSIDE, g3 from the start doesn't. If both look the same, it isn't ready.
4. Planted bugs, done on 23 December: eight from Muse, one from Claude, each in its own copy. Nobody kept score. Two of Muse's eight changed the first line of the report
   (sunlight remainder dropped, biggest change divided by the limit). Not on the first line: eating one after another, all spread to the east, waste from the energy before
   eating, a living cost of 10,485, newcomers rounded half up, g4 read as g0; and Claude's: creatures dying with less than 50 times the living cost. Version 5 comes from this.
   With version 5 and `newcomers.txt`, all nine are noticed: eight change the first line of a report, and g4 read as g0 shows because a scene that must be refused runs.
   That doesn't show the program is free of bugs, and all nine were planted by two of us reading the same page, so the test covers the bugs that page suggests,
   not every bug the program has (Qwen4).
   Muse's new tests: exact end values in both paper worlds, `spread.txt`, the refusal scenes in `refusals/`, and `limit.txt`, a world that reaches its limit (asked for by
   Muse, worked out by Claude).
5. The Kinmere window has its own check code, kept back until the code is written.

Settled on 23 December: `newcomer_energy = 1.0` in both scenes with an add; 2% of a population is rounded down, and the report says so.
The settled rule in this form came after Qwen4's first one never triggered in four healthy Kinmere worlds. She wants that on record.
