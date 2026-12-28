<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="images/banner-light.svg">
  <img alt="Folding pull-up and dip station" src="images/banner-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/"><img alt="Open the 3D model" src="https://img.shields.io/badge/3D_MODEL-FOLD_IT_YOURSELF-FF6B00?style=for-the-badge&labelColor=1E2229"></a>
  <a href="drawings/drawing-set.pdf"><img alt="Drawings: 13 sheets" src="https://img.shields.io/badge/DRAWINGS-13_SHEETS-9CA3AF?style=for-the-badge&labelColor=1E2229"></a>
  <a href="NEXT_STEPS.md"><img alt="Status: design only, not built" src="https://img.shields.io/badge/STATUS-DESIGN_ONLY,_NOT_BUILT-D97706?style=for-the-badge&labelColor=1E2229"></a>
</p>

# Folding pull-up and dip station

Over winter break my gym closed, and I had nowhere to do pull-ups. I'm a big calisthenics fan, so that hurt. I started wondering: what if I had a pull-up bar I could set up in my room or outside in a couple of minutes, then fold up and put away just as fast?

That question turned into this project.

![The station unfolding and folding back up](images/unfold.gif)

> [!WARNING]
> **This is a design, not a finished product.** Nothing has been built or loaded yet. Every number here is an estimate from a computer model or a hand calculation. Please don't build it or hang on it. A qualified engineer needs to check it first.

**See it in 3D:** [turn it around and fold it yourself](https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/), or open the [set-up](model/station_open.stl) or [folded](model/station_folded.stl) model right here on GitHub.

## What it is

It's a frame that stands on its own, with a bar for pull-ups and two bars for dips.

| Set up | Folded |
|---|---|
| ![The station set up](images/station-open.png) | ![The station folded](images/station-folded.png) |

| | Current design |
|---|---|
| Weight | 25.4 kg |
| Folded size | 750 × 390 × 225 mm |
| Bar height | 2200, 2138 or 2075 mm |
| Dip bar height | 978 mm at full height |
| Floor space | about 1.9 × 2.0 m |
| Setup | 11 steps for pull-ups, 6 more for dips (counted, not timed) |
| Designed for | Strict pull-ups and dips, up to a 130 kg person |
| Not for | Kipping, swinging or muscle-ups |

## How it works

1. **The legs swing out.** Each leg turns about 105° on one hinge under the bar, like the leg of a folding table.
2. **The legs get longer.** Each one is five square tubes that slide inside each other, like a tripod leg. Two spring pins lock every joint. If a pin isn't all the way in, you can see red.
3. **The dip bars drop on.** They sit on four swing-out arms, and straps called *slings* hold the arms up from the top of the frame.
4. **A strap ties the feet together.** It stops the legs from sliding apart.

Here's where your weight goes. The dip load skips the arms and travels up the slings, so the legs mostly get pushed:

```mermaid
graph LR
    A[Pull-ups] --> B[Steel bar]
    C[Dips] --> D[Dip bars]
    D -->|pulls on| E[Slings]
    B --> F[Hubs]
    E --> F
    F -->|pushes on| G[Four legs]
    G --> H[Feet and floor]
    S[Foot strap] -.->|keeps feet together| H
    classDef load fill:#FF6B00,stroke:#FF6B00,color:#121417
    classDef part fill:#1E2229,stroke:#9CA3AF,color:#F3F4F6
    class A,C load
    class B,D,E,F,G,H,S part
```

![The hub that joins the bar to two legs](images/detail-hub.png)

The orange part is the *hub*. It joins the bar to two legs, so every load passes through it.

![A dip bar held up by an arm and two slings](images/detail-dip-arm.png)

The slings made the biggest difference. My earlier version held the dip bars on stiff arms, and those arms twisted the legs. Now the slings carry the weight up to the hubs, so the legs mostly get *pushed* along their length. Tubes are much better at that than at being bent.

## How the design changed

![Four versions of the design with their weights](images/versions.png)

- **Version 1** was a kit of loose tubes and pins, which is slow to put together.
- **Version 2** folded into one bundle, but it failed its safety review.
- **Version 3** put strength first and worried about weight later. It worked on paper, but nobody wants to carry 71 kg.
- **Version 4** changed how the load travels through the frame. That saved far more weight than thinner tubes ever could.

The full story, with every failure and why I made each choice, is in **[DESIGN_HISTORY.md](DESIGN_HISTORY.md)**.

The biggest lesson so far: **passing a stress test doesn't mean a design is safe.** Several versions passed every test and still had serious problems, because the tests only covered the loads I had thought of.

## The engineering behind it

**Statics.** I treat the frame as a set of free bodies and balance the forces on each one. For example, how hard can you pull sideways before it tips? Take moments about the feet on one side:

$$H \times 2200 = (1275 + 249) \times 945 \quad\Rightarrow\quad H \approx 655 \text{ N}$$

Here 1275 N is a 130 kg person and 249 N is the frame. If only half of the person's weight is on the bar, it drops to about 381 N. That's why swinging isn't allowed.

