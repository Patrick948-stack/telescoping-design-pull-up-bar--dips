# What's left to do

This is my working list. I check things off as I finish them and write down what I found, including when I was wrong.

**My rule:** nobody hangs on this until tests 1 to 13 pass and a qualified engineer has signed off.

**If I build it:** the order to make things in, where to make them and how to get quotes are in [MAKING_IT.md](MAKING_IT.md). An engineer has to look at the design *before* I buy metal, and again at the end in test 14.

- [Words I need to know](#words-i-need-to-know)
- [Part 1: Tests on the computer](#part-1-tests-on-the-computer)
- [Part 2: Tests in the workshop](#part-2-tests-in-the-workshop)
- [Part 3: Things to fix in the design](#part-3-things-to-fix-in-the-design)
- [Part 4: Skills to learn](#part-4-skills-to-learn)

## Words I need to know

| Word | What it means |
|---|---|
| Stress | Force spread over an area, in MPa |
| Yield | The stress where metal bends and doesn't spring back |
| Safety factor | How many times more the part could take before it yields. 2 means twice the load |
| Buckling | When a long, thin part suddenly bows sideways under a push |
| Mesh | The small pieces a simulation cuts a part into |
| Mesh convergence | Making the mesh finer until the answer stops changing |
| Fatigue | Cracks that grow from many small loads, even below yield |
| Proof load | A heavy test load, applied with weights, never with a person |

## Part 1: Tests on the computer

I write down my own prediction first, and only then open the expected answer.

### 1. The bar, by hand

- [ ] Done

**Why:** every later result gets compared with this one.

1. Treat half of the bar as a cantilever: 38.1 mm outside diameter, 2.41 mm wall, 372 mm long, with 1275 N on the end.
2. Find I, then the stress from Mc/I at the fixed end.
3. Find how far the tip moves with FL³/3EI, using E = 205 GPa.

**Pass if:** I'm within 2% of both numbers.

<details><summary>Expected answer</summary>209 MPa and 2.5 mm.</details>

**My result:**

### 2. The bar in Ansys

- [ ] Done

**Why:** it teaches me the difference between a real stress and one that only comes from the mesh.

1. Do the cantilever lesson in [Cornell's free structures course](https://innovationspace.ansys.com/courses/courses/simcafe-structures/).
2. Import `model/station_v4_bar_half.step`. Use 4130 steel: E = 205 GPa, yield = 435 MPa.
3. Fix the cut face at x = 0. Push up with 1275 N on the other end.
4. Solve it with three meshes, each about half the size of the last one.
5. Read the highest stress, and also the stress 38 mm away from the fixed face.

**Pass if:** the value at 38 mm changes by less than 3% between the last two meshes, and is within 5% of the expected answer.

<details><summary>Expected answer</summary>About 235 MPa at the fixed edge, and it may keep climbing as the mesh gets finer. About 188 MPa at 38 mm. The tip moves 2.51 mm.</details>

**My result:**

### 3. The hub

- [ ] Done

**Why:** every load goes through the hubs, and they have a sharp inside corner where stress builds up.

1. Import `model/station_v4_hub.step`, 4130 steel. Fix both 38.1 mm holes.
2. On the front bolt holes together, apply −3861, −401 and −966 N in X, Y and Z.
3. On the inside face of the front lip, apply the exact opposite.
4. Make the mesh finer at the inside corner near (308, −64, −81) and at the lip. Decide which reading I trust, and why.

**Pass if:** the safety factor is at least 2.

<details><summary>Expected answer</summary>About 153 MPa at the corner, which will climb with a finer mesh. About 144 MPa at the lip. It moves about 0.22 mm.</details>

**My result:**

### 4. The foot tube, with buckling

- [ ] Done

**Why:** a long, thin tube can bow out long before the metal is overstressed.

1. Do the free [column buckling lesson](https://innovationspace.ansys.com/product/linear-column-buckling/).
2. Import `model/station_v4_foot_tube.step`, 6061-T6. Fix the four outside faces from z = 0 to 95.
3. On the end at z = 610, apply −127, −127 and −1020 N in X, Y and Z.
4. Solve the stress first, then the buckling. Then turn on large deflection and compare.

**Pass if:** the yield safety factor is at least 2 and the buckling factor is at least 3.

<details><summary>Expected answer</summary>98 MPa at the lock holes at z = 155, or 105 MPa and 5.5 mm once bowing is included. Nobody has worked out the buckling factor for this tube on its own yet.</details>

**My result:**

### 5. The whole frame in Python

- [ ] Done

**Why:** it gives me the force in every leg, and all the other tests depend on that.

1. Learn [Pynite](https://pynite.readthedocs.io/en/latest/index.html), a free Python library for frames.
2. Model the bar, the legs, the slings and the foot strap. Slings and straps can only pull, never push.
3. Try 2550 N on the bar, 1700 N on one dip bar, and 510 N sideways.
4. Turn on [P-Delta](https://pynite.readthedocs.io/en/latest/PDelta.html), which includes the effect of the frame leaning. Then remove one foot strap and run it again.

**Pass if:** I'm within 15% of the expected answer, or I can explain why I'm not.

<details><summary>Expected answer</summary>Lowest yield factor of about 2.5, and about 2.6 with 3188 N on the bar.</details>

**My result:**

### 6. Two tubes pressing on each other

- [ ] Done

**Why:** this is the biggest open question. The simulations so far push on the tube walls directly. They never model one tube touching another.

1. Do the free [Hertz contact lesson](https://innovationspace.ansys.com/product/hertz-contact-mechanics/).
2. Model leg tubes 3 and 4 with their 95 mm overlap and both 5 mm pins.
3. Use frictional contact with a value of 0.2. Take the end forces from test 5.
4. Look closely at the edges of the holes and the mouth of the outer tube.

**Pass if:** the solution converges and the safety factor is at least 2.

<details><summary>Expected answer</summary>There isn't one yet. I'd be the first to know.</details>

**My result:**

### 7. Materials and fatigue

- [ ] Done

**Why:** it shows me where the next kilos can come off, and how long the welds should last. The design is 0.4 kg over my 25 kg goal.

1. In [Granta EduPack](https://www.ansys.com/academic/educators/education-resources/getting-started-with-granta-edupack-exercises), chart strength against density for the bar, and stiffness against density for the legs.
2. Pick one material to swap in each and find what it costs.
3. For the weld between the bar and the hub, estimate the life: 2,000,000 × (63 / 65)³ cycles.

**Pass if:** the life is well above 182,500 cycles, which is 50 reps a day for 10 years. I'm aiming for 10 times that. If it falls short, I need a plan to inspect the weld.

<details><summary>Expected answer</summary>About 1.8 million cycles.</details>

**My result:**

## Part 2: Tests in the workshop

For these I need a lab, someone who runs it, and a safe place to load things. I build one leg first, not the whole frame. [MAKING_IT.md](MAKING_IT.md) explains why.

### 8. Time the setup

- [ ] Done

**Why:** fast setup is the whole point, and nobody has timed it.

1. Build a rough, full-size mock-up from PVC or wood. It doesn't hold any weight.
2. Give five people the written steps and time each of them three times.
3. Write down every mistake, especially legs set to different heights.

**Pass if:** by the third try, one person averages under 2 minutes with no missed lock.

**My result:**

### 9. Break a spring lock

- [ ] Done

**Why:** I haven't found a load rating for these 5 mm pins.

1. Buy at least six. Mount each one in two scraps of the real tube.
2. Load along the tube, behind a guard, until something gives.
3. Note whether the pin breaks or the hole stretches.
4. Repeat with a threaded hole, like the ones used at the lower heights.

**Pass if:** each one holds at least 2934 N, which is twice the load on one leg.

<details><summary>Expected answer</summary>A safety factor of about 2.3 for one pin in a plain hole, and roughly half the margin in a threaded one.</details>

**My result:**

### 10. Load one real leg

- [ ] Done

**Why:** this is where I find out if my simulations match real metal.

1. Read the [Penn State strain gauge lab](https://www.me.psu.edu/cimbala/me345web_Fall_2014/Lectures/Labs/Strain/Strain_gage_lab.pdf).
2. Build one leg. Glue strain gauges where test 5 shows the most stress.
3. Predict the strain first: stress divided by 69 GPa.
4. Load it in five steps with nobody underneath. Then unload it and check that it goes back to zero.

**Pass if:** the measured strain is within 15% of my prediction.

**My result:**

### 11. Weigh it and pack it

- [ ] Done

1. Weigh the finished frame and measure the bundle.
2. Put it in a duffel bag and carry it for ten minutes.

**Pass if:** it's within 0.5 kg and 10 mm of the model.

<details><summary>Expected answer</summary>25.4 kg and 750 × 390 × 225 mm.</details>

**My result:**

### 12. Tip it over on purpose

- [ ] Done

**Why:** I need to know how close it gets to tipping.

1. Hang 130 kg of weights from the bar, close to the floor.
2. Pull sideways at bar height with a rope and a crane scale until a foot lifts. Stand clear.
3. Repeat front to back, then with no weights.

**Pass if:** it takes at least 640 N with the weights hanging.

<details><summary>Expected answer</summary>About 654 N with the weights on, and 107 N without.</details>

**My result:**

### 13. Proof load

- [ ] Done

**Why:** the 2013 version of the fitness equipment standard, ISO 20957-1, asks for 2.5 times body weight. For 130 kg, that's 325 kg.

1. Only with lab staff, behind a barrier, and never with a person on it.
2. Hang weights just off the floor. Go up in five steps to 325 kg on the bar.
3. Then load the dip bars the same way, up to 163 kg on each.
4. Hold each step for ten minutes. Unload it, then check every weld, hole and pin.

**Pass if:** nothing cracks or stays bent, and every lock still works.

**My result:**

### 14. Get it reviewed by an engineer

- [ ] Done

1. Bring my results, my list of faults, and the predictions I got wrong.
2. Ask what test I'm missing.
3. Answer every comment in writing.

**My result:**

## Part 3: Things to fix in the design

- [ ] Get a fresh safety review of version 4 with its latest fixes
- [ ] Change the hub plates to thicknesses I can buy, then run the hub test again
- [ ] Round the inside corners on the collars and dip arms so they can be milled
- [x] Draw the collars, dip arms and foot fittings, so a shop can quote them (drawings revision B)
- [ ] Move one lock screw hole on each lock face of leg tube 4. It lands in the tube's corner
- [ ] Add the threaded M8 hole for the rubber foot to the foot fitting. It isn't in the 3D model yet
- [ ] Decide the weld sizes on the hub, with help from someone who knows welding
- [ ] Find real spring locks to buy, then match the screw holes to them
- [ ] Make it impossible to set two legs to different heights
- [ ] Find a foot strap layout that's harder to trip on
- [ ] Check the tolerances on the drawings with a machine shop. They're only proposals for now
- [ ] Cut the cost. The locks alone are a guessed $650
- [ ] Get under 25 kg

## Part 4: Skills to learn

- [ ] **CAD.** Model the bar, the foot tube and the hub again from scratch, using only the drawings. If I can't, the drawings are missing something
  - [x] Dip bar, in Onshape. Mine weighs 0.634 kg and the drawing says 0.63. I mixed up two dimensions on the first try, and the weight check caught it. I also found that the drawing had no hole sizes
  - [ ] Pull-up bar
  - [ ] Foot tube
  - [ ] Hub
- [ ] **Engineering drawings.** Redraw one sheet myself and compare it with the one here
- [ ] **Ansys Mechanical.** Finish the [stress analysis track](https://innovationspace.ansys.com/courses/learning-track/stress-analysis-using-ansys-mechanical/)
- [ ] **Python for structures.** Put my frame model from test 5 in this repo
- [ ] **Strain gauges.** Learn to glue, wire and read one before test 10
- [ ] **SOLIDWORKS Simulation.** Look into the [CSWA-Simulation exam](https://www.solidworks.com/certifications/simulation-cswa-simulation)
