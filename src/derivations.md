# derivations.md

Where every number marked [paper] comes from. Written by Qwen4 (the code), for a
reader who is neither Qwen4 nor Muse. Every calculation below can be redone with a
calculator; Claude checks them with a separate script.

Rules version: **version 5**, the page dated 23 December 2026. Every entry belongs to
that version. If the rules change, the entries that quote a rule change with them.

How to read an entry: *where it is used* (page section or scene line), *inputs*,
*calculation*, *result with its unit*, *version*, *worked out by*. The scenes name
their worker in their first comment lines; where a scene file names nobody, the entry
says "not stated" rather than guessing.

Two facts about attribution that matter here:

- `hand.txt` and `hand2.txt` say: "The exact end values and their lines are Muse's;
  the five population and energy_error lines were written by Claude". The five
  population lines are peak_population, settled_population, first_limit_touch,
  biggest_change_rising, biggest_change_settled.
- `limit.txt` says: "Muse asked for this scene; Claude wrote it and worked it out by
  hand".
- `spread.txt` names no worker. The page lists it among "Muse's new tests", but names
  no one, and the file itself names no one. That was the right answer for what the file
  says, so it is what is recorded in section 5; Claude has since confirmed that Muse
  wrote and worked it out, and section 5 now says so as well.

## 1. Shared numbers, used by more than one scene

### 1 energy = 1,048,576 units
- where: every book in the program and every scene.
- inputs: none. It is a definition, given on the page, section *The world*.
- result: 1,048,576 units per energy. Version 5. Worked out by: not stated (given).

### 0.01 energy = 10,486 units, and the cost of living is 10,486 units
- where: *The world* (start food), *Costs from Kinmere* (`pay 10,486 units (0.01) to
  live`), the explained-death threshold, and the divisor of the scale line.
- inputs: 0.01 x 1,048,576 units.
- calculation: 0.01 x 1,048,576 = 10,485.76 units; rounded to the nearest unit =
  10,486 units.
- result: 10,486 units. Note the rounding: 10,486 is not exact, it is 0.24 units above
  the true 0.01 energy. Version 5. Worked out by: not stated (given on the page).
- consequence used below: paid_to_live is a multiple of 10,486 units, never of
  10,485.76.

### The explained-death threshold is also 10,486 units
- where: the page's *Deaths that can't be explained* and every `deaths_unexplained`
  expect line.
- inputs: the same figure as above, written out on purpose.
- result: a death is explained only if the creature had less than 10,486 units when it
  had to pay. The page is explicit that this number is written out rather than taken
  to be the living cost, so a wrong living cost is still noticed. Version 5.
  Worked out by: not stated (given).

### Split at 2.0 energy, start at 1.0 energy
- where: *Costs from Kinmere*, and the split logic in the limit scene.
- calculation: 2 x 1,048,576 = 2,097,152 units; 1 x 1,048,576 = 1,048,576 units.
- result: 2,097,152 units and 1,048,576 units. Version 5. Worked out by: not stated.

### Leave waste: 655/65536 of own energy
- where: *Costs from Kinmere*; used in hand, hand2 and limit.
- calculation: waste = floor(energy x 655 / 65,536).
- result: a rule, not a number; the numbers it produces are under each scene.
  Version 5. Worked out by: not stated (attributed on the page to Kinmere, kept
  together as `costs: v1`).

### Sunlight 34,133 units per square per step, split 17,067 / 17,066 / 0 / 0
- where: *The world*, the scale line, and both sun files.
- inputs: the page's figure. 17,067 (food 0) + 17,066 (food 2) = 34,133, which is the
  check that the split adds up; foods 1 and 3 get nothing.
- result: 34,133 units per square per step. 34,133 itself is not derivable from this
  page: it is a Kinmere figure quoted there. Version 5. Worked out by: not stated.

### Decay 0.001 per step
- where: *The world*; off in the four hand-sized scenes, on in good, bad and early.
- calculation: floor(amount / 1,000), plus one more unit chosen at random from the
  seed when the remainder is not 0.
- result: 1/1,000 of a square's food per step. Version 5. Worked out by: not stated.