**Strength of materials.** The bar bends the most in the middle. With twice body weight on it and pinned ends, the bending moment is 390 N·m and the stress is about 172 MPa. The steel yields at 435 MPa, so the *safety factor* is about 2.5. My target is 2.

**Material science.** Each part gets the material that suits how it could fail:

| Part | Material | Why |
|---|---|---|
| Bar and hubs | 4130 steel | Strong, stiff and easy to weld |
| Leg tubes | 6005A and 6061 aluminum | Light, and sold in sizes that slide together |
| Collars on the legs | 7075 aluminum | Very strong for its weight, and doesn't need welding |
| Slings and foot strap | HMPE webbing | Barely stretches and weighs almost nothing |

<details>
<summary><b>Estimated safety factors for the parts with the least to spare</b></summary>

| Part | Load | Safety factor | Target |
|---|---|---|---|
| Bar | 2.5 × body weight, off-center | 2.04 | 1.5 |
| Hub | Hard dip on one side | 2.10 | 2 |
| Leg tube 4 | Hard dip, one foot slipping | 2.25 | 2 |
| Leg tube 3 | Hard dip on one side | 2.31 | 2 |

</details>

## Drawings

All 13 sheets are in one [PDF drawing set](drawings/drawing-set.pdf).

| Sheet | What it shows |
|---|---|
| [FPS-001](drawings/FPS-001.png) | The whole station, set up |
| [FPS-002](drawings/FPS-002.png) | The whole station, folded |
| [FPS-003](drawings/FPS-003.png) | One leg, with a cut through a lock |
| [FPS-004](drawings/FPS-004.png) | The hub |
| [FPS-005](drawings/FPS-005.png) | The pull-up bar and dip bar |
| [FPS-006](drawings/FPS-006.png) | The foot tube and its height holes |
| [FPS-007](drawings/FPS-007.png) | Numbered assembly and parts list |
| [FPS-008](drawings/FPS-008.png) | Free-body diagrams and hand checks |
| [FPS-009](drawings/FPS-009.png) | Leg tubes 1 to 4 and their holes |
| [FPS-010](drawings/FPS-010.png) | The collar that holds a dip arm |
| [FPS-011](drawings/FPS-011.png) | The dip arm |
| [FPS-012](drawings/FPS-012.png) | Small parts, and what to ask for when buying the rest |
| [FPS-013](drawings/FPS-013.png) | The flat plates that make a hub |

I found a gap by using them. When I modeled the dip bar in Onshape from sheet 5, the holes had no sizes. Checking the rest turned up more missing dimensions, so I went to revision B and added five sheets.

[![General arrangement drawing](drawings/FPS-001.png)](drawings/FPS-001.png)

<details>
<summary><b>Show two more sheets</b></summary>

[![Leg drawing with a section through a lock](drawings/FPS-003.png)](drawings/FPS-003.png)

[![Free-body diagrams](drawings/FPS-008.png)](drawings/FPS-008.png)

</details>

## What still worries me

- It leans on the foot strap. If the strap is missing and a foot slips, a leg could buckle.
- The strap is also easy to trip on.
- Nobody has tested the spring pins, and I haven't found a load rating for them.
- At the two lower heights, the pins have about half the safety margin.
- Two details still don't work on paper: a screw hole on leg tube 4 lands in the tube's corner, and the foot fitting has no threaded hole for its rubber foot.
- The latest fixes haven't had their own safety review yet.
- Parts alone would cost about $2,000, and a lot of that is a guess.

The full list of what I still have to do, with every test, is in **[NEXT_STEPS.md](NEXT_STEPS.md)**. If I decide to build it, my plan is in **[MAKING_IT.md](MAKING_IT.md)**. It starts with a single leg.

### Where the project stands

- [x] Design four versions and compare them
- [x] Make the drawings and an interactive 3D model
- [x] Model my first part myself in Onshape (the dip bar)
- [ ] Repeat the calculations myself, by hand and in Ansys
- [ ] Get the design checked by an engineer
- [ ] Build and load one leg
- [ ] Build and test the whole station

## Why I'm doing this

I want to learn 3D design, engineering drawings and simulation by working on something I'd really use. It's also a way to apply my first year of engineering classes, especially material science, statics and dynamics.

**I used AI on this project, and I want to be clear about how.** I came up with the idea, set the requirements, compared it with products you can buy, and made the calls on what to change. Claude did the CAD modeling, the first simulations and these drawings under my direction, and ChatGPT helped with some of the research. My job now is to check all of it myself, by hand, in Ansys, and then with real parts.

## What's in this repo

<details>
<summary><b>Show the folders</b></summary>

```
README.md            You are here
DESIGN_HISTORY.md    Every version, what failed and why I changed it
NEXT_STEPS.md        What's left to do, and every test
MAKING_IT.md         How I'd build it, one leg first
drawings/            Engineering drawings (PDF and PNG)
model/               3D files: STEP for CAD, STL for viewing
  parts/             One file for each main part
  source/            The text that describes each part
analysis/            Python calculations and their results
history/             3D files and pictures of the older versions
docs/                The interactive 3D viewer
images/              Pictures and the folding animation
```

</details>
