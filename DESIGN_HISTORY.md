# How the design got here

This is the whole story: what I tried, what failed, and why I changed it. I'm keeping the failures in because I learned the most from them.

Nothing here was ever built. "Failed" means it failed a computer check or a design review. The reviews were done by AI. No engineer has reviewed any version yet.

![Four versions side by side](images/versions.png)

- [The short version](#the-short-version)
- [Version 1: a kit of tubes and pins](#version-1-a-kit-of-tubes-and-pins)
- [Version 2: one piece that folds](#version-2-one-piece-that-folds)
- [Version 3: strength first](#version-3-strength-first)
- [Version 4: the folding table](#version-4-the-folding-table)
- [Other layouts I tried](#other-layouts-i-tried)
- [The main decisions](#the-main-decisions)
- [What I learned](#what-i-learned)

## The short version

| Version | Weight | Folded size | What went wrong | What I changed next |
|---|---|---|---|---|
| 1 | 21.6 kg | A bag of loose parts | Too slow to put together | Everything stays connected and folds |
| 2 | 40.3 kg | 542 × 271 × 235 mm | The leg locks couldn't close, plus nine other faults | New locks, wider feet, longer bundle |
| 3 | 70.7 kg | About 770 mm long | Far too heavy | A new way to carry the load |
| 4, first draft | 24.7 kg | About 750 mm long | Loose collars, weak welds, rubbing slings | Fixed each one |
| 4, now | 25.4 kg | 750 × 390 × 225 mm | Not reviewed again yet | See [NEXT_STEPS.md](NEXT_STEPS.md) |

![Estimated weight at each step](images/weight-history.png)

Look at the shape of that chart. Almost every fix made the design heavier. The one big drop came from changing how the load travels, not from using thinner tubes.

## Version 1: a kit of tubes and pins

![Version 1 set up](history/version-1-pin-kit/open.png)

**The idea.** Two A-frames hold up the bar. Everything comes apart into short tubes joined by pins, so it fits in a gym bag.

**What failed along the way**

- **The front feet could slide apart.** I had assumed the floor would grip. On a slippery floor, the frame folded. I added a strap between the front feet.
- **The hole for the dip bar weakened the leg.** It was the weakest spot when someone leaned to one side. I went up a tube size and attached the dip bar without a hole there.
- **It tipped too easily.** I moved the feet 300 mm further out, front and back.

Those fixes took it from 14 kg to 21.6 kg.

**Why I dropped it.** It passed its strength checks, but it missed the point. I wanted something I could set up fast, and this was a pile of tubes and pins.

## Version 2: one piece that folds

| Set up | Folded |
|---|---|
| ![Version 2 set up](history/version-2-one-piece-fold/open.png) | ![Version 2 folded](history/version-2-one-piece-fold/folded.png) |

**The idea.** Nothing comes off. The bar folds in the middle, each leg folds at a *knee*, and the tubes slide inside each other. It was inspired by tripods and telescoping ladders.

**The first problem.** Tubes with 1.6 mm walls would get crushed where they overlap. I doubled the walls to 3.2 mm, and the weight went from 31 to 40 kg.

**Then it failed its safety review.** All eight strength checks had passed, with a safety factor of at least 2. The review still found ten faults:

| Fault | Why it matters |
|---|---|
| The pins in the 8 big leg joints couldn't sink all the way in | A leg could slide shut with someone on the bar |
| Some hinge pins had nothing to hold them in | They could work their way out |
| The foot straps could slip off their rods | Without them, the legs overload on a slippery floor |
| The dip bars sat in open hooks | They could lift out |
| A gap near the hub closed to zero | It could crush fingers |
| The hub hinges didn't lock open | You'd be holding over 30 kg with nothing locked |
| It tipped at about 380 N sideways | The feet were too close together |
| A button stuck out of the bar | It sat right where a hand goes |
| I overestimated the strength of welded aluminum | Two leg checks dropped from about 2.1 to between 1.4 and 1.7 |
| The foot screws weren't chosen | Nobody could check them |

**The lesson.** My strength checks treated every lock as closed. They couldn't tell me that the locks *couldn't close*.

## Version 3: strength first

| Set up | Folded |
|---|---|
| ![Version 3 set up](history/version-3-strength-first/open.png) | ![Version 3 folded](history/version-3-strength-first/folded.png) |

**The idea.** Make it work first and worry about weight later.

**What I fixed**

- New locks, with red paint that shows when a pin isn't all the way in.
- No welds in the legs, so the aluminum keeps its full strength.
- Feet almost 1.9 m apart in both directions, with straps all the way around.
- A longer bundle, about 770 mm, so each leg needs fewer sliding joints.

**What went wrong.** The first draft used straps, called *slings*, to hold up the dip arms. I replaced them with thick solid arms that carried the dip load alone. The arms then tried to bend and twist the legs, so everything had to get stronger. It grew from 31 to 48.6 to 70.7 kg.

**Why I dropped it.** It reached its strength targets on paper, but nobody wants to carry 71 kg.

## Version 4: the folding table

| First draft | Now |
|---|---|
| ![Version 4 first draft](history/version-4-first-draft/open.png) | ![Version 4 now](images/station-open.png) |

**The idea.** Stop fighting the bending and get rid of it.

- **The slings came back.** They carry the dip load straight up to the hubs. The arms only keep the dip bars from swinging.
- **The knees are gone.** Each leg swings on one hinge, like a folding table's leg.
- **The bar is one solid tube.** No joint in the middle, where it bends the most.

Now the legs are mostly pushed along their length, so they can be thin. The weight dropped from 70.7 to 24.7 kg.

**The review still found problems.** These are the main ones:

| Fault | Fix |
|---|---|
| The screws on the arm collars had no thread to grip | Four threaded holes in each collar, with screws that lock into the leg |
| The arms needed heat treatment after welding to be strong enough | Each arm is now cut from one piece, with no welds |
| The slings rubbed on metal edges | Moved the locks out of the way, rounded the edges and added sleeves |
| At the lower heights, some locks weren't used | Both locks now catch at all three heights |
| The pull-up bar was too close to your head during dips | Lowered the dip bars by 87 mm |
| The planned load test was too light | Raised it to 325 kg on the bar |

These fixes added 0.7 kg. They haven't been reviewed again yet.

## Other layouts I tried

Before settling on version 4, I compared different frames under the same loads. These weights are for the tubes and bar only.

| Layout | Weight | Result |
|---|---|---|
| Legs with knees and stiff dip arms | 18.7 kg | Failed. The arms reached their limit |
| Steep legs with the dip bars close to them | 17.4 kg | Failed. Unstable when pushed sideways |
| Two posts on flat feet | 17.2 kg | Failed. Safety factor of 1.5, and it swayed 120 mm |
| Two posts, one tube size up | 21.1 kg | Strong enough, but it swayed 53 mm and had six feet to fold |
| **Four legs with slings** | **14.6 kg** | **Passed, so I chose it** |

The calculations are in the [analysis](analysis) folder.

I also looked at stations you can buy, like the BULLBAR 2.0 and the JOROTO JU30. I wanted to learn from them, not copy them. Mine folds much shorter than either: 750 mm, compared with over a meter. But they're real products that people use, and mine is still a model.

## The main decisions

| Decision | Why | What it costs me |
|---|---|---|
| Stands on its own | I can use it in my room or outside, with no drilling | It needs a big footprint, and it can tip |
| 750 mm bundle instead of 550 mm | Fewer sliding joints, so fewer things to go wrong | It won't fit in a small gym bag |
| Slings carry the dip load | It takes most of the bending out of the legs | The slings can wear, so they need checking |
| Steel bar, aluminum legs | Steel where it bends, aluminum where it only gets pushed | Two metals to buy and cut |
| Two locks at every joint | If one doesn't close, the other should hold | 36 small locks, and I haven't found a load rating for them |
| Strap around all four feet | It works even on a slippery floor | You can trip on it, and the frame depends on it |
| Strict reps only | Swinging can tip it | No muscle-ups, which I wanted at the start |

That last one is the biggest compromise. Muscle-ups were part of my first idea, but a freestanding frame this light can't take the swing.

## What I learned

1. **A stress test only answers the question you ask.** Locks, pinch points and tipping need their own checks.
2. **Change the load path before you change the tube size.** Slings saved more weight than any thinner tube.
3. **A sliding joint costs more than it looks.** Each one adds locks, looseness and a place to fail.
4. **Welding weakens heat-treated aluminum.** That's why only the steel parts are welded now.
5. **Ask what happens when something goes wrong.** One slippery foot or one open lock changed the design more than the normal loads did.
6. **Passing on paper isn't proof.** That's what the tests in [NEXT_STEPS.md](NEXT_STEPS.md) are for.