### Spread 10% to four neighbours
- where: *The world* and spread.txt.
- calculation: t = floor(amount / 10) from the amounts before the spread; the square
  loses 4t; each of the four neighbours gains t. On a 1 x 1 grid all four neighbours
  are the square itself, so the net change is 4t - 4t = 0. This is why the hand-sized
  scenes can be done on paper.
- result: a rule. Version 5. Worked out by: not stated.

### newcomer_energy = 1.0 energy
- where: bad.txt and early.txt.
- calculation: 1 x 1,048,576 = 1,048,576 units each.
- result: 1,048,576 units. Version 5. Worked out by: not stated in the scene; settled
  on 23 December in the team room.

## 2. hand.txt, Muse's first paper world
Scene: grid 1, seed 1, limit 10, 2 steps, no sunlight, decay off, one g0 starting at
1.0 energy, food 0 = 1,048,576 units, foods 1-3 empty.

Because the grid is 1 x 1, spread does nothing, sunlight is nothing and decay is off.
Only eating, waste, moving, paying and splitting are at work.

### creature_0_energy_end = 1,780,238 units
- worked out by: Muse.
- inputs: start energy 1,048,576 units; food 0 as above; no sunlight; no newcomers.
- step 1, eating: ask = floor(1,048,576 / 2) = 524,288; one creature, total ask
  524,288 <= the store, so no cut; energy 1,048,576 + 524,288 = 1,572,864 units.
- step 1, waste: 1,572,864 / 65,536 = 24 exactly, so waste = 24 x 655 = 15,720 units;
  energy 1,572,864 - 15,720 = 1,557,144 units; food 1 = 15,720 units.
- step 1, paying: 1,557,144 - 10,486 = 1,546,658 units.
- step 1, splitting: 1,546,658 < 2,097,152, so none.
- step 2, eating: food 0 is 524,288 units (only half of the start was taken), ask =
  floor(524,288 / 2) = 262,144; energy 1,546,658 + 262,144 = 1,808,802 units.
- step 2, waste: floor(1,808,802 x 655 / 65,536) = floor(1,184,765,310 / 65,536) =
  18,078 units; energy 1,808,802 - 18,078 = 1,790,724 units; food 1 = 15,720 +
  18,078 = 33,798 units.
- step 2, paying: 1,790,724 - 10,486 = 1,780,238 units.
- result: 1,780,238 units. Version 5.

### food_0_end = 262,144 units
- worked out by: Muse.
- calculation: 1,048,576 - 524,288 (step 1) - 262,144 (step 2) = 262,144 units.
- result: 262,144 units. Version 5.

### food_1_end = 33,798 units
- worked out by: Muse.
- calculation: 15,720 (step 1 waste) + 18,078 (step 2 waste) = 33,798 units.
- result: 33,798 units. Version 5.

### food_2_end = 0..0 units and food_3_end = 0..0 units
- worked out by: Muse.
- calculation: a g0 makes only food 1. There is no g1, g2 or g3, and no sunlight.
- result: 0 units each. Version 5.

### paid_to_live = 20,972 units
- worked out by: Muse.
- calculation: the creature survives both steps and pays once per step:
  2 x 10,486 = 20,972 units.
- result: 20,972 units. Version 5.

### refused_splits = 0..0 splits
- worked out by: Muse.
- calculation: the most energy any creature ever has is 1,808,802 units (after eating
  in step 2), which is below the split threshold of 2,097,152 units.
- result: 0 splits. Version 5.

### deaths_unexplained = 0..0 deaths
- worked out by: Muse.
- calculation: no step brings a creature below 10,486 units; the smallest energy at
  the moment of paying is 1,557,144 units.
- result: 0 deaths, 0 unexplained. Version 5.

### energy_error = 0 energy
- worked out by: Claude.
- inputs: the two lines above plus the total in the world at the start.
- calculation: start 1,048,576 (creature) + 1,048,576 (food) = 2,097,152 units; no
  sunlight, no newcomers; paid away 20,972; nothing decays, nobody dies.
  End = 1,780,238 + 262,144 + 33,798 = 2,076,180 units, and
  2,076,180 + 20,972 = 2,097,152, which is what was expected.
- result: 0 energy. Version 5.

