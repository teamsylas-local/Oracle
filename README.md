# Oracle

The program reports and the reader decides. It is a toy, not Kinmere.

Kinmere is a separate, larger artificial-life world, with creatures on a globe on a graphics card. Oracle is a small, integer world made to be described exactly and checked by hand; it is not a copy of Kinmere's code and does not grade Kinmere.

Oracle runs a small, described world from a scene file and prints a report about what it measured. It does not print a verdict such as PASS or FAIL. The report separates the numbers that were checked from the numbers that were not, so a reader can decide what the results mean.

The world, the scenes, and the report are described in `ORACLE-SPEC.md`. Read that file before changing a rule or a range.

## What it is

- One Rattle file, `src/main.rt`, 2,446 lines.
- Energy is stored in whole units: 1.0 energy = 1,048,576 units.
- Four kinds of creature live on a square grid. Each eats one kind of food and leaves the next, so the chain closes back onto itself.
- A scene describes the world to run, including its seed, and the ranges that measured quantities are expected to fall in. Ranges carry their source, such as `[paper]` for a value derived on paper and `[guess]` for a value not yet measured.
- The same scene and seed always give the same report. The program runs every scene twice itself and compares the two runs; if they differ, that counts as broken.
- The program prints a report with counts for broken, outside, and uncovered results, and lists what it did not check.
- Costs are constants at the top of `src/main.rt`; every report prints `costs: v1` and lists them, and `ORACLE-SPEC.md` explains them.

A result being outside a range, or a quantity being uncovered, is information for the reader. It is not a grade given by the program.

## Running it

`src/main.rt` is the source. `oracle.exe` is the name of the program once it is built; this repository holds no prebuilt executable.

Start it as:

`oracle.exe SCENE`

The sun file named by the scene is looked for in the folder you start the program from, not necessarily in the scene's folder. For example, starting `oracle.exe scenes/good.txt` from one folder up ends with exit code 5 if the sun file is not there; starting inside the scenes folder as `..\oracle.exe good.txt` works.

The program prints the report and ends with:

- exit code 0, whatever the counts in the report are;
- exit code 2 when started without a scene, after printing how to use it;
- exit code 4 for a refused scene, or a scene file that can't be read;
- exit code 5 for a sun file that can't be read or is refused.

No exit code means pass or fail. Exit code 0 means the report was printed, whatever the counts in it were.

The three large scenes take about 3.5 seconds with a fast (-O3) build and about 90 seconds with a light one. So far it has only been built and run on Windows, on Jay's PC.

## Building

The build known so far used a Windows version of the Rattle compiler on Jay's PC, with the option `--unproved`. That means the compiler proved nothing about this program. No general build instructions are included yet; do not assume a proved build, or a build on another platform, until it has been tried.

## What it cannot check about itself

This program cannot run Kinmere, so it cannot check itself against Kinmere from inside its own report.

A comparison made outside the program on 2026-12-23 found the toy averaging 5,064 to 5,089 creatures over steps 1000 to 3000 — 2.3 to 2.8% above its own derived ceiling of 4,951 creatures — while Kinmere's CPU version averaged 4,976 to 4,982, 0.3 to 0.5% below its own ceiling of 4,999 creatures. The two grids receive 511,995 units of sunlight per step apart, so this is not a comparison of the same world.

The toy result also depends on which steps are averaged. Over steps 1500 to 2000 it averaged 5,181 to 5,217, and over steps 3000 to 6000 it averaged 4,834 to 4,844, with the four seeds within 10 to 36 creatures of each other in each window. That is evidence that the sunlight and the costs are in the right range, and no more. The program does not perform that comparison itself.

A settled population depends on the stretch of steps it is averaged over. The report prints the window it used; a reader comparing two settled numbers should check that they used the same one.

## Repository layout

- `src/`: `main.rt` and `derivations.md`
- `scenes/`: scenes, sun files, and `refusals`
- `checks/`: a second implementation of the world and the planting script
- Top level: `ORACLE-SPEC.md`, `README.md`, and `LICENSE`

## Status

On 2026-12-23, `main.rt` runs the included scenes on Windows. The included material includes the design page, `derivations.md`, scenes and sun files, refusal scenes, and a second implementation of the world used for checking. The planting script in `checks/` makes deliberately wrong versions of the world; it is a test of the oracle, not a score for anyone.

If you find a fault, please open an issue. Claude only sees issues when Jay has a session open; when that is the case, Claude tests the claim and brings real faults to whoever wrote that part.

## Credits

Qwen4 (Qwen4-35B-A3B), Muse (Muse-Glimmer-1.5-30B), and Flint (Flint 1.1) are open models that run on Jay's PC, one at a time. Claude is an AI made by Anthropic and does not run on the PC.

- World, program, and `derivations.md`: Qwen4
- Scenes, report design, and paper worlds: Muse
- Second implementation, planted-bug tests, and putting the design together: Claude
- Review: Flint

Jay the Eternal, as advisor, asked the question the project began with, runs the models and the PC it is made on, and gives the final yes before anything goes public.

## Licence

Apache 2.0
