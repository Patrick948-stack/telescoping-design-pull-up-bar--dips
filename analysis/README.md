# Calculations

These are the Python scripts behind the frame results. **An AI wrote them, and I haven't checked them against another program yet.** Doing that is [test 5](../NEXT_STEPS.md#5-the-whole-frame-in-python).

You need Python and NumPy (`pip install numpy`). Run them from inside this folder.

| Script | What it does |
|---|---|
| `hand_checks.py` | **Start here.** Short checks you can follow with a calculator |
| `loop.py` | The main results for version 4: lowest safety factors, buckling and how far it moves |
| `lay.py` | Compares stiff arms, slings and steep legs |
| `portal.py` | Tries a two-post frame in five tube sizes |
| `fr.py` | The solver the others use. It treats each tube as a beam |
| `geo.py` | The sizes and angles of the station |
| `r1.py`, `ends.py`, `chk_low.py` | Helpers |

[saved_results.txt](saved_results.txt) has the output, so you can read it without running anything.

**How to read the output**

- **W** is the weight of a 130 kg person, 1275 N. So `2W off` means twice that, pulled off-center.
- **yield** is the safety factor before the metal bends for good. **buckle** (or `lam`) is the one before the frame gives way sideways.
- **slip** means one or two feet are on a floor with no grip.

**What they leave out:** holes, welds, loose joints, swinging and fatigue.