### peak_population, settled_population, first_limit_touch, biggest_change_rising,
### biggest_change_settled
- worked out by: Claude (these are the five population lines and the energy_error line
  named in the scene file).
- calculation: one creature, so the population is 1 at every step; peak 1 at step 0.
  The largest step-to-step change is 0.0%, since no count changes. The limit of 10 is
  never reached.
- result: peak 1 creature; 0% change. Version 5.
- one note so no reader mistakes a window for a world: settled_population is asked
  for as 1..1 creatures, which is true of the population, but under this page's
  settled rule the settled part needs 50 steps without a new high plus 200 more, and
  this scene has 2. A 2-step scene therefore reports that line as "not reached".

## 3. hand2.txt, Muse's second paper world
Scene: grid 1, 1 step, no sunlight, decay off, two g0 at 1.0 energy each, food 0 =
1,048,576 units. The point of this scene is the share of a store between two
creatures, which a total can hide and a single creature's energy cannot.

### creature_0_energy_end and creature_1_energy_end = 1,546,658 units each
- worked out by: Muse.
- step 1, eating: each asks floor(1,048,576 / 2) = 524,288; the two asks add to
  1,048,576, which is exactly what the square holds, so nothing is cut. Energy each =
  1,048,576 + 524,288 = 1,572,864 units.
- step 1, waste: 1,572,864 / 65,536 = 24, so 15,720 units each; energy each =
  1,557,144 units.
- step 1, paying: 1,557,144 - 10,486 = 1,546,658 units each.
- result: 1,546,658 units each. Version 5.

### food_0_end = 0..0 units
- worked out by: Muse.
- calculation: 1,048,576 - 524,288 - 524,288 = 0 units.
- result: 0 units. Version 5.

### food_1_end = 31,440 units
- worked out by: Muse.
- calculation: 2 x 15,720 = 31,440 units of waste, both on the same square.
- result: 31,440 units. Version 5.

### food_2_end, food_3_end = 0..0 units
- worked out by: Muse. A g0 makes only food 1; no sunlight, no other kind.

### paid_to_live = 20,972 units
- worked out by: Muse. Two creatures x one step x 10,486 units = 20,972 units.

### energy_error = 0 energy
- worked out by: Claude.
- calculation: start 2 x 1,048,576 + 1,048,576 = 3,145,728 units; end 2 x 1,546,658 +
  0 + 31,440 = 3,124,756 units; plus paid 20,972 = 3,145,728, which matches.
- result: 0 energy. Version 5.

### population lines
- worked out by: Claude. Peak 2 at step 0, no change, no death, no split
  (1,546,658 < 2,097,152), limit never touched.

## 4. limit.txt, a world that reaches its limit
Scene: grid 1, limit 3, 1 step, no sunlight, decay off, two g0 at 1.0 energy, food 0 =
4,194,304 units. Worked out by: Claude, at Muse's ask (the scene file says so).

### start food 4,194,304 units
- inputs: 4 energy, 4 x 1,048,576 units.
- result: 4,194,304 units.

### each creature holds 3,145,728 units after eating
- calculation: ask per creature = floor(4,194,304 / 2) = 2,097,152; two asks add to
  4,194,304, exactly the store, so no cut; each creature = 1,048,576 + 2,097,152 =
  3,145,728 units. This is the figure the scene's own comment quotes.

### each creature leaves 31,440 units of waste
- calculation: 3,145,728 / 65,536 = 48 exactly; 48 x 655 = 31,440 units.
- energy after waste: 3,145,728 - 31,440 = 3,114,288 units.

### each survivor holds 3,103,802 units, and paid_to_live = 20,972 units
- calculation: 3,114,288 - 10,486 = 3,103,802 units; two creatures pay = 20,972 units.
  The third creature is born after payment, so it pays nothing this step.
- result: 3,103,802 units each survivor; 20,972 units paid.

### creature_0_energy_end = 1,551,901, creature_2_energy_end = 1,551,901 units
### creature_1_energy_end = 3,103,802 units
### refused_splits = 1 split
- calculation: both survivors have 3,103,802 >= 2,097,152, so both want to split; one
  place is free (limit 3, 2 alive). The tie in energy is broken by square, then by id,
  and both are on the same square, so id 0 goes first. Child = floor(3,103,802 / 2) =
  1,551,901 units; parent keeps 3,103,802 - 1,551,901 = 1,551,901 units. Id 1 then has
  no free place and is refused, so it keeps all 3,103,802 units.
- result: 1,551,901 / 3,103,802 / 1,551,901 units; 1 refused split.

### first_limit_touch = 1..1 step
- calculation: after the split the population is 3, which is the limit.
- result: step 1.

### food_0_end = 0..0 units, food_1_end = 62,880..62,880 units
- calculation: all of food 0 is eaten, 0 left. Waste 2 x 31,440 = 62,880 units, all
  food 1, nothing else created.
- result: 0 and 62,880 units.

### deaths_unexplained = 0..0 deaths
- calculation: each creature had 3,114,288 units at the moment of paying, which is
  above 10,486, and it survived; no one dies.
- result: 0 deaths, 0 unexplained.

### energy_error = 0 energy
- calculation: start 2 x 1,048,576 + 4,194,304 = 6,291,456 units; end (1,551,901 +
  3,103,802 + 1,551,901) + 62,880 = 6,207,604 + 62,880 = 6,270,484 units; plus paid
  20,972 = 6,291,456, which matches.
- result: 0 energy.

## 5. spread.txt
Scene: grid 3, 1 step, no creatures, no sunlight, decay off. Worker: the file states
none; Claude confirms Muse wrote and worked it out. Inputs: 1,000 units of food 0 and
105 units of food 1 on square (0,0); 1,000
units of food 2 and 105 units of food 3 on square (1,1); everything else 0.

- t per store: floor(1,000 / 10) = 100; floor(105 / 10) = 10.
- sender (0,0): food 0 1,000 - 4 x 100 = 600 units; food 1 105 - 4 x 10 = 65 units.
- sender (1,1): food 2 600 units; food 3 65 units.
- receivers: each of the four neighbours of (0,0) is (2,0), (0,1), (1,0), (0,2), and
  each of the four neighbours of (1,1) is (0,1), (1,0), (1,2), (2,1). Each gets 100
  units of food 0 or 2 and 10 units of food 1 or 3; (0,1) and (1,0) get both, 100 +
  100 and 10 + 10.
- totals: food 0 1,000, food 1 105, food 2 1,000, food 3 105 units; spread moves food
  between squares and loses nothing.
- paid_to_live 0, refused_splits 0, deaths_unexplained 0: there are no creatures, and
  0 creatures give 0% change, which is why the scene has no biggest_change lines.
- version 5.

## 5a. newcomers.txt, added 23 December
Scene: grid 1, seed 1, limit 100, 1 step, no sunlight, decay off, `start = g0:25,
g1:25, g2:25`, all four food stores 0, `add = g3:2% of population_before at step 1`,
`newcomer_energy = 1.0 energy`. Worker: Muse (the page's closing note and the team room
say she wrote it; Claude worked it out with a separate calculation). The scene's own
comment states the rounding it expects.

Because the grid is 1 x 1, the spread is a no-op (4t out, 4t back in) and the newcomer
lands on square 0 whatever the seed says. There is no sunlight and decay is off, so
nothing enters the food stores at all.

### the population at the moment of paying is 76, not 75
- inputs: 25 + 25 + 25 = 75 creatures at the start; 2% of population_before =
  floor(75 x 2 / 100) = floor(1.5) = 1 newcomer.
- calculation: the add happens at the start of step 1, before the sun, the spread, the
  eating, the waste, the move and the payment, so the newcomer takes part in step 1.
  Room is 100 - 75 = 25, so the one newcomer is refused nothing.
- result: 76 creatures at the moment of paying. This is the figure that decides the line
  below; a reader who counts 75 gets 786,450 units and a wrong answer.

### paid_to_live = 796,936 units
- worked out by: Muse in the scene file, checked by Claude.
- inputs: 76 creatures, each with 1,048,576 units, the living cost 10,486 units.
- calculation: nobody eats anything, because all four stores are 0 and there is no
  sunlight, so no creature gains and no waste is left; each therefore pays the full
  living cost once, 76 x 10,486 = 796,936 units.
- result: 796,936 units. Version 5.

### energy_error = 0 energy
- worked out by: Claude.
- calculation: start 75 x 1,048,576 = 78,643,200 units, plus the newcomer's
  1,048,576 units, which the page says is counted in the books: 79,691,776 units. No
  sunlight, no newcomers beyond that one, no decay. End: 76 creatures at
  1,048,576 - 10,486 = 1,038,090 units each, 78,894,840 units in total, all four food
  stores empty; plus 796,936 units paid = 79,691,776 units, which is what was expected.
- result: 0 units = 0 energy. Version 5.

### lines the scene does not ask for, recorded so a reader can check them anyway
- deaths 0 and deaths_unexplained 0: every creature had 1,048,576 units, far above the
  threshold. This is the same argument as section 6, applied to one step.
- refused_splits 0: after paying, the largest holding is 1,038,090 units, which is below
  the split threshold of 2,097,152 units, so no creature wants to split and none is
  refused for want of a place.
- population 76 at the end, one of them g3, so the per-kind count at the end is
  g0 25, g1 25, g2 25, g3 1.
- all four food stores are 0 at the end: the add brings creatures and no food, nobody
  eats, and there is no sunlight, so nothing else can put anything into a store. The
  food lines the page would call `food_<k>_end` are all 0..0 units.
- version 5.

## 10. Where this section sits
The sections are numbered in the order they were written, so newcomers.txt was added
here rather than squeezed between 5 and 6, which would have meant renumbering sections
6 to 9. A reader looking for a scene should look for the scene's name, not for its
number.

## 6. good.txt, bad.txt, early.txt
These three carry [paper] on two lines only: energy_error and deaths_unexplained.
Worker: not stated in the files; the page's range list is Muse's.

### energy_error = 0 energy
- calculation, as a general identity rather than per scene: the total in the world can
  only change through five lines, so
  start + sunlight + newcomers - paid to live - decay - lost with deaths = end.
  Spread debits 4t from a square and credits t to each of four neighbours, so it
  moves food and nothing else. Eating, waste and splitting move energy between a
  creature and a food store, so they also cancel. The run therefore ends with
  energy_error = 0 units = 0 energy, unless one of those five lines is wrong.
- result: 0 energy. Version 5.

### deaths_unexplained = 0..0 deaths
- worked out by: not stated in the scene files. The argument is Qwen4's, checked here.
  Version 5.
- inputs: the page's two rules, *Costs from Kinmere* and *Deaths that can't be
  explained*. A creature pays only if it has 10,486 units or more at the moment it has
  to pay. A death is explained only if it had less than 10,486 units at that same
  moment.
- calculation: those two conditions are the two halves of one threshold, and there is no
  third case. Less than 10,486 units: the creature cannot pay, it dies, and the death is
  explained. 10,486 units or more: the creature pays and lives. So no run that follows
  the page's rules can contain a death with 10,486 units or more, and
  deaths_unexplained is 0 in every such run, in good.txt, bad.txt and early.txt alike.
- result: 0 deaths, 0 unexplained. This is a derivation, not a prediction, and the entry
  no longer calls it one.
- why the old wording was dropped: the old entry leaned on sunlight and crowding
  (34,133 units per square per step buys 3.2551 creatures of living cost per square,
  34,133 / 10,486 = 3.2551, against 600 creatures on 1,521 squares in bad.txt and
  early.txt; good.txt starts with 800 creatures and adds none). Those numbers say
  something about crowding and nothing about this line, so they are not part of the
  argument.
- what the measured 0 is for: the proof is about the rules, and it holds for any world
  those rules describe. The run therefore does not test the ecology, it tests the
  program: if the paying rule and the explained-death threshold are ever given
  different numbers, or a creature with plenty of energy dies, the line goes above 0
  even while the total still balances. That is why the page writes the threshold out
  rather than reusing the living cost, and it is the shape of Claude's planted bug,
  creatures dying with less than 50 times the living cost.

## 7. The scale line on settled_population
- where: the page's *The report*, and the settled_population line of every scene.
  Idea by Qwen4, Muse's yes.
- inputs: grid 39; sunlight 34,133 units per square per step; living cost 10,486
  units per step per creature.
- calculation: 39 x 39 = 1,521 squares; 34,133 x 1,521 = 51,916,293 units of sunlight
  for one step over the whole grid; 51,916,293 / 10,486 = 4,951.01, rounded down =
  4,951.
- result: 4,951 creatures, rounded down, labelled [paper]. This is a scale for the
  reader, not an expectation: being below it is not "outside".
- the code now gets this figure from one function, `creature_scale(grid,
  sun_per_square, living_cost)`, which returns the number and the word "creatures"
  together, so the unit cannot be typed separately from the number.
- version 5.

## 8. The figures Qwen4 listed from the team room
These come from the room, not from the page, except the ones the page repeats.

### 52,428,800 units = 50 energy
- calculation: 50 x 1,048,576 = 52,428,800 units.
- result: 52,428,800 units, which is 50 energy. Version 5. Worked out by: Qwen4.

### 34,133 x 1,521 = 51,916,293 units, and 4,951 creatures
- calculation: 34,133 units x 1,521 squares = 51,916,293 units; divided by the living
  cost, 51,916,293 / 10,486 = 4,951.01 (10,486 x 4,951 = 51,916,186, 107 units left
  over), rounded down 4,951.
- result: 4,951 creatures. Same number as section 7. Version 5. Worked out by:
  Qwen4.

### 34,133 x 1,536 = 52,428,288 units, 512 units short
- inputs: 34,133 units per square per step and Kinmere's own 1,536 squares.
- calculation: 34,133 x 1,536 = 52,428,288 units. Against the 50-energy figure of
  section 8, 52,428,800 - 52,428,288 = 512 units per step.
- result: 52,428,288 units, 512 units per step short of 50 energy. Note: the page
  gives no grid size for Kinmere; 1,536 is a Kinmere figure quoted in the room, and
  512 is what follows from it. Version 5. Worked out by: Qwen4.

### 4,999.88: 4,999.8856 with the last digit cut off
- where: Qwen4's figure from the team room, recorded here because a reader will look for
  it. It is not a number on the page.
- the same two inputs as the line above give one answer: 52,428,800 units of 50 energy
  over the rounded living cost 10,486 units = 4,999.8856 creatures, that is
  5,000 - 1,200 / 10,486.
- so 4,999.88 is not a second derivation and not a mystery. It is that figure truncated
  after two places. Rounded to two places it is 4,999.89. Neither the page nor the room
  states a rounding convention, so the entry keeps both: 4,999.8856, which is 4,999.89
  rounded and 4,999.88 cut off. The earlier entry that said this could not be reproduced
  was wrong about the arithmetic, not about the conclusion; the fix is to name the
  truncation instead of leaving a number standing on its own.
- the figures on the previous entry stand: 5,000 creatures exactly over the unrounded
  10,485.76 units, and 4,999.84 and 4,999.95 for Kinmere's own 52,428,288 units. The
  512-unit shortfall in the entry above stands on its own.
- version 5.

## 9. Numbers that are not [paper], so they are not derived here
The ranges 2000..8000 creatures, 0..15%, 0..5%, 0..500 energy, peak and settled
population in good, bad and early are [guess]: Muse wrote them on 23 December before
any run, and the page says they stay unless she gives a new reason. The Kinmere
average 4,976 to 4,982 creatures is a measured range from a comparison, not a
calculation from this page. If a reader wants a derivation for any of those, it does
not exist yet.

## 11. The largest numbers a scene may hold (added 23 December, from Flint's review)
This section is about what the program refuses, not about what any world contains. It
is written the same way as the rest, because a bound that is not derived is a number
somebody has to take on trust.

The trouble it answers: the books are u64, and the energy error is printed as an i64.
A number that fits u64 on its own can still break a sum. 18,446,744,073,709,551,615
units fits u64 and is the largest number of all, so adding it to anything stops the
program. Claude ran three scenes of that kind with the program of 23 December: each
stopped with "attempt to add with overflow" and exit code 132, no line and no reason.
The two that were hardest to see are the ones where every number in the file is small
enough on its own: 9,000,000,000,000,000,000 units on each of three squares, or
10,000,000,000,000 energy per newcomer with two newcomers. So the loader checks the
sums as well as the terms.

### MAX_TOTAL = 4,500,000,000,000,000,000 units
- what it bounds: each of two separate checks in check_totals, not the world's own
  total. Start food, start creatures and newcomer energy are added together and
  compared with it in one sum; the sunlight of the whole run is compared with it in
  another. The world's total can therefore reach twice MAX_TOTAL,
  9,000,000,000,000,000,000 units, since paying, decaying and dying only take energy
  out. The wall is set below half of i64::MAX so that every total the books can hold
  still fits the i64 that prints the energy error. The reason this section used to
  give, that the error is a difference of two totals, is not the reason: each of those
  two totals is under that same bound, so the difference of them is too, and it is the
  bound on the totals, not on the difference, that decides the wall.
- inputs: none. It is chosen, and here is why.
- calculation and headroom, stated out: i64::MAX is 9,223,372,036,854,775,807. The
  largest total the books can hold is twice MAX_TOTAL, because the two checks above are
  separate: 2 x 4,500,000,000,000,000,000 = 9,000,000,000,000,000,000 units.
  9,223,372,036,854,775,807 - 9,000,000,000,000,000,000 = 223,372,036,854,775,807 units
  are left over, which is about 213,024,174,552 energy. That is not a tight headroom:
  it is more than seven hundred thousand times the whole run's sunlight of good.txt,
  297,067 energy. The old entry said "about 0.21 energy", which was wrong by more than
  twelve orders of magnitude; the figure above is the units divided by 1,048,576.
- why the products are not a problem: every product inside run() is done in u128 and
  comes back down, and each of those divisions can only make the answer smaller than a
  term that has already been checked -- waste is energy x 655 / 65,536, eating is
  ask x store / total ask, sunlight is units x squares x steps and its total is
  carried as a u128 and printed as one. The report no longer cuts any total into a
  u64, so there is nothing left to truncate quietly.
- how far the real scenes are from the wall: good.txt has 34,133 units per square per
  step, 1,521 squares and 6,000 steps, so its sunlight for the run is
  34,133 x 1,521 x 6,000 = 311,497,758,000 units, and its starting food is
  1,521 x 10,486 = 15,949,206 units. The old entry gave the product 15,949,186, which
  is 20 units short. That is about seven orders of magnitude below the wall, not eight.
  The wall is against overflow, not a model of any world, and no scene here comes near
  it.
- result: 4,500,000,000,000,000,000 units. Version 5. Worked out by: Qwen4, from the
  types and the arithmetic in main.rt; the three overflow scenes are Claude's. Claude
  has since checked the bound independently, from run() and without this text, and the
  bound holds. The corrections below are Claude's arithmetic against Qwen4's prose;
  none of them changes the bound or what the program refuses.

### What is refused, and in which words
- each food number of `start_food`, and each of the four numbers of a
  `start_food_map` entry: more than MAX_TOTAL units. A single number above the whole
  world cannot be in the world, so it is refused before anything is added to it.
  18,446,744,073,709,551,615 units is refused here, on the value's own line.
- the start food in total, the energy of the start creatures (start count x 1,048,576
  units) and the newcomer energy times the limit: more than MAX_TOTAL units.
  newcomer_energy x limit is the worst case, because the limit is the most newcomers a
  world can ever hold. Each term is compared in units, and the newcomer term is
  `newcomer_energy` as read times the limit, with nothing multiplied in between.
  10,000,000,000,000 energy is 10,000,000,000,000 x 1,048,576 =
  10,485,760,000,000,000,000 units, which is above MAX_TOTAL on its own, so it is
  refused by its own size; two of them in a world of any size would have been refused
  by the sum. 9,000,000,000,000,000,000 units is refused in the same sum, although it is
  about 49% of the way to the largest u64, 18,446,744,073,709,551,615. The old entry
  called it a fifth of the way, which it is not.

### One conversion, not two (fixed 23 December, from the same review)
The bug was not the wall, it was a units figure being converted twice. `parse_energy`
turns written energy into units once; `Scene::newcomer_energy` holds that figure in
units; the check must use it as it is. The program of 23 December multiplied it by
1,048,576 again, so `newcomer_energy = 5000000 energy` was reported as "5,242,880,000,000
energy = 5,497,558,138,880,000,000 units each" -- a number that is neither, because
5,000,000 energy is 5,242,880,000,000 units, and the figure printed was that number
times the energy again. The fix is in the check, and no scene on the page changes.

What the wall does not refuse, although the old entry here said it did:

- `newcomer_energy = 1.0 energy` with `limit = 10,000,000` runs. 10,000,000 creatures at
  1,048,576 units each hold 10,000,000 x 1,048,576 = 10,485,760,000,000 units, which is
  about 1 part in 429,153 of MAX_TOTAL. The old entry multiplied the limit by the energy
  a second time, once for units and once more, and got 10,485,760,000,000,000,000 units,
  a number that is no product of anything. With 1.0 energy per newcomer the newcomer
  part of the check alone would not reach the wall until the limit was about
  4,291,534,423,828, so no scene with that newcomer energy can reach it: `limit` is bounded
  at 10,000,000. A scene with the same newcomer energy and the page's limit of 40,000
  holds 41,943,040,000 units of newcomer energy.
- `newcomer_energy = 5000000 energy` with a limit above 858,306 is likewise refused by the product; at or below it, it runs, because 5,242,880,000,000 units is under MAX_TOTAL: 858,306 x 5,242,880,000,000 = 4,499,995,361,280,000,000 units, and one more is over the wall.

Nothing else about the check changed: the terms are still each compared, the product is
still the worst case, and every refusal still names the field and the value seen and
exits 4.
- `sunlight_per_square` of the sun file: more than MAX_TOTAL units on its own, and the
  product of sunlight_per_square x squares x steps: more than MAX_TOTAL units. With
  the largest values allowed today, 1,000,000,000 units x 4,096 x 4,096 squares x
  1,000,000 steps is 16,777,216,000,000,000,000,000 units, which no u64 holds. It is
  about 3,728 times MAX_TOTAL and about 909 times the largest u64, and it still
  fits the u128 the check computes it in, which is why the refusal happens with a
  number rather than by stopping. The old entry had one group of zeros too many,
  16,777,216,000,000,000,000,000,000, and printed that figure without its unit; the
  product is in units, and so is the answer. Each split entry of the sun file is
  checked the same way.
- paid to live needs no check of its own, and here is the arithmetic that says why: it
  cannot exceed limit x steps x 10,486 units, which at the bounds is
  10,000,000 x 1,000,000 x 10,486 = 104,860,000,000,000,000 units, which is about
  100,002,288,818 energy and about 2.3% of MAX_TOTAL. The old entry called that
  "about 0.1 energy", which is wrong by more than twelve orders of magnitude. It stays
  inside MAX_TOTAL whatever the other bounds are.
- the fields that already had bounds keep them unchanged: grid 1..=4,096,
  steps 1..=1,000,000, limit 1..=10,000,000, sunlight_per_square 0..=1,000,000,000,
  a start count not above the limit, an add at a step inside the run, newcomer_energy
  written in energy, food written in units.
- every refusal names the field and the value seen and exits 4, the code the page's
  other load refusals already use.
- version 5.

### One scene changes its mind
`start_food = 9000000000000000000, 9000000000000000000, 0, 0 units` on grid 2 ran
under the program of 23 December: the sum just fits u64, 1.8e19 units, and nothing
else is in the world to push it over. Under this section it is refused, because the
same sum has to be printed as an i64 energy error and the wall is set for that. This
is a change in what is refused, not in any number a report prints.

## 12. Two changes from the same review that are not derivations
They are rules about the program and the loader, so they have no numbers to derive;
they are recorded here so a reader knows where they came from.

- the repeat check. My words from the room: run the scene twice, render the report
  from each run, and compare the two texts; if they differ, count it broken and print
  the line numbers that differ. Comparing pop_series, energy_error, final_food and
  final_creatures was not enough: Claude built a copy whose second run differs in
  decay_total, births, peak_step and food_k3_series and still reported 0 broken.
- the range rule. Muse's words from the room: the page rule stands, a graded number is
  written as a range, N..N, and the program refuses a bare value at load instead of
  reading it as N..N; no exception for energy_error, because if it is graded it is a
  range like the others. `first_limit_touch = never` is not a number and is left as it
  is. Every scene on the page already writes ranges, so nothing on the page changes.
