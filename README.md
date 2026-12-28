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

![Front and side views of the station next to the folded bundle, drawn to the same scale](images/readme/general-arrangement.svg)

| | Current design |
|---|---|
| **Weight** | 25.4 kg |
| **Folded size** | 750 × 390 × 225 mm |
| **Bar height** | 2200, 2138 or 2075 mm |
| **Dip bar height** | 978 mm at full height |
| **Floor space** | about 1.9 × 2.0 m |
| **Setup** | 11 steps for pull-ups, 6 more for dips (counted, not timed) |
| **Designed for** | Strict pull-ups and dips, up to a 130 kg person |
| **Not for** | Kipping, swinging or muscle-ups |

### Spin it right here

Drag to turn it, scroll to zoom. This is a simplified copy, so the page loads fast. The [full 3D model](https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/) has every part and folds.

<!-- The numbers in the next block are the 3D model. Scroll past them to keep editing. -->

```stl
solid station
facet normal 0 -0.88 -0.47
outer loop
vertex -372 -19 2203
vertex -372 -10 2186
vertex 372 -19 2203
endloop
endfacet
facet normal 0 -0.88 -0.47
outer loop
vertex -372 -10 2186
vertex 372 -10 2186
vertex 372 -19 2203
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -372 -10 2186
vertex -372 10 2186
vertex 372 -10 2186
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -372 10 2186
vertex 372 10 2186
vertex 372 -10 2186
endloop
endfacet
facet normal 0 0.88 -0.47
outer loop
vertex -372 10 2186
vertex -372 19 2203
vertex 372 10 2186
endloop
endfacet
facet normal 0 0.88 -0.47
outer loop
vertex -372 19 2203
vertex 372 19 2203
vertex 372 10 2186
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -372 19 2203
vertex -372 10 2219
vertex 372 19 2203
endloop
endfacet
facet normal 0 0.87 0.49
outer loop
vertex -372 10 2219
vertex 372 10 2219
vertex 372 19 2203
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -372 10 2219
vertex -372 -10 2219
vertex 372 10 2219
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -372 -10 2219
vertex 372 -10 2219
vertex 372 10 2219
endloop
endfacet
facet normal 0 -0.87 0.49
outer loop
vertex -372 -10 2219
vertex -372 -19 2203
vertex 372 -10 2219
endloop
endfacet
facet normal 0 -0.87 0.49
outer loop
vertex -372 -19 2203
vertex 372 -19 2203
vertex 372 -10 2219
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 -19 2203
vertex -372 10 2186
vertex -372 -10 2186
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 -19 2203
vertex -372 19 2203
vertex -372 10 2186
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 -19 2203
vertex -372 10 2219
vertex -372 19 2203
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 -19 2203
vertex -372 -10 2219
vertex -372 10 2219
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -19 2203
vertex 372 -10 2186
vertex 372 10 2186
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -19 2203
vertex 372 10 2186
vertex 372 19 2203
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -19 2203
vertex 372 19 2203
vertex 372 10 2219
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -19 2203
vertex 372 10 2219
vertex 372 -10 2219
endloop
endfacet
facet normal 0.97 0.098 0.24
outer loop
vertex 349 -75 2113
vertex 349 -122 2132
vertex 482 -263 1661
endloop
endfacet
facet normal 0.97 0.098 0.24
outer loop
vertex 349 -122 2132
vertex 482 -310 1680
vertex 482 -263 1661
endloop
endfacet
facet normal 0.00016 -0.92 0.38
outer loop
vertex 349 -122 2132
vertex 300 -127 2120
vertex 482 -310 1680
endloop
endfacet
facet normal 0.00016 -0.92 0.38
outer loop
vertex 300 -127 2120
vertex 433 -315 1668
vertex 482 -310 1680
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 300 -127 2120
vertex 300 -80 2100
vertex 433 -315 1668
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 300 -80 2100
vertex 433 -268 1648
vertex 433 -315 1668
endloop
endfacet
facet normal 0.0071 0.92 -0.38
outer loop
vertex 300 -80 2100
vertex 349 -75 2113
vertex 433 -268 1648
endloop
endfacet
facet normal 0.0071 0.92 -0.38
outer loop
vertex 349 -75 2113
vertex 482 -263 1661
vertex 433 -268 1648
endloop
endfacet
facet normal 0.97 0.1 0.24
outer loop
vertex 454 -231 1746
vertex 454 -272 1763
vertex 578 -406 1324
endloop
endfacet
facet normal 0.97 0.1 0.24
outer loop
vertex 454 -272 1763
vertex 578 -447 1341
vertex 578 -406 1324
endloop
endfacet
facet normal 0.0088 -0.92 0.39
outer loop
vertex 454 -272 1763
vertex 411 -277 1752
vertex 578 -447 1341
endloop
endfacet
facet normal 0.0088 -0.92 0.39
outer loop
vertex 411 -277 1752
vertex 535 -452 1330
vertex 578 -447 1341
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 411 -277 1752
vertex 411 -236 1735
vertex 535 -452 1330
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 411 -236 1735
vertex 535 -411 1313
vertex 535 -452 1330
endloop
endfacet
facet normal -0.0088 0.92 -0.39
outer loop
vertex 411 -236 1735
vertex 454 -231 1746
vertex 535 -411 1313
endloop
endfacet
facet normal -0.0088 0.92 -0.39
outer loop
vertex 454 -231 1746
vertex 578 -406 1324
vertex 535 -411 1313
endloop
endfacet
facet normal 0.97 0.097 0.24
outer loop
vertex 550 -375 1409
vertex 550 -410 1423
vertex 693 -576 922
endloop
endfacet
facet normal 0.97 0.1 0.24
outer loop
vertex 550 -410 1423
vertex 693 -612 937
vertex 693 -576 922
endloop
endfacet
facet normal 0.006 -0.92 0.39
outer loop
vertex 550 -410 1423
vertex 513 -414 1414
vertex 693 -612 937
endloop
endfacet
facet normal -0.017 -0.93 0.38
outer loop
vertex 513 -414 1414
vertex 656 -615 928
vertex 693 -612 937
endloop
endfacet
facet normal -0.96 -0.1 -0.24
outer loop
vertex 513 -414 1414
vertex 513 -378 1399
vertex 656 -615 928
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 513 -378 1399
vertex 656 -580 913
vertex 656 -615 928
endloop
endfacet
facet normal 0.027 0.93 -0.38
outer loop
vertex 513 -378 1399
vertex 550 -375 1409
vertex 656 -580 913
endloop
endfacet
facet normal -0.0067 0.92 -0.38
outer loop
vertex 550 -375 1409
vertex 693 -576 922
vertex 656 -580 913
endloop
endfacet
facet normal 0.97 0.1 0.24
outer loop
vertex 665 -545 1007
vertex 665 -574 1019
vertex 819 -762 483
endloop
endfacet
facet normal 0.97 0.097 0.24
outer loop
vertex 665 -574 1019
vertex 819 -792 495
vertex 819 -762 483
endloop
endfacet
facet normal 0.0025 -0.92 0.38
outer loop
vertex 665 -574 1019
vertex 634 -577 1012
vertex 819 -792 495
endloop
endfacet
facet normal 0.0025 -0.92 0.38
outer loop
vertex 634 -577 1012
vertex 788 -795 488
vertex 819 -792 495
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 634 -577 1012
vertex 634 -548 1000
vertex 788 -795 488
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 634 -548 1000
vertex 788 -765 475
vertex 788 -795 488
endloop
endfacet
facet normal -0.003 0.92 -0.38
outer loop
vertex 634 -548 1000
vertex 665 -545 1007
vertex 788 -765 475
endloop
endfacet
facet normal 0.0087 0.92 -0.38
outer loop
vertex 665 -545 1007
vertex 819 -762 483
vertex 788 -765 475
endloop
endfacet
facet normal 0.97 0.1 0.24
outer loop
vertex 791 -730 568
vertex 791 -754 578
vertex 950 -956 24
endloop
endfacet
facet normal 0.97 0.1 0.24
outer loop
vertex 791 -754 578
vertex 950 -980 34
vertex 950 -956 24
endloop
endfacet
facet normal -0.017 -0.93 0.38
outer loop
vertex 791 -754 578
vertex 766 -756 572
vertex 950 -980 34
endloop
endfacet
facet normal -0.018 -0.93 0.38
outer loop
vertex 766 -756 572
vertex 926 -982 28
vertex 950 -980 34
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 766 -756 572
vertex 766 -733 562
vertex 926 -982 28
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 766 -733 562
vertex 926 -959 18
vertex 926 -982 28
endloop
endfacet
facet normal -0.017 0.92 -0.39
outer loop
vertex 766 -733 562
vertex 791 -730 568
vertex 926 -959 18
endloop
endfacet
facet normal -0.018 0.92 -0.39
outer loop
vertex 791 -730 568
vertex 950 -956 24
vertex 926 -959 18
endloop
endfacet
facet normal -0.022 0.017 -1
outer loop
vertex 632 -591 924
vertex 618 -609 924
vertex 289 -322 936
endloop
endfacet
facet normal -0.022 0.017 -1
outer loop
vertex 618 -609 924
vertex 275 -340 936
vertex 289 -322 936
endloop
endfacet
facet normal -0.62 -0.79 0.028
outer loop
vertex 618 -609 924
vertex 619 -609 946
vertex 275 -340 936
endloop
endfacet
facet normal -0.62 -0.79 0.028
outer loop
vertex 619 -609 946
vertex 276 -340 958
vertex 275 -340 936
endloop
endfacet
facet normal 0.022 -0.017 1
outer loop
vertex 619 -609 946
vertex 632 -592 946
vertex 276 -340 958
endloop
endfacet
facet normal 0.021 -0.018 1
outer loop
vertex 632 -592 946
vertex 290 -323 958
vertex 276 -340 958
endloop
endfacet
facet normal 0.62 0.78 0.036
outer loop
vertex 632 -592 946
vertex 632 -591 924
vertex 290 -323 958
endloop
endfacet
facet normal 0.62 0.79 0.0077
outer loop
vertex 632 -591 924
vertex 289 -322 936
vertex 290 -323 958
endloop
endfacet
facet normal 0.96 -0.098 0.24
outer loop
vertex 349 55 2132
vertex 349 8 2113
vertex 482 242 1680
endloop
endfacet
facet normal 0.96 -0.098 0.24
outer loop
vertex 349 8 2113
vertex 482 195 1661
vertex 482 242 1680
endloop
endfacet
facet normal 0.0066 -0.92 -0.38
outer loop
vertex 349 8 2113
vertex 300 13 2100
vertex 482 195 1661
endloop
endfacet
facet normal 0.0066 -0.92 -0.38
outer loop
vertex 300 13 2100
vertex 433 200 1648
vertex 482 195 1661
endloop
endfacet
facet normal -0.96 0.1 -0.24
outer loop
vertex 300 13 2100
vertex 300 60 2120
vertex 433 200 1648
endloop
endfacet
facet normal -0.96 0.1 -0.24
outer loop
vertex 300 60 2120
vertex 433 247 1668
vertex 433 200 1648
endloop
endfacet
facet normal 0.00062 0.92 0.38
outer loop
vertex 300 60 2120
vertex 349 55 2132
vertex 433 247 1668
endloop
endfacet
facet normal 0.00062 0.92 0.38
outer loop
vertex 349 55 2132
vertex 482 242 1680
vertex 433 247 1668
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 454 205 1763
vertex 454 164 1746
vertex 578 380 1341
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 454 164 1746
vertex 578 339 1324
vertex 578 380 1341
endloop
endfacet
facet normal 0.011 -0.92 -0.38
outer loop
vertex 454 164 1746
vertex 411 168 1735
vertex 578 339 1324
endloop
endfacet
facet normal 0.011 -0.92 -0.38
outer loop
vertex 411 168 1735
vertex 535 343 1313
vertex 578 339 1324
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 411 168 1735
vertex 411 209 1752
vertex 535 343 1313
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 411 209 1752
vertex 535 384 1330
vertex 535 343 1313
endloop
endfacet
facet normal -0.011 0.92 0.38
outer loop
vertex 411 209 1752
vertex 454 205 1763
vertex 535 384 1330
endloop
endfacet
facet normal -0.011 0.92 0.38
outer loop
vertex 454 205 1763
vertex 578 380 1341
vertex 535 384 1330
endloop
endfacet
facet normal 0.97 -0.097 0.24
outer loop
vertex 550 342 1423
vertex 550 307 1409
vertex 693 544 937
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 550 307 1409
vertex 693 509 922
vertex 693 544 937
endloop
endfacet
facet normal 0.0034 -0.92 -0.38
outer loop
vertex 550 307 1409
vertex 513 311 1399
vertex 693 509 922
endloop
endfacet
facet normal -0.006 -0.92 -0.39
outer loop
vertex 513 311 1399
vertex 656 513 913
vertex 693 509 922
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 513 311 1399
vertex 513 346 1414
vertex 656 513 913
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 513 346 1414
vertex 656 548 928
vertex 656 513 913
endloop
endfacet
facet normal 0.006 0.92 0.39
outer loop
vertex 513 346 1414
vertex 550 342 1423
vertex 656 548 928
endloop
endfacet
facet normal 0.006 0.92 0.39
outer loop
vertex 550 342 1423
vertex 693 544 937
vertex 656 548 928
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 665 506 1019
vertex 665 477 1007
vertex 819 724 495
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 665 477 1007
vertex 819 695 483
vertex 819 724 495
endloop
endfacet
facet normal -0.0025 -0.92 -0.38
outer loop
vertex 665 477 1007
vertex 634 480 1000
vertex 819 695 483
endloop
endfacet
facet normal 0.0089 -0.92 -0.38
outer loop
vertex 634 480 1000
vertex 788 698 475
vertex 819 695 483
endloop
endfacet
facet normal -0.97 0.097 -0.24
outer loop
vertex 634 480 1000
vertex 634 510 1012
vertex 788 698 475
endloop
endfacet
facet normal -0.97 0.11 -0.24
outer loop
vertex 634 510 1012
vertex 788 727 488
vertex 788 698 475
endloop
endfacet
facet normal 0.031 0.92 0.39
outer loop
vertex 634 510 1012
vertex 665 506 1019
vertex 788 727 488
endloop
endfacet
facet normal 0.0025 0.92 0.38
outer loop
vertex 665 506 1019
vertex 819 724 495
vertex 788 727 488
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 791 686 578
vertex 791 663 568
vertex 950 912 34
endloop
endfacet
facet normal 0.97 -0.1 0.24
outer loop
vertex 791 663 568
vertex 950 889 24
vertex 950 912 34
endloop
endfacet
facet normal 0.017 -0.93 -0.38
outer loop
vertex 791 663 568
vertex 766 665 562
vertex 950 889 24
endloop
endfacet
facet normal 0.018 -0.93 -0.38
outer loop
vertex 766 665 562
vertex 926 891 18
vertex 950 889 24
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 766 665 562
vertex 766 689 572
vertex 926 891 18
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 766 689 572
vertex 926 915 28
vertex 926 891 18
endloop
endfacet
facet normal 0.017 0.92 0.39
outer loop
vertex 766 689 572
vertex 791 686 578
vertex 926 915 28
endloop
endfacet
facet normal 0.018 0.92 0.39
outer loop
vertex 791 686 578
vertex 950 912 34
vertex 926 915 28
endloop
endfacet
facet normal -0.021 -0.017 -1
outer loop
vertex 618 541 924
vertex 632 524 924
vertex 275 272 936
endloop
endfacet
facet normal -0.021 -0.017 -1
outer loop
vertex 632 524 924
vertex 289 255 936
vertex 275 272 936
endloop
endfacet
facet normal 0.62 -0.79 0
outer loop
vertex 632 524 924
vertex 632 524 946
vertex 289 255 936
endloop
endfacet
facet normal 0.62 -0.79 -0.028
outer loop
vertex 632 524 946
vertex 290 255 958
vertex 289 255 936
endloop
endfacet
facet normal 0.022 0.017 1
outer loop
vertex 632 524 946
vertex 619 541 946
vertex 290 255 958
endloop
endfacet
facet normal 0.021 0.017 1
outer loop
vertex 619 541 946
vertex 276 272 958
vertex 290 255 958
endloop
endfacet
facet normal -0.62 0.79 0.028
outer loop
vertex 619 541 946
vertex 618 541 924
vertex 276 272 958
endloop
endfacet
facet normal -0.62 0.79 0.028
outer loop
vertex 618 541 924
vertex 275 272 936
vertex 276 272 958
endloop
endfacet
facet normal -0.97 -0.098 0.24
outer loop
vertex -349 75 2113
vertex -349 122 2132
vertex -482 263 1661
endloop
endfacet
facet normal -0.97 -0.098 0.24
outer loop
vertex -349 122 2132
vertex -482 310 1680
vertex -482 263 1661
endloop
endfacet
facet normal -0.00016 0.92 0.38
outer loop
vertex -349 122 2132
vertex -300 127 2120
vertex -482 310 1680
endloop
endfacet
facet normal -0.00016 0.92 0.38
outer loop
vertex -300 127 2120
vertex -433 315 1668
vertex -482 310 1680
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -300 127 2120
vertex -300 80 2100
vertex -433 315 1668
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -300 80 2100
vertex -433 268 1648
vertex -433 315 1668
endloop
endfacet
facet normal -0.0071 -0.92 -0.38
outer loop
vertex -300 80 2100
vertex -349 75 2113
vertex -433 268 1648
endloop
endfacet
facet normal -0.0071 -0.92 -0.38
outer loop
vertex -349 75 2113
vertex -482 263 1661
vertex -433 268 1648
endloop
endfacet
facet normal -0.97 -0.1 0.24
outer loop
vertex -454 231 1746
vertex -454 272 1763
vertex -578 406 1324
endloop
endfacet
facet normal -0.97 -0.1 0.24
outer loop
vertex -454 272 1763
vertex -578 447 1341
vertex -578 406 1324
endloop
endfacet
facet normal -0.0088 0.92 0.39
outer loop
vertex -454 272 1763
vertex -411 277 1752
vertex -578 447 1341
endloop
endfacet
facet normal -0.0088 0.92 0.39
outer loop
vertex -411 277 1752
vertex -535 452 1330
vertex -578 447 1341
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -411 277 1752
vertex -411 236 1735
vertex -535 452 1330
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -411 236 1735
vertex -535 411 1313
vertex -535 452 1330
endloop
endfacet
facet normal 0.0088 -0.92 -0.39
outer loop
vertex -411 236 1735
vertex -454 231 1746
vertex -535 411 1313
endloop
endfacet
facet normal 0.0088 -0.92 -0.39
outer loop
vertex -454 231 1746
vertex -578 406 1324
vertex -535 411 1313
endloop
endfacet
facet normal -0.97 -0.097 0.24
outer loop
vertex -550 375 1409
vertex -550 410 1423
vertex -693 576 922
endloop
endfacet
facet normal -0.97 -0.1 0.24
outer loop
vertex -550 410 1423
vertex -693 612 937
vertex -693 576 922
endloop
endfacet
facet normal -0.006 0.92 0.39
outer loop
vertex -550 410 1423
vertex -513 414 1414
vertex -693 612 937
endloop
endfacet
facet normal 0.017 0.93 0.38
outer loop
vertex -513 414 1414
vertex -656 615 928
vertex -693 612 937
endloop
endfacet
facet normal 0.96 0.1 -0.24
outer loop
vertex -513 414 1414
vertex -513 378 1399
vertex -656 615 928
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -513 378 1399
vertex -656 580 913
vertex -656 615 928
endloop
endfacet
facet normal -0.027 -0.93 -0.38
outer loop
vertex -513 378 1399
vertex -550 375 1409
vertex -656 580 913
endloop
endfacet
facet normal 0.0067 -0.92 -0.38
outer loop
vertex -550 375 1409
vertex -693 576 922
vertex -656 580 913
endloop
endfacet
facet normal -0.97 -0.1 0.24
outer loop
vertex -665 545 1007
vertex -665 574 1019
vertex -819 762 483
endloop
endfacet
facet normal -0.97 -0.097 0.24
outer loop
vertex -665 574 1019
vertex -819 792 495
vertex -819 762 483
endloop
endfacet
facet normal -0.0025 0.92 0.38
outer loop
vertex -665 574 1019
vertex -634 577 1012
vertex -819 792 495
endloop
endfacet
facet normal -0.0025 0.92 0.38
outer loop
vertex -634 577 1012
vertex -788 795 488
vertex -819 792 495
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -634 577 1012
vertex -634 548 1000
vertex -788 795 488
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -634 548 1000
vertex -788 765 475
vertex -788 795 488
endloop
endfacet
facet normal 0.003 -0.92 -0.38
outer loop
vertex -634 548 1000
vertex -665 545 1007
vertex -788 765 475
endloop
endfacet
facet normal -0.0087 -0.92 -0.38
outer loop
vertex -665 545 1007
vertex -819 762 483
vertex -788 765 475
endloop
endfacet
facet normal -0.97 -0.1 0.24
outer loop
vertex -791 730 568
vertex -791 754 578
vertex -950 956 24
endloop
endfacet
facet normal -0.97 -0.1 0.24
outer loop
vertex -791 754 578
vertex -950 980 34
vertex -950 956 24
endloop
endfacet
facet normal 0.017 0.93 0.38
outer loop
vertex -791 754 578
vertex -766 756 572
vertex -950 980 34
endloop
endfacet
facet normal 0.018 0.93 0.38
outer loop
vertex -766 756 572
vertex -926 982 28
vertex -950 980 34
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -766 756 572
vertex -766 733 562
vertex -926 982 28
endloop
endfacet
facet normal 0.97 0.1 -0.24
outer loop
vertex -766 733 562
vertex -926 959 18
vertex -926 982 28
endloop
endfacet
facet normal 0.017 -0.92 -0.39
outer loop
vertex -766 733 562
vertex -791 730 568
vertex -926 959 18
endloop
endfacet
facet normal 0.018 -0.92 -0.39
outer loop
vertex -791 730 568
vertex -950 956 24
vertex -926 959 18
endloop
endfacet
facet normal 0.022 -0.017 -1
outer loop
vertex -632 591 924
vertex -618 609 924
vertex -289 322 936
endloop
endfacet
facet normal 0.022 -0.017 -1
outer loop
vertex -618 609 924
vertex -275 340 936
vertex -289 322 936
endloop
endfacet
facet normal 0.62 0.79 0.028
outer loop
vertex -618 609 924
vertex -619 609 946
vertex -275 340 936
endloop
endfacet
facet normal 0.62 0.79 0.028
outer loop
vertex -619 609 946
vertex -276 340 958
vertex -275 340 936
endloop
endfacet
facet normal -0.022 0.017 1
outer loop
vertex -619 609 946
vertex -632 592 946
vertex -276 340 958
endloop
endfacet
facet normal -0.021 0.018 1
outer loop
vertex -632 592 946
vertex -290 323 958
vertex -276 340 958
endloop
endfacet
facet normal -0.62 -0.78 0.036
outer loop
vertex -632 592 946
vertex -632 591 924
vertex -290 323 958
endloop
endfacet
facet normal -0.62 -0.79 0.0077
outer loop
vertex -632 591 924
vertex -289 322 936
vertex -290 323 958
endloop
endfacet
facet normal -0.96 0.098 0.24
outer loop
vertex -349 -55 2132
vertex -349 -8 2113
vertex -482 -242 1680
endloop
endfacet
facet normal -0.96 0.098 0.24
outer loop
vertex -349 -8 2113
vertex -482 -195 1661
vertex -482 -242 1680
endloop
endfacet
facet normal -0.0066 0.92 -0.38
outer loop
vertex -349 -8 2113
vertex -300 -13 2100
vertex -482 -195 1661
endloop
endfacet
facet normal -0.0066 0.92 -0.38
outer loop
vertex -300 -13 2100
vertex -433 -200 1648
vertex -482 -195 1661
endloop
endfacet
facet normal 0.96 -0.1 -0.24
outer loop
vertex -300 -13 2100
vertex -300 -60 2120
vertex -433 -200 1648
endloop
endfacet
facet normal 0.96 -0.1 -0.24
outer loop
vertex -300 -60 2120
vertex -433 -247 1668
vertex -433 -200 1648
endloop
endfacet
facet normal -0.00062 -0.92 0.38
outer loop
vertex -300 -60 2120
vertex -349 -55 2132
vertex -433 -247 1668
endloop
endfacet
facet normal -0.00062 -0.92 0.38
outer loop
vertex -349 -55 2132
vertex -482 -242 1680
vertex -433 -247 1668
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -454 -205 1763
vertex -454 -164 1746
vertex -578 -380 1341
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -454 -164 1746
vertex -578 -339 1324
vertex -578 -380 1341
endloop
endfacet
facet normal -0.011 0.92 -0.38
outer loop
vertex -454 -164 1746
vertex -411 -168 1735
vertex -578 -339 1324
endloop
endfacet
facet normal -0.011 0.92 -0.38
outer loop
vertex -411 -168 1735
vertex -535 -343 1313
vertex -578 -339 1324
endloop
endfacet
facet normal 0.97 -0.1 -0.24
outer loop
vertex -411 -168 1735
vertex -411 -209 1752
vertex -535 -343 1313
endloop
endfacet
facet normal 0.97 -0.1 -0.24
outer loop
vertex -411 -209 1752
vertex -535 -384 1330
vertex -535 -343 1313
endloop
endfacet
facet normal 0.011 -0.92 0.38
outer loop
vertex -411 -209 1752
vertex -454 -205 1763
vertex -535 -384 1330
endloop
endfacet
facet normal 0.011 -0.92 0.38
outer loop
vertex -454 -205 1763
vertex -578 -380 1341
vertex -535 -384 1330
endloop
endfacet
facet normal -0.97 0.097 0.24
outer loop
vertex -550 -342 1423
vertex -550 -307 1409
vertex -693 -544 937
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -550 -307 1409
vertex -693 -509 922
vertex -693 -544 937
endloop
endfacet
facet normal -0.0034 0.92 -0.38
outer loop
vertex -550 -307 1409
vertex -513 -311 1399
vertex -693 -509 922
endloop
endfacet
facet normal 0.006 0.92 -0.39
outer loop
vertex -513 -311 1399
vertex -656 -513 913
vertex -693 -509 922
endloop
endfacet
facet normal 0.97 -0.1 -0.24
outer loop
vertex -513 -311 1399
vertex -513 -346 1414
vertex -656 -513 913
endloop
endfacet
facet normal 0.97 -0.1 -0.24
outer loop
vertex -513 -346 1414
vertex -656 -548 928
vertex -656 -513 913
endloop
endfacet
facet normal -0.006 -0.92 0.39
outer loop
vertex -513 -346 1414
vertex -550 -342 1423
vertex -656 -548 928
endloop
endfacet
facet normal -0.006 -0.92 0.39
outer loop
vertex -550 -342 1423
vertex -693 -544 937
vertex -656 -548 928
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -665 -506 1019
vertex -665 -477 1007
vertex -819 -724 495
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -665 -477 1007
vertex -819 -695 483
vertex -819 -724 495
endloop
endfacet
facet normal 0.0025 0.92 -0.38
outer loop
vertex -665 -477 1007
vertex -634 -480 1000
vertex -819 -695 483
endloop
endfacet
facet normal -0.0089 0.92 -0.38
outer loop
vertex -634 -480 1000
vertex -788 -698 475
vertex -819 -695 483
endloop
endfacet
facet normal 0.97 -0.097 -0.24
outer loop
vertex -634 -480 1000
vertex -634 -510 1012
vertex -788 -698 475
endloop
endfacet
facet normal 0.97 -0.11 -0.24
outer loop
vertex -634 -510 1012
vertex -788 -727 488
vertex -788 -698 475
endloop
endfacet
facet normal -0.031 -0.92 0.39
outer loop
vertex -634 -510 1012
vertex -665 -506 1019
vertex -788 -727 488
endloop
endfacet
facet normal -0.0025 -0.92 0.38
outer loop
vertex -665 -506 1019
vertex -819 -724 495
vertex -788 -727 488
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -791 -686 578
vertex -791 -663 568
vertex -950 -912 34
endloop
endfacet
facet normal -0.97 0.1 0.24
outer loop
vertex -791 -663 568
vertex -950 -889 24
vertex -950 -912 34
endloop
endfacet
facet normal -0.017 0.93 -0.38
outer loop
vertex -791 -663 568
vertex -766 -665 562
vertex -950 -889 24
endloop
endfacet
facet normal -0.018 0.93 -0.38
outer loop
vertex -766 -665 562
vertex -926 -891 18
vertex -950 -889 24
endloop
endfacet
facet normal 0.97 -0.1 -0.24
outer loop
vertex -766 -665 562
vertex -766 -689 572
vertex -926 -891 18
endloop
endfacet
facet normal 0.97 -0.1 -0.24
outer loop
vertex -766 -689 572
vertex -926 -915 28
vertex -926 -891 18
endloop
endfacet
facet normal -0.017 -0.92 0.39
outer loop
vertex -766 -689 572
vertex -791 -686 578
vertex -926 -915 28
endloop
endfacet
facet normal -0.018 -0.92 0.39
outer loop
vertex -791 -686 578
vertex -950 -912 34
vertex -926 -915 28
endloop
endfacet
facet normal 0.021 0.017 -1
outer loop
vertex -618 -541 924
vertex -632 -524 924
vertex -275 -272 936
endloop
endfacet
facet normal 0.021 0.017 -1
outer loop
vertex -632 -524 924
vertex -289 -255 936
vertex -275 -272 936
endloop
endfacet
facet normal -0.62 0.79 0
outer loop
vertex -632 -524 924
vertex -632 -524 946
vertex -289 -255 936
endloop
endfacet
facet normal -0.62 0.79 -0.028
outer loop
vertex -632 -524 946
vertex -290 -255 958
vertex -289 -255 936
endloop
endfacet
facet normal -0.022 -0.017 1
outer loop
vertex -632 -524 946
vertex -619 -541 946
vertex -290 -255 958
endloop
endfacet
facet normal -0.021 -0.017 1
outer loop
vertex -619 -541 946
vertex -276 -272 958
vertex -290 -255 958
endloop
endfacet
facet normal 0.62 -0.79 0.028
outer loop
vertex -619 -541 946
vertex -618 -541 924
vertex -276 -272 958
endloop
endfacet
facet normal 0.62 -0.79 0.028
outer loop
vertex -618 -541 924
vertex -275 -272 936
vertex -276 -272 958
endloop
endfacet
facet normal 0.88 0 -0.47
outer loop
vertex 319 -371 981
vertex 310 -371 964
vertex 319 303 981
endloop
endfacet
facet normal 0.88 0 -0.47
outer loop
vertex 310 -371 964
vertex 310 303 964
vertex 319 303 981
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 310 -371 964
vertex 291 -371 964
vertex 310 303 964
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 291 -371 964
vertex 291 303 964
vertex 310 303 964
endloop
endfacet
facet normal -0.86 0 -0.51
outer loop
vertex 291 -371 964
vertex 281 -371 981
vertex 291 303 964
endloop
endfacet
facet normal -0.86 0 -0.51
outer loop
vertex 281 -371 981
vertex 281 303 981
vertex 291 303 964
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex 281 -371 981
vertex 291 -371 997
vertex 281 303 981
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex 291 -371 997
vertex 291 303 997
vertex 281 303 981
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 291 -371 997
vertex 310 -371 997
vertex 291 303 997
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 310 -371 997
vertex 310 303 997
vertex 291 303 997
endloop
endfacet
facet normal 0.87 0 0.49
outer loop
vertex 310 -371 997
vertex 319 -371 981
vertex 310 303 997
endloop
endfacet
facet normal 0.87 0 0.49
outer loop
vertex 319 -371 981
vertex 319 303 981
vertex 310 303 997
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 319 -371 981
vertex 291 -371 964
vertex 310 -371 964
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 319 -371 981
vertex 281 -371 981
vertex 291 -371 964
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 319 -371 981
vertex 291 -371 997
vertex 281 -371 981
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 319 -371 981
vertex 310 -371 997
vertex 291 -371 997
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 319 303 981
vertex 310 303 964
vertex 291 303 964
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 319 303 981
vertex 291 303 964
vertex 281 303 981
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 319 303 981
vertex 281 303 981
vertex 291 303 997
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 319 303 981
vertex 291 303 997
vertex 310 303 997
endloop
endfacet
facet normal 0.88 0 -0.47
outer loop
vertex -281 -303 981
vertex -290 -303 964
vertex -281 371 981
endloop
endfacet
facet normal 0.88 0 -0.47
outer loop
vertex -290 -303 964
vertex -290 371 964
vertex -281 371 981
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -290 -303 964
vertex -309 -303 964
vertex -290 371 964
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -309 -303 964
vertex -309 371 964
vertex -290 371 964
endloop
endfacet
facet normal -0.86 0 -0.51
outer loop
vertex -309 -303 964
vertex -319 -303 981
vertex -309 371 964
endloop
endfacet
facet normal -0.86 0 -0.51
outer loop
vertex -319 -303 981
vertex -319 371 981
vertex -309 371 964
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex -319 -303 981
vertex -309 -303 997
vertex -319 371 981
endloop
endfacet
facet normal -0.85 0 0.53
outer loop
vertex -309 -303 997
vertex -309 371 997
vertex -319 371 981
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -309 -303 997
vertex -290 -303 997
vertex -309 371 997
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -290 -303 997
vertex -290 371 997
vertex -309 371 997
endloop
endfacet
facet normal 0.87 0 0.49
outer loop
vertex -290 -303 997
vertex -281 -303 981
vertex -290 371 997
endloop
endfacet
facet normal 0.87 0 0.49
outer loop
vertex -281 -303 981
vertex -281 371 981
vertex -290 371 997
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -281 -303 981
vertex -309 -303 964
vertex -290 -303 964
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -281 -303 981
vertex -319 -303 981
vertex -309 -303 964
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -281 -303 981
vertex -309 -303 997
vertex -319 -303 981
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -281 -303 981
vertex -290 -303 997
vertex -309 -303 997
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -281 371 981
vertex -290 371 964
vertex -309 371 964
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -281 371 981
vertex -309 371 964
vertex -319 371 981
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -281 371 981
vertex -319 371 981
vertex -309 371 997
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -281 371 981
vertex -309 371 997
vertex -290 371 997
endloop
endfacet
facet normal -0.49 0.84 -0.22
outer loop
vertex 350 -42 2138
vertex 359 -37 2137
vertex 345 -349 952
endloop
endfacet
facet normal -0.42 0.88 -0.23
outer loop
vertex 359 -37 2137
vertex 354 -345 951
vertex 345 -349 952
endloop
endfacet
facet normal 1 -0.0012 -0.0039
outer loop
vertex 359 -37 2137
vertex 359 -47 2140
vertex 354 -345 951
endloop
endfacet
facet normal 1 -0.0012 -0.0039
outer loop
vertex 359 -47 2140
vertex 354 -355 954
vertex 354 -345 951
endloop
endfacet
facet normal -0.51 -0.83 0.22
outer loop
vertex 359 -47 2140
vertex 350 -42 2138
vertex 354 -355 954
endloop
endfacet
facet normal -0.57 -0.79 0.21
outer loop
vertex 350 -42 2138
vertex 345 -349 952
vertex 354 -355 954
endloop
endfacet
facet normal -0.38 0.89 -0.24
outer loop
vertex 349 -53 2138
vertex 359 -49 2137
vertex 315 -388 960
endloop
endfacet
facet normal -0.44 0.87 -0.23
outer loop
vertex 359 -49 2137
vertex 324 -384 958
vertex 315 -388 960
endloop
endfacet
facet normal 1 -0.1 -0.0012
outer loop
vertex 359 -49 2137
vertex 358 -59 2140
vertex 324 -384 958
endloop
endfacet
facet normal 1 -0.1 -0.0012
outer loop
vertex 358 -59 2140
vertex 323 -394 961
vertex 324 -384 958
endloop
endfacet
facet normal -0.57 -0.78 0.24
outer loop
vertex 358 -59 2140
vertex 349 -53 2138
vertex 323 -394 961
endloop
endfacet
facet normal -0.6 -0.76 0.23
outer loop
vertex 349 -53 2138
vertex 315 -388 960
vertex 323 -394 961
endloop
endfacet
facet normal 0.54 -0.81 -0.25
outer loop
vertex 361 -14 2138
vertex 353 -19 2137
vertex 326 322 960
endloop
endfacet
facet normal 0.62 -0.75 -0.23
outer loop
vertex 353 -19 2137
vertex 318 316 958
vertex 326 322 960
endloop
endfacet
facet normal -0.99 -0.11 -0.0017
outer loop
vertex 353 -19 2137
vertex 352 -10 2140
vertex 318 316 958
endloop
endfacet
facet normal -1 -0.1 0.0011
outer loop
vertex 352 -10 2140
vertex 317 326 961
vertex 318 316 958
endloop
endfacet
facet normal 0.44 0.87 0.23
outer loop
vertex 352 -10 2140
vertex 361 -14 2138
vertex 317 326 961
endloop
endfacet
facet normal 0.42 0.88 0.24
outer loop
vertex 361 -14 2138
vertex 326 322 960
vertex 317 326 961
endloop
endfacet
facet normal 0.56 -0.8 -0.21
outer loop
vertex 362 -25 2138
vertex 353 -31 2137
vertex 357 282 952
endloop
endfacet
facet normal 0.49 -0.84 -0.22
outer loop
vertex 353 -31 2137
vertex 348 277 951
vertex 357 282 952
endloop
endfacet
facet normal -1 -0.0012 0.0039
outer loop
vertex 353 -31 2137
vertex 353 -21 2140
vertex 348 277 951
endloop
endfacet
facet normal -1 -0.0012 0.0039
outer loop
vertex 353 -21 2140
vertex 348 287 954
vertex 348 277 951
endloop
endfacet
facet normal 0.44 0.87 0.22
outer loop
vertex 353 -21 2140
vertex 362 -25 2138
vertex 348 287 954
endloop
endfacet
facet normal 0.51 0.83 0.21
outer loop
vertex 362 -25 2138
vertex 357 282 952
vertex 348 287 954
endloop
endfacet
facet normal 0.49 -0.84 -0.22
outer loop
vertex -338 42 2138
vertex -347 37 2137
vertex -343 350 952
endloop
endfacet
facet normal 0.56 -0.8 -0.21
outer loop
vertex -347 37 2137
vertex -352 344 951
vertex -343 350 952
endloop
endfacet
facet normal -1 -0.0012 0.0039
outer loop
vertex -347 37 2137
vertex -347 47 2140
vertex -352 344 951
endloop
endfacet
facet normal -1 -0.0012 0.0039
outer loop
vertex -347 47 2140
vertex -352 354 954
vertex -352 344 951
endloop
endfacet
facet normal 0.51 0.83 0.21
outer loop
vertex -347 47 2140
vertex -338 42 2138
vertex -352 354 954
endloop
endfacet
facet normal 0.44 0.87 0.22
outer loop
vertex -338 42 2138
vertex -343 350 952
vertex -352 354 954
endloop
endfacet
facet normal 0.42 -0.88 -0.24
outer loop
vertex -338 53 2138
vertex -347 49 2137
vertex -313 388 960
endloop
endfacet
facet normal 0.44 -0.87 -0.24
outer loop
vertex -347 49 2137
vertex -322 384 958
vertex -313 388 960
endloop
endfacet
facet normal -1 0.0059 -0.02
outer loop
vertex -347 49 2137
vertex -347 59 2140
vertex -322 384 958
endloop
endfacet
facet normal -1 0.098 0.0058
outer loop
vertex -347 59 2140
vertex -321 394 961
vertex -322 384 958
endloop
endfacet
facet normal 0.57 0.78 0.24
outer loop
vertex -347 59 2140
vertex -338 53 2138
vertex -321 394 961
endloop
endfacet
facet normal 0.6 0.76 0.23
outer loop
vertex -338 53 2138
vertex -313 388 960
vertex -321 394 961
endloop
endfacet
facet normal -0.56 0.8 -0.24
outer loop
vertex -350 14 2138
vertex -341 20 2137
vertex -325 -321 960
endloop
endfacet
facet normal -0.51 0.82 -0.25
outer loop
vertex -341 20 2137
vertex -316 -316 958
vertex -325 -321 960
endloop
endfacet
facet normal 1 0.0059 0.02
outer loop
vertex -341 20 2137
vertex -341 10 2140
vertex -316 -316 958
endloop
endfacet
facet normal 1 0.098 -0.0059
outer loop
vertex -341 10 2140
vertex -315 -326 961
vertex -316 -316 958
endloop
endfacet
facet normal -0.44 -0.87 0.24
outer loop
vertex -341 10 2140
vertex -350 14 2138
vertex -315 -326 961
endloop
endfacet
facet normal -0.45 -0.86 0.23
outer loop
vertex -350 14 2138
vertex -325 -321 960
vertex -315 -326 961
endloop
endfacet
facet normal -0.42 0.88 -0.23
outer loop
vertex -350 26 2138
vertex -341 30 2137
vertex -355 -282 952
endloop
endfacet
facet normal -0.49 0.84 -0.22
outer loop
vertex -341 30 2137
vertex -346 -277 951
vertex -355 -282 952
endloop
endfacet
facet normal 1 -0.0012 -0.0039
outer loop
vertex -341 30 2137
vertex -341 20 2140
vertex -346 -277 951
endloop
endfacet
facet normal 1 -0.0012 -0.0039
outer loop
vertex -341 20 2140
vertex -346 -287 954
vertex -346 -277 951
endloop
endfacet
facet normal -0.57 -0.79 0.21
outer loop
vertex -341 20 2140
vertex -350 26 2138
vertex -346 -287 954
endloop
endfacet
facet normal -0.51 -0.83 0.22
outer loop
vertex -350 26 2138
vertex -355 -282 952
vertex -346 -287 954
endloop
endfacet
facet normal 0.51 -0.0019 -0.86
outer loop
vertex 923 -946 21
vertex 906 -946 11
vertex 930 879 21
endloop
endfacet
facet normal 0.49 -0.0016 -0.87
outer loop
vertex 906 -946 11
vertex 912 879 11
vertex 930 879 21
endloop
endfacet
facet normal -1 0.0033 0
outer loop
vertex 906 -946 11
vertex 906 -946 31
vertex 912 879 11
endloop
endfacet
facet normal -1 0.0033 0
outer loop
vertex 906 -946 31
vertex 912 879 31
vertex 912 879 11
endloop
endfacet
facet normal 0.51 -0.0017 0.86
outer loop
vertex 906 -946 31
vertex 923 -946 21
vertex 912 879 31
endloop
endfacet
facet normal 0.49 -0.0019 0.87
outer loop
vertex 923 -946 21
vertex 930 879 21
vertex 912 879 31
endloop
endfacet
facet normal 0.02 0.48 -0.87
outer loop
vertex 886 -957 21
vertex 885 -975 11
vertex -885 -885 21
endloop
endfacet
facet normal 0.02 0.48 -0.87
outer loop
vertex 885 -975 11
vertex -886 -903 11
vertex -885 -885 21
endloop
endfacet
facet normal -0.041 -1 0
outer loop
vertex 885 -975 11
vertex 885 -975 31
vertex -886 -903 11
endloop
endfacet
facet normal -0.041 -1 0
outer loop
vertex 885 -975 31
vertex -886 -903 31
vertex -886 -903 11
endloop
endfacet
facet normal 0.02 0.48 0.87
outer loop
vertex 885 -975 31
vertex 886 -957 21
vertex -886 -903 31
endloop
endfacet
facet normal 0.02 0.48 0.87
outer loop
vertex 886 -957 21
vertex -885 -885 21
vertex -886 -903 31
endloop
endfacet
facet normal -0.49 -0.0019 -0.87
outer loop
vertex -922 946 21
vertex -904 946 11
vertex -915 -879 21
endloop
endfacet
facet normal -0.51 -0.0017 -0.86
outer loop
vertex -904 946 11
vertex -898 -879 11
vertex -915 -879 21
endloop
endfacet
facet normal 1 0.0033 0
outer loop
vertex -904 946 11
vertex -904 946 31
vertex -898 -879 11
endloop
endfacet
facet normal 1 0.0033 0
outer loop
vertex -904 946 31
vertex -898 -879 31
vertex -898 -879 11
endloop
endfacet
facet normal -0.49 -0.0016 0.87
outer loop
vertex -904 946 31
vertex -922 946 21
vertex -898 -879 31
endloop
endfacet
facet normal -0.51 -0.0019 0.86
outer loop
vertex -922 946 21
vertex -915 -879 21
vertex -898 -879 31
endloop
endfacet
facet normal -0.016 -0.48 -0.87
outer loop
vertex -886 959 21
vertex -885 977 11
vertex 885 900 21
endloop
endfacet
facet normal -0.016 -0.48 -0.87
outer loop
vertex -885 977 11
vertex 886 918 11
vertex 885 900 21
endloop
endfacet
facet normal 0.033 1 0
outer loop
vertex -885 977 11
vertex -885 977 31
vertex 886 918 11
endloop
endfacet
facet normal 0.033 1 0
outer loop
vertex -885 977 31
vertex 886 918 31
vertex 886 918 11
endloop
endfacet
facet normal -0.016 -0.48 0.87
outer loop
vertex -885 977 31
vertex -886 959 21
vertex 886 918 31
endloop
endfacet
facet normal -0.016 -0.48 0.87
outer loop
vertex -886 959 21
vertex 885 900 21
vertex 886 918 31
endloop
endfacet
facet normal -0.95 0.29 -0.15
outer loop
vertex 308 -87 2067
vertex 306 -92 2070
vertex 306 -65 2122
endloop
endfacet
facet normal -0.98 -0.19 -0.079
outer loop
vertex 306 3 2122
vertex 306 25 2070
vertex 307 21 2067
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 306 -65 2122
vertex 306 -123 2146
vertex 306 -67 2186
endloop
endfacet
facet normal -0.99 0.11 0.0033
outer loop
vertex 306 -65 2122
vertex 306 -67 2186
vertex 308 -46 2119
endloop
endfacet
facet normal -1 0.05 -0.014
outer loop
vertex 308 -46 2119
vertex 306 -67 2186
vertex 308 -10 2248
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 308 -46 2119
vertex 308 -10 2248
vertex 308 -20 2198
endloop
endfacet
facet normal -1 -0.055 0.018
outer loop
vertex 308 -46 2119
vertex 308 -20 2198
vertex 306 -7 2127
endloop
endfacet
facet normal -1 -0.022 0.024
outer loop
vertex 306 -7 2127
vertex 308 -20 2198
vertex 307 8 2182
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 308 -20 2198
vertex 308 -10 2248
vertex 308 28 2224
endloop
endfacet
facet normal -1 0.008 0.016
outer loop
vertex 306 -7 2127
vertex 307 8 2182
vertex 306 3 2122
endloop
endfacet
facet normal -1 -0.011 -0.022
outer loop
vertex 306 -7 2127
vertex 306 3 2122
vertex 307 21 2067
endloop
endfacet
facet normal -1 0.018 0.015
outer loop
vertex 306 3 2122
vertex 307 8 2182
vertex 308 28 2224
endloop
endfacet
facet normal -1 -0.0091 0.022
outer loop
vertex 306 3 2122
vertex 308 28 2224
vertex 306 51 2142
endloop
endfacet
facet normal -0.99 0.15 0.065
outer loop
vertex 306 51 2142
vertex 308 28 2224
vertex 307 77 2099
endloop
endfacet
facet normal -0.99 0.13 0.054
outer loop
vertex 306 73 2090
vertex 306 51 2142
vertex 307 77 2099
endloop
endfacet
facet normal -0.75 -0.61 0.27
outer loop
vertex 310 -127 2148
vertex 306 -123 2146
vertex 306 -147 2092
endloop
endfacet
facet normal 0.46 -0.85 0.27
outer loop
vertex 310 -127 2148
vertex 306 -147 2092
vertex 313 -141 2099
endloop
endfacet
facet normal 0.79 -0.27 -0.55
outer loop
vertex 313 -141 2099
vertex 306 -147 2092
vertex 307 -140 2090
endloop
endfacet
facet normal -0.98 0.17 -0.076
outer loop
vertex 307 -119 2142
vertex 306 -147 2092
vertex 306 -123 2146
endloop
endfacet
facet normal -0.99 0.13 -0.051
outer loop
vertex 307 -119 2142
vertex 307 -140 2090
vertex 306 -147 2092
endloop
endfacet
facet normal -0.16 0.31 0.94
outer loop
vertex 306 -123 2146
vertex 310 -127 2148
vertex 310 -121 2146
endloop
endfacet
facet normal 0.45 -0.89 0
outer loop
vertex 310 -121 2150
vertex 306 -123 2146
vertex 310 -121 2146
endloop
endfacet
facet normal 0 -0.58 0.81
outer loop
vertex 306 -123 2146
vertex 310 -67 2186
vertex 306 -67 2186
endloop
endfacet
facet normal -0.49 -0.49 0.73
outer loop
vertex 306 -123 2146
vertex 310 -121 2150
vertex 310 -67 2186
endloop
endfacet
facet normal -0.92 -0.15 -0.37
outer loop
vertex 306 -123 2146
vertex 306 -65 2122
vertex 307 -71 2122
endloop
endfacet
facet normal -0.91 -0.16 -0.39
outer loop
vertex 306 -123 2146
vertex 307 -71 2122
vertex 307 -119 2142
endloop
endfacet
facet normal 0 -0.51 -0.86
outer loop
vertex 306 -92 2070
vertex 308 -87 2067
vertex 307 -92 2070
endloop
endfacet
facet normal -0.98 -0.16 0.085
outer loop
vertex 307 -71 2122
vertex 306 -65 2122
vertex 306 -92 2070
endloop
endfacet
facet normal 0 -0.93 0.37
outer loop
vertex 307 -71 2122
vertex 306 -92 2070
vertex 307 -92 2070
endloop
endfacet
facet normal -0.71 0.64 -0.28
outer loop
vertex 310 -61 2121
vertex 308 -87 2067
vertex 306 -65 2122
endloop
endfacet
facet normal -0.89 0.42 -0.17
outer loop
vertex 310 -61 2121
vertex 310 -82 2069
vertex 308 -87 2067
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 310 -67 2186
vertex 310 -67 2187
vertex 306 -67 2186
endloop
endfacet
facet normal -0.17 -0.72 0.67
outer loop
vertex 306 -67 2186
vertex 310 -67 2187
vertex 308 -10 2248
endloop
endfacet
facet normal -0.079 0.32 0.95
outer loop
vertex 306 -65 2122
vertex 310 -64 2122
vertex 310 -61 2121
endloop
endfacet
facet normal 0.04 -0.16 -0.99
outer loop
vertex 306 -65 2122
vertex 308 -46 2119
vertex 310 -64 2122
endloop
endfacet
facet normal -0.55 0 0.83
outer loop
vertex 310 -3 2184
vertex 310 1 2184
vertex 307 8 2182
endloop
endfacet
facet normal 0.24 0.24 0.94
outer loop
vertex 310 -7 2185
vertex 310 -3 2184
vertex 307 8 2182
endloop
endfacet
facet normal 0.88 0.26 0.39
outer loop
vertex 308 -20 2198
vertex 310 -7 2185
vertex 307 8 2182
endloop
endfacet
facet normal -0.5 -0.8 -0.34
outer loop
vertex 306 -7 2127
vertex 310 15 2069
vertex 310 -7 2121
endloop
endfacet
facet normal 0.81 -0.22 0.54
outer loop
vertex 306 -7 2127
vertex 310 -7 2121
vertex 310 -2 2123
endloop
endfacet
facet normal 0.44 -0.75 -0.5
outer loop
vertex 306 -7 2127
vertex 310 -2 2123
vertex 310 -4 2126
endloop
endfacet
facet normal 0 0.92 0.39
outer loop
vertex 307 3 2122
vertex 306 25 2070
vertex 306 3 2122
endloop
endfacet
facet normal 0 0.92 0.39
outer loop
vertex 307 3 2122
vertex 307 25 2070
vertex 306 25 2070
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 307 3 2122
vertex 306 3 2122
vertex 306 51 2142
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 307 3 2122
vertex 306 51 2142
vertex 307 51 2142
endloop
endfacet
facet normal -0.83 -0.5 -0.25
outer loop
vertex 306 -7 2127
vertex 307 21 2067
vertex 310 15 2069
endloop
endfacet
facet normal 0 0.6 -0.8
outer loop
vertex 307 21 2067
vertex 306 25 2070
vertex 307 25 2070
endloop
endfacet
facet normal 0.85 0.49 0.18
outer loop
vertex 308 28 2224
vertex 310 54 2146
vertex 307 77 2099
endloop
endfacet
facet normal 0 -0.92 -0.39
outer loop
vertex 307 51 2142
vertex 306 51 2142
vertex 306 73 2090
endloop
endfacet
facet normal 0 -0.92 -0.39
outer loop
vertex 307 51 2142
vertex 306 73 2090
vertex 307 73 2090
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex 306 73 2090
vertex 307 77 2099
vertex 307 73 2090
endloop
endfacet
facet normal 0.048 -0.92 0.39
outer loop
vertex 310 -121 2146
vertex 313 -141 2099
vertex 332 -134 2113
endloop
endfacet
facet normal 0.021 -0.93 0.37
outer loop
vertex 332 -134 2113
vertex 339 -155 2060
vertex 368 -120 2146
endloop
endfacet
facet normal 0.016 -0.93 0.38
outer loop
vertex 310 -121 2146
vertex 332 -134 2113
vertex 368 -120 2146
endloop
endfacet
facet normal -0.12 -0.9 0.41
outer loop
vertex 368 -120 2146
vertex 339 -155 2060
vertex 369 -140 2102
endloop
endfacet
facet normal -0.03 -0.93 0.36
outer loop
vertex 369 -140 2102
vertex 339 -155 2060
vertex 374 -155 2063
endloop
endfacet
facet normal -0.013 -0.99 0.15
outer loop
vertex 374 -155 2063
vertex 339 -155 2060
vertex 372 -157 2050
endloop
endfacet
facet normal 0.068 0.92 -0.38
outer loop
vertex 307 -119 2141
vertex 339 -155 2060
vertex 307 -141 2088
endloop
endfacet
facet normal 0.17 0.92 -0.34
outer loop
vertex 307 -119 2141
vertex 332 -134 2113
vertex 339 -155 2060
endloop
endfacet
facet normal -0.057 0.93 -0.37
outer loop
vertex 332 -134 2113
vertex 372 -157 2050
vertex 339 -155 2060
endloop
endfacet
facet normal -0.55 0.43 -0.72
outer loop
vertex 307 -119 2141
vertex 366 -107 2103
vertex 332 -134 2113
endloop
endfacet
facet normal -0.17 0.88 -0.43
outer loop
vertex 332 -134 2113
vertex 370 -152 2061
vertex 372 -157 2050
endloop
endfacet
facet normal 0 0.91 -0.41
outer loop
vertex 370 -152 2061
vertex 371 -152 2061
vertex 372 -157 2050
endloop
endfacet
facet normal -0.28 -0.95 0.15
outer loop
vertex 339 -155 2060
vertex 313 -141 2099
vertex 307 -141 2088
endloop
endfacet
facet normal -0.63 -0.69 0.35
outer loop
vertex 307 -141 2088
vertex 313 -141 2099
vertex 307 -140 2090
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 307 -141 2088
vertex 307 -140 2090
vertex 307 -119 2141
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 -119 2141
vertex 307 -140 2090
vertex 307 -119 2142
endloop
endfacet
facet normal -0.99 0.15 -0.076
outer loop
vertex 307 -93 2068
vertex 307 -92 2070
vertex 308 -87 2067
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 -92 2070
vertex 307 -93 2068
vertex 307 -71 2121
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 -119 2141
vertex 307 -119 2142
vertex 307 -71 2121
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 -71 2121
vertex 307 -119 2142
vertex 307 -71 2122
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 307 -92 2070
vertex 307 -71 2121
vertex 307 -71 2122
endloop
endfacet
facet normal -0.46 -0.34 -0.82
outer loop
vertex 307 -119 2141
vertex 307 -71 2121
vertex 366 -107 2103
endloop
endfacet
facet normal 0.066 -0.92 0.38
outer loop
vertex 307 -71 2121
vertex 307 -93 2068
vertex 335 -113 2015
endloop
endfacet
facet normal 0.57 -0.7 0.43
outer loop
vertex 307 -71 2121
vertex 335 -113 2015
vertex 320 -83 2084
endloop
endfacet
facet normal -0.0072 -0.92 0.4
outer loop
vertex 320 -83 2084
vertex 335 -113 2015
vertex 341 -81 2089
endloop
endfacet
facet normal 0.016 -0.95 0.31
outer loop
vertex 307 -71 2121
vertex 320 -83 2084
vertex 341 -81 2089
endloop
endfacet
facet normal -0.069 -0.91 0.4
outer loop
vertex 341 -81 2089
vertex 335 -113 2015
vertex 371 -110 2028
endloop
endfacet
facet normal -0.56 -0.74 -0.37
outer loop
vertex 307 -71 2121
vertex 341 -81 2089
vertex 366 -107 2103
endloop
endfacet
facet normal -0.03 -0.91 0.42
outer loop
vertex 341 -81 2089
vertex 371 -110 2028
vertex 370 -104 2041
endloop
endfacet
facet normal 0.86 -0.43 0.27
outer loop
vertex 370 -104 2041
vertex 371 -110 2028
vertex 371 -102 2041
endloop
endfacet
facet normal 0.17 0.93 -0.34
outer loop
vertex 310 -67 2123
vertex 320 -83 2084
vertex 308 -87 2067
endloop
endfacet
facet normal 0.2 0.91 -0.35
outer loop
vertex 308 -87 2067
vertex 320 -83 2084
vertex 335 -113 2015
endloop
endfacet
facet normal 0.0021 0.93 -0.38
outer loop
vertex 310 -67 2123
vertex 341 -81 2089
vertex 320 -83 2084
endloop
endfacet
facet normal 0.0072 0.92 -0.4
outer loop
vertex 320 -83 2084
vertex 341 -81 2089
vertex 335 -113 2015
endloop
endfacet
facet normal -0.019 0.92 -0.4
outer loop
vertex 341 -81 2089
vertex 368 -108 2025
vertex 335 -113 2015
endloop
endfacet
facet normal 0.0077 0.92 -0.39
outer loop
vertex 341 -81 2089
vertex 368 -67 2123
vertex 368 -108 2025
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex 310 -67 2123
vertex 368 -67 2123
vertex 341 -81 2089
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 -67 2123
vertex 368 -69 2120
vertex 368 -108 2025
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -69 2120
vertex 368 -69 2118
vertex 368 -108 2025
endloop
endfacet
facet normal 0.21 0.9 -0.38
outer loop
vertex 368 -69 2118
vertex 371 -102 2041
vertex 368 -108 2025
endloop
endfacet
facet normal -0.18 0.9 -0.39
outer loop
vertex 368 -69 2118
vertex 372 -97 2052
vertex 371 -102 2041
endloop
endfacet
facet normal 0.19 0.91 -0.37
outer loop
vertex 368 -69 2118
vertex 372 -69 2120
vertex 372 -97 2052
endloop
endfacet
facet normal 0.74 0.58 -0.35
outer loop
vertex 371 -102 2041
vertex 371 -110 2028
vertex 368 -108 2025
endloop
endfacet
facet normal -0.22 0.89 -0.39
outer loop
vertex 372 -97 2052
vertex 375 -101 2041
vertex 371 -102 2041
endloop
endfacet
facet normal -0.87 0.065 -0.49
outer loop
vertex 308 -87 2067
vertex 335 -113 2015
vertex 307 -93 2068
endloop
endfacet
facet normal 0.02 -0.94 -0.35
outer loop
vertex 310 0 2123
vertex 307 21 2067
vertex 331 14 2087
endloop
endfacet
facet normal 0.085 -0.9 -0.42
outer loop
vertex 331 14 2087
vertex 307 21 2067
vertex 324 43 2023
endloop
endfacet
facet normal 0.006 -0.91 -0.41
outer loop
vertex 331 14 2087
vertex 324 43 2023
vertex 364 36 2039
endloop
endfacet
facet normal 0.067 -0.92 -0.38
outer loop
vertex 331 14 2087
vertex 364 36 2039
vertex 371 1 2126
endloop
endfacet
facet normal 0.032 -0.94 -0.35
outer loop
vertex 310 0 2123
vertex 331 14 2087
vertex 371 1 2126
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 3 2122
vertex 307 4 2121
vertex 307 25 2070
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 25 2070
vertex 307 4 2121
vertex 307 26 2068
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 21 2067
vertex 307 25 2070
vertex 307 26 2068
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 4 2121
vertex 307 3 2122
vertex 307 51 2142
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 4 2121
vertex 307 51 2142
vertex 307 52 2141
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 307 52 2141
vertex 307 51 2142
vertex 307 73 2090
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 52 2141
vertex 307 73 2090
vertex 307 73 2088
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 307 73 2088
vertex 307 73 2090
vertex 307 77 2099
endloop
endfacet
facet normal 0.091 0.92 0.38
outer loop
vertex 307 4 2121
vertex 324 43 2023
vertex 307 26 2068
endloop
endfacet
facet normal 0.18 0.9 0.39
outer loop
vertex 307 4 2121
vertex 331 14 2087
vertex 324 43 2023
endloop
endfacet
facet normal -0.006 0.91 0.41
outer loop
vertex 331 14 2087
vertex 364 36 2039
vertex 324 43 2023
endloop
endfacet
facet normal -0.83 0.22 -0.52
outer loop
vertex 331 14 2087
vertex 307 4 2121
vertex 307 52 2141
endloop
endfacet
facet normal -0.91 0.016 -0.42
outer loop
vertex 331 14 2087
vertex 307 52 2141
vertex 333 77 2085
endloop
endfacet
facet normal 0.1 -0.93 -0.37
outer loop
vertex 307 52 2141
vertex 307 73 2088
vertex 333 77 2085
endloop
endfacet
facet normal 0.016 -0.94 -0.34
outer loop
vertex 333 77 2085
vertex 365 90 2051
vertex 372 85 2065
endloop
endfacet
facet normal 0.22 0.88 0.42
outer loop
vertex 310 54 2146
vertex 333 77 2085
vertex 307 77 2099
endloop
endfacet
facet normal -0.59 0.75 0.31
outer loop
vertex 365 90 2051
vertex 368 53 2146
vertex 368 94 2047
endloop
endfacet
facet normal 0.0068 0.93 0.36
outer loop
vertex 333 77 2085
vertex 368 53 2146
vertex 365 90 2051
endloop
endfacet
facet normal 0.016 0.93 0.36
outer loop
vertex 310 54 2146
vertex 368 53 2146
vertex 333 77 2085
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 53 2146
vertex 368 55 2140
vertex 368 94 2047
endloop
endfacet
facet normal 0.32 0.87 0.37
outer loop
vertex 368 55 2140
vertex 372 85 2065
vertex 368 94 2047
endloop
endfacet
facet normal 0.53 0.77 0.34
outer loop
vertex 368 55 2140
vertex 371 49 2149
vertex 372 85 2065
endloop
endfacet
facet normal -0.18 0.92 -0.34
outer loop
vertex 307 77 2099
vertex 333 77 2085
vertex 307 73 2088
endloop
endfacet
facet normal -0.94 0.066 -0.33
outer loop
vertex 324 43 2023
vertex 307 21 2067
vertex 307 26 2068
endloop
endfacet
facet normal 0.89 -0.43 0.18
outer loop
vertex 310 -82 2069
vertex 310 -67 2105
vertex 308 -87 2067
endloop
endfacet
facet normal 0.85 0.49 0.2
outer loop
vertex 310 0 2105
vertex 310 15 2069
vertex 307 21 2067
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -7 2121
vertex 310 15 2069
vertex 310 0 2105
endloop
endfacet
facet normal 1 0.019 0.056
outer loop
vertex 310 -121 2146
vertex 310 -127 2148
vertex 313 -141 2099
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -121 2146
vertex 310 -118 2144
vertex 310 -121 2150
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -118 2144
vertex 310 -70 2124
vertex 310 -121 2150
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -118 2143
vertex 310 -70 2124
vertex 310 -118 2144
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -70 2124
vertex 310 -70 2125
vertex 310 -121 2150
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -70 2125
vertex 310 -70 2140
vertex 310 -121 2150
endloop
endfacet
facet normal 0.27 -0.19 -0.95
outer loop
vertex 310 -70 2140
vertex 347 -68 2150
vertex 310 -121 2150
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -70 2125
vertex 310 -69 2138
vertex 310 -70 2139
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -70 2125
vertex 310 -67 2137
vertex 310 -69 2138
endloop
endfacet
facet normal 0.27 -0.19 0.94
outer loop
vertex 347 -68 2150
vertex 310 -67 2161
vertex 310 -121 2150
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -67 2161
vertex 310 -67 2186
vertex 310 -121 2150
endloop
endfacet
facet normal 1 -0.1 0
outer loop
vertex 310 -67 2105
vertex 310 -67 2123
vertex 308 -87 2067
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -70 2125
vertex 310 -67 2123
vertex 310 -67 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -67 2105
vertex 310 -65 2137
vertex 310 -67 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -67 2161
vertex 310 -65 2161
vertex 310 -67 2187
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -67 2105
vertex 310 -64 2138
vertex 310 -65 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -65 2161
vertex 310 -64 2159
vertex 310 -67 2187
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 310 -67 2105
vertex 310 -64 2140
vertex 310 -64 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 310 -64 2159
vertex 310 -64 2158
vertex 310 -67 2187
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -67 2105
vertex 310 -64 2122
vertex 310 -64 2140
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -67 2105
vertex 310 -61 2121
vertex 310 -64 2122
endloop
endfacet
facet normal 0.99 0.11 0
outer loop
vertex 310 -64 2122
vertex 308 -46 2119
vertex 310 -64 2158
endloop
endfacet
facet normal 0.99 0.14 0.015
outer loop
vertex 310 -64 2158
vertex 308 -46 2119
vertex 310 -67 2187
endloop
endfacet
facet normal 1 0.05 -0.014
outer loop
vertex 308 -46 2119
vertex 308 -10 2248
vertex 310 -67 2187
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 310 -82 2069
vertex 310 -61 2121
vertex 310 -67 2105
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 308 -46 2119
vertex 308 -20 2198
vertex 308 -10 2248
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 308 -20 2198
vertex 308 28 2224
vertex 308 -10 2248
endloop
endfacet
facet normal 1 0.055 -0.018
outer loop
vertex 308 -46 2119
vertex 306 -7 2127
vertex 308 -20 2198
endloop
endfacet
facet normal 0.97 -0.22 -0.067
outer loop
vertex 306 -7 2127
vertex 310 -7 2185
vertex 308 -20 2198
endloop
endfacet
facet normal 0.59 -0.8 -0.041
outer loop
vertex 306 -7 2127
vertex 310 -4 2126
vertex 310 -7 2185
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2126
vertex 310 -4 2140
vertex 310 -7 2185
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2140
vertex 310 -4 2158
vertex 310 -7 2185
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2158
vertex 310 -4 2159
vertex 310 -7 2185
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2159
vertex 310 -3 2184
vertex 310 -7 2185
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2126
vertex 310 -3 2138
vertex 310 -4 2139
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2159
vertex 310 -3 2160
vertex 310 -3 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -4 2126
vertex 310 -2 2123
vertex 310 -3 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -2 2123
vertex 310 -1 2137
vertex 310 -3 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -3 2160
vertex 310 -1 2161
vertex 310 -3 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -2 2123
vertex 310 0 2123
vertex 310 -1 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -2 2123
vertex 310 0 2105
vertex 310 0 2123
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -7 2121
vertex 310 0 2105
vertex 310 -2 2123
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 0 2123
vertex 310 1 2137
vertex 310 -1 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 -1 2161
vertex 310 1 2161
vertex 310 -3 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 1 2161
vertex 310 1 2184
vertex 310 -3 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 0 2123
vertex 310 2 2138
vertex 310 1 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 1 2161
vertex 310 2 2159
vertex 310 1 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 310 0 2123
vertex 310 2 2140
vertex 310 2 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 310 2 2159
vertex 310 2 2158
vertex 310 1 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 0 2123
vertex 310 2 2125
vertex 310 2 2140
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 2 2125
vertex 310 3 2124
vertex 310 2 2158
endloop
endfacet
facet normal 0.91 0.41 0.012
outer loop
vertex 310 3 2124
vertex 307 8 2182
vertex 310 2 2158
endloop
endfacet
facet normal 0.92 0.4 0.015
outer loop
vertex 310 2 2158
vertex 307 8 2182
vertex 310 1 2184
endloop
endfacet
facet normal 0.99 0.14 0
outer loop
vertex 310 0 2105
vertex 307 21 2067
vertex 310 0 2123
endloop
endfacet
facet normal 0.98 -0.19 0.067
outer loop
vertex 310 3 2124
vertex 308 28 2224
vertex 307 8 2182
endloop
endfacet
facet normal 1 -0.0095 0.022
outer loop
vertex 310 3 2124
vertex 310 50 2144
vertex 308 28 2224
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 310 3 2124
vertex 310 50 2143
vertex 310 50 2144
endloop
endfacet
facet normal 1 -0.011 0.022
outer loop
vertex 310 50 2144
vertex 310 54 2146
vertex 308 28 2224
endloop
endfacet
facet normal 0.0094 0.55 0.83
outer loop
vertex 310 -121 2146
vertex 369 -119 2144
vertex 310 -118 2144
endloop
endfacet
facet normal -0.015 0.9 0.44
outer loop
vertex 310 -121 2146
vertex 368 -120 2146
vertex 369 -119 2144
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex 310 -118 2143
vertex 368 -70 2124
vertex 310 -70 2124
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex 310 -118 2143
vertex 368 -118 2143
vertex 368 -70 2124
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 310 -118 2144
vertex 368 -118 2144
vertex 310 -118 2143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 -118 2144
vertex 368 -118 2143
vertex 310 -118 2143
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 310 -118 2144
vertex 369 -119 2144
vertex 368 -118 2144
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 368 -70 2125
vertex 310 -70 2125
vertex 310 -70 2124
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 368 -70 2125
vertex 310 -70 2124
vertex 368 -70 2124
endloop
endfacet
facet normal 0 0.55 0.83
outer loop
vertex 310 -70 2125
vertex 368 -67 2123
vertex 310 -67 2123
endloop
endfacet
facet normal 0 0.55 0.83
outer loop
vertex 310 -70 2125
vertex 368 -70 2125
vertex 368 -67 2123
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 310 -70 2140
vertex 310 -70 2139
vertex 368 -70 2140
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 368 -70 2139
vertex 368 -70 2140
vertex 310 -70 2139
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex 310 -70 2139
vertex 310 -69 2138
vertex 368 -70 2139
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex 368 -69 2138
vertex 368 -70 2139
vertex 310 -69 2138
endloop
endfacet
facet normal 0 -0.45 -0.89
outer loop
vertex 310 -69 2138
vertex 310 -67 2137
vertex 368 -69 2138
endloop
endfacet
facet normal 0 -0.45 -0.89
outer loop
vertex 368 -67 2137
vertex 368 -69 2138
vertex 310 -67 2137
endloop
endfacet
facet normal 0 -0.98 0.2
outer loop
vertex 347 -68 2150
vertex 310 -70 2140
vertex 368 -70 2140
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex 368 -68 2160
vertex 368 -67 2161
vertex 310 -67 2161
endloop
endfacet
facet normal -0.017 -1 0.035
outer loop
vertex 310 -67 2161
vertex 347 -68 2150
vertex 368 -68 2160
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 310 -67 2137
vertex 310 -65 2137
vertex 368 -67 2137
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 368 -65 2137
vertex 368 -67 2137
vertex 310 -65 2137
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex 310 -65 2137
vertex 310 -64 2138
vertex 368 -65 2137
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex 368 -64 2138
vertex 368 -65 2137
vertex 310 -64 2138
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 310 -64 2138
vertex 310 -64 2140
vertex 368 -64 2138
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 -64 2140
vertex 368 -64 2138
vertex 310 -64 2140
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 310 -64 2158
vertex 310 -64 2159
vertex 368 -64 2158
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 -64 2159
vertex 368 -64 2158
vertex 310 -64 2159
endloop
endfacet
facet normal 0 0.89 0.45
outer loop
vertex 310 -64 2159
vertex 310 -65 2161
vertex 368 -64 2159
endloop
endfacet
facet normal 0 0.89 0.45
outer loop
vertex 368 -65 2161
vertex 368 -64 2159
vertex 310 -65 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 310 -65 2161
vertex 310 -67 2161
vertex 368 -65 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 368 -67 2161
vertex 368 -65 2161
vertex 310 -67 2161
endloop
endfacet
facet normal 0.11 0.99 0
outer loop
vertex 310 -64 2158
vertex 347 -68 2150
vertex 310 -64 2140
endloop
endfacet
facet normal 0 0.89 -0.45
outer loop
vertex 310 -64 2158
vertex 368 -64 2158
vertex 347 -68 2150
endloop
endfacet
facet normal -0.19 0.98 0
outer loop
vertex 368 -64 2158
vertex 368 -64 2140
vertex 347 -68 2150
endloop
endfacet
facet normal 0 0.93 0.37
outer loop
vertex 347 -68 2150
vertex 368 -64 2140
vertex 310 -64 2140
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 310 -4 2140
vertex 310 -4 2139
vertex 368 -4 2140
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 368 -4 2139
vertex 368 -4 2140
vertex 310 -4 2139
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex 310 -4 2139
vertex 310 -3 2138
vertex 368 -4 2139
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex 368 -3 2138
vertex 368 -4 2139
vertex 310 -3 2138
endloop
endfacet
facet normal 0 -0.45 -0.89
outer loop
vertex 310 -3 2138
vertex 310 -1 2137
vertex 368 -3 2138
endloop
endfacet
facet normal 0 -0.45 -0.89
outer loop
vertex 368 -1 2137
vertex 368 -3 2138
vertex 310 -1 2137
endloop
endfacet
facet normal 0.075 -1 0
outer loop
vertex 310 -4 2158
vertex 310 -4 2140
vertex 350 -1 2149
endloop
endfacet
facet normal 0 -0.95 -0.32
outer loop
vertex 310 -4 2158
vertex 350 -1 2149
vertex 368 -4 2158
endloop
endfacet
facet normal -0.16 -0.99 0
outer loop
vertex 368 -4 2158
vertex 350 -1 2149
vertex 368 -4 2140
endloop
endfacet
facet normal 0 -0.95 0.32
outer loop
vertex 350 -1 2149
vertex 310 -4 2140
vertex 368 -4 2140
endloop
endfacet
facet normal 0 -0.45 0.89
outer loop
vertex 310 -1 2161
vertex 310 -3 2160
vertex 368 -1 2161
endloop
endfacet
facet normal 0 -0.45 0.89
outer loop
vertex 368 -3 2160
vertex 368 -1 2161
vertex 310 -3 2160
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex 310 -3 2160
vertex 310 -4 2159
vertex 368 -3 2160
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex 368 -4 2159
vertex 368 -3 2160
vertex 310 -4 2159
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 310 -4 2159
vertex 310 -4 2158
vertex 368 -4 2159
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 368 -4 2158
vertex 368 -4 2159
vertex 310 -4 2158
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 310 -1 2137
vertex 310 1 2137
vertex 368 -1 2137
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 368 1 2137
vertex 368 -1 2137
vertex 310 1 2137
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex 310 1 2137
vertex 310 2 2138
vertex 368 1 2137
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex 368 2 2138
vertex 368 1 2137
vertex 310 2 2138
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 310 2 2138
vertex 310 2 2140
vertex 368 2 2138
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 2 2140
vertex 368 2 2138
vertex 310 2 2140
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 310 2 2158
vertex 310 2 2159
vertex 368 2 2158
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 2 2159
vertex 368 2 2158
vertex 310 2 2159
endloop
endfacet
facet normal 0 0.89 0.45
outer loop
vertex 310 2 2159
vertex 310 1 2161
vertex 368 2 2159
endloop
endfacet
facet normal 0 0.89 0.45
outer loop
vertex 368 1 2161
vertex 368 2 2159
vertex 310 1 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 310 1 2161
vertex 310 -1 2161
vertex 368 1 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 368 -1 2161
vertex 368 1 2161
vertex 310 -1 2161
endloop
endfacet
facet normal -0.023 -0.71 0.71
outer loop
vertex 310 0 2123
vertex 371 1 2126
vertex 310 2 2125
endloop
endfacet
facet normal 0.075 1 0
outer loop
vertex 310 2 2158
vertex 350 -1 2149
vertex 310 2 2140
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex 310 2 2158
vertex 368 2 2158
vertex 350 -1 2149
endloop
endfacet
facet normal -0.16 0.99 0
outer loop
vertex 368 2 2158
vertex 368 2 2140
vertex 350 -1 2149
endloop
endfacet
facet normal 0 0.95 0.32
outer loop
vertex 350 -1 2149
vertex 368 2 2140
vertex 310 2 2140
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex 310 2 2125
vertex 368 3 2124
vertex 310 3 2124
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex 310 2 2125
vertex 371 1 2126
vertex 368 3 2124
endloop
endfacet
facet normal 0 -0.37 0.93
outer loop
vertex 368 3 2124
vertex 310 50 2143
vertex 310 3 2124
endloop
endfacet
facet normal 0 -0.37 0.93
outer loop
vertex 368 3 2124
vertex 368 50 2143
vertex 310 50 2143
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 310 50 2144
vertex 310 50 2143
vertex 368 50 2144
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 368 50 2144
vertex 310 50 2143
vertex 368 50 2143
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 310 50 2144
vertex 368 50 2144
vertex 368 51 2144
endloop
endfacet
facet normal 0.0077 -0.45 0.89
outer loop
vertex 368 51 2144
vertex 310 54 2146
vertex 310 50 2144
endloop
endfacet
facet normal -0.012 -0.71 0.71
outer loop
vertex 368 51 2144
vertex 368 53 2146
vertex 310 54 2146
endloop
endfacet
facet normal 0.064 -0.92 0.37
outer loop
vertex 332 -134 2113
vertex 313 -141 2099
vertex 339 -155 2060
endloop
endfacet
facet normal 0.31 -0.62 -0.72
outer loop
vertex 335 -113 2015
vertex 368 -108 2025
vertex 371 -110 2028
endloop
endfacet
facet normal -0.97 -0.1 -0.2
outer loop
vertex 370 -152 2061
vertex 368 -149 2069
vertex 368 -147 2068
endloop
endfacet
facet normal -0.056 0.93 -0.36
outer loop
vertex 368 -149 2069
vertex 370 -152 2061
vertex 332 -134 2113
endloop
endfacet
facet normal -0.97 -0.089 -0.21
outer loop
vertex 370 -152 2061
vertex 368 -147 2068
vertex 370 -104 2041
endloop
endfacet
facet normal -0.97 -0.09 -0.22
outer loop
vertex 370 -104 2041
vertex 368 -147 2068
vertex 368 -104 2050
endloop
endfacet
facet normal -0.98 0 -0.22
outer loop
vertex 370 -104 2041
vertex 368 -104 2050
vertex 368 -102 2050
endloop
endfacet
facet normal -0.98 0 -0.22
outer loop
vertex 370 -104 2041
vertex 368 -102 2050
vertex 368 -101 2050
endloop
endfacet
facet normal -0.79 -0.23 -0.57
outer loop
vertex 368 -149 2069
vertex 332 -134 2113
vertex 368 -101 2050
endloop
endfacet
facet normal -0.84 -0.098 -0.53
outer loop
vertex 368 -101 2050
vertex 332 -134 2113
vertex 341 -81 2089
endloop
endfacet
facet normal -0.35 -0.91 0.23
outer loop
vertex 370 -104 2041
vertex 368 -101 2050
vertex 341 -81 2089
endloop
endfacet
facet normal -0.068 0.42 0.9
outer loop
vertex 332 -134 2113
vertex 366 -107 2103
vertex 341 -81 2089
endloop
endfacet
facet normal -0.94 0 0.34
outer loop
vertex 368 34 2050
vertex 368 36 2050
vertex 364 36 2039
endloop
endfacet
facet normal -0.25 0.93 0.26
outer loop
vertex 331 14 2087
vertex 368 34 2050
vertex 364 36 2039
endloop
endfacet
facet normal -0.71 0 -0.71
outer loop
vertex 368 34 2050
vertex 331 14 2087
vertex 333 77 2085
endloop
endfacet
facet normal -0.94 -0.028 0.34
outer loop
vertex 364 36 2039
vertex 368 36 2050
vertex 372 85 2065
endloop
endfacet
facet normal -0.42 0.34 -0.84
outer loop
vertex 368 34 2050
vertex 333 77 2085
vertex 368 81 2069
endloop
endfacet
facet normal -0.31 -0.5 -0.81
outer loop
vertex 368 81 2069
vertex 333 77 2085
vertex 372 85 2065
endloop
endfacet
facet normal 0.4 -0.78 -0.48
outer loop
vertex 368 94 2047
vertex 372 85 2065
vertex 365 90 2051
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -149 2069
vertex 368 -101 2050
vertex 368 -102 2050
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 -149 2069
vertex 368 -102 2050
vertex 368 -148 2069
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -148 2069
vertex 368 -102 2050
vertex 368 -104 2050
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -148 2069
vertex 368 -104 2050
vertex 368 -146 2068
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -148 2069
vertex 368 -147 2068
vertex 368 -149 2069
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -148 2069
vertex 368 -146 2068
vertex 368 -147 2068
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -146 2068
vertex 368 -104 2050
vertex 368 -147 2068
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 368 -118 2144
vertex 369 -119 2144
vertex 370 -117 2144
endloop
endfacet
facet normal -0.45 0.89 0
outer loop
vertex 368 -118 2143
vertex 368 -118 2144
vertex 370 -117 2144
endloop
endfacet
facet normal -0.53 0.25 0.81
outer loop
vertex 368 -118 2143
vertex 370 -117 2144
vertex 368 -102 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -118 2143
vertex 368 -102 2138
vertex 368 -70 2124
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -70 2124
vertex 368 -102 2138
vertex 368 -70 2125
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -70 2125
vertex 368 -102 2138
vertex 368 -70 2140
endloop
endfacet
facet normal -0.42 0.056 -0.9
outer loop
vertex 368 -70 2140
vertex 368 -102 2138
vertex 347 -68 2150
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -70 2125
vertex 368 -70 2139
vertex 368 -69 2138
endloop
endfacet
facet normal -0.37 -0.5 0.78
outer loop
vertex 347 -68 2150
vertex 368 -102 2138
vertex 368 -68 2160
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -70 2125
vertex 368 -69 2138
vertex 368 -67 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -70 2125
vertex 368 -67 2137
vertex 368 -67 2123
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -67 2123
vertex 368 -67 2137
vertex 368 -65 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -67 2123
vertex 368 -65 2137
vertex 368 -64 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 -67 2123
vertex 368 -64 2138
vertex 368 -64 2140
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -64 2158
vertex 368 -64 2159
vertex 368 -55 2131
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -64 2140
vertex 368 -64 2158
vertex 368 -55 2131
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -67 2123
vertex 368 -64 2140
vertex 368 -55 2131
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -69 2120
vertex 368 -67 2123
vertex 368 -55 2131
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -55 2131
vertex 368 -64 2159
vertex 368 -55 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -64 2159
vertex 368 -65 2161
vertex 368 -55 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -65 2161
vertex 368 -67 2161
vertex 368 -55 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -67 2161
vertex 368 -68 2160
vertex 368 -55 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -68 2160
vertex 368 -102 2138
vertex 368 -55 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -49 2135
vertex 368 -69 2120
vertex 368 -55 2131
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -55 2131
vertex 368 -55 2184
vertex 368 -49 2135
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -49 2135
vertex 368 -55 2184
vertex 368 -45 2193
endloop
endfacet
facet normal -1 0.071 -0.0049
outer loop
vertex 368 -49 2135
vertex 368 -45 2193
vertex 370 -17 2190
endloop
endfacet
facet normal -1 0.071 0
outer loop
vertex 370 -17 2190
vertex 368 -45 2193
vertex 370 -17 2219
endloop
endfacet
facet normal -0.98 -0.14 0.12
outer loop
vertex 368 -49 2135
vertex 370 -17 2190
vertex 368 -7 2185
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -49 2135
vertex 368 -7 2185
vertex 368 -4 2140
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -4 2140
vertex 368 -7 2185
vertex 368 -4 2158
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -49 2135
vertex 368 -4 2140
vertex 368 -4 2139
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -4 2158
vertex 368 -7 2185
vertex 368 -4 2159
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -4 2159
vertex 368 -7 2185
vertex 368 -3 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -49 2135
vertex 368 -4 2139
vertex 368 -3 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -4 2159
vertex 368 -3 2184
vertex 368 -3 2160
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -49 2135
vertex 368 -3 2138
vertex 368 -1 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -3 2160
vertex 368 -3 2184
vertex 368 -1 2161
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 -1 2161
vertex 368 -3 2184
vertex 368 1 2161
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 1 2161
vertex 368 -3 2184
vertex 368 1 2184
endloop
endfacet
facet normal -0.96 0 -0.26
outer loop
vertex 368 -1 2137
vertex 368 1 2137
vertex 371 1 2126
endloop
endfacet
facet normal -0.97 0.011 -0.26
outer loop
vertex 368 -49 2135
vertex 368 -1 2137
vertex 371 1 2126
endloop
endfacet
facet normal -0.93 0.25 -0.25
outer loop
vertex 371 1 2126
vertex 368 1 2137
vertex 368 2 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 1 2161
vertex 368 1 2184
vertex 368 2 2159
endloop
endfacet
facet normal -0.32 -0.95 0
outer loop
vertex 371 1 2126
vertex 368 2 2138
vertex 368 2 2136
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 2 2159
vertex 368 1 2184
vertex 368 2 2158
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 2 2158
vertex 368 1 2184
vertex 368 5 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 2 2140
vertex 368 2 2158
vertex 368 5 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 2 2136
vertex 368 2 2140
vertex 368 5 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 2 2136
vertex 368 5 2184
vertex 368 6 2126
endloop
endfacet
facet normal -0.98 0.22 0.0037
outer loop
vertex 368 6 2126
vertex 368 5 2184
vertex 370 14 2188
endloop
endfacet
facet normal -1 0.028 -0.00086
outer loop
vertex 370 14 2188
vertex 370 15 2220
vertex 371 49 2149
endloop
endfacet
facet normal -1 0.056 0.025
outer loop
vertex 368 6 2126
vertex 370 14 2188
vertex 371 49 2149
endloop
endfacet
facet normal -0.85 -0.2 0.49
outer loop
vertex 368 6 2126
vertex 371 49 2149
vertex 368 47 2143
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 3 2124
vertex 368 6 2126
vertex 368 47 2143
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 3 2124
vertex 368 47 2143
vertex 368 51 2144
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 3 2124
vertex 368 51 2144
vertex 368 50 2144
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 3 2124
vertex 368 50 2144
vertex 368 50 2143
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 -102 2138
vertex 368 -45 2193
vertex 368 -55 2184
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex 370 -117 2144
vertex 372 -102 2138
vertex 368 -102 2138
endloop
endfacet
facet normal 0 -0.69 0.72
outer loop
vertex 368 -102 2138
vertex 372 -102 2138
vertex 368 -45 2193
endloop
endfacet
facet normal 0 0.6 -0.8
outer loop
vertex 368 -69 2120
vertex 368 -49 2135
vertex 372 -69 2120
endloop
endfacet
facet normal 0 0.6 -0.8
outer loop
vertex 372 -69 2120
vertex 368 -49 2135
vertex 372 -49 2135
endloop
endfacet
facet normal 0 -0.18 -0.98
outer loop
vertex 368 -49 2135
vertex 371 1 2126
vertex 372 -49 2135
endloop
endfacet
facet normal 0.18 -0.68 0.71
outer loop
vertex 368 -45 2193
vertex 372 -102 2138
vertex 370 -17 2219
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex 368 5 2184
vertex 368 1 2184
vertex 370 14 2188
endloop
endfacet
facet normal -0.89 0 0.45
outer loop
vertex 368 1 2184
vertex 368 -3 2184
vertex 370 14 2188
endloop
endfacet
facet normal -0.93 0.024 0.37
outer loop
vertex 370 -17 2190
vertex 370 14 2188
vertex 368 -3 2184
endloop
endfacet
facet normal -0.77 0.15 0.62
outer loop
vertex 368 -3 2184
vertex 368 -7 2185
vertex 370 -17 2190
endloop
endfacet
facet normal -0.68 -0.41 0.61
outer loop
vertex 368 6 2126
vertex 368 3 2124
vertex 371 1 2126
endloop
endfacet
facet normal -0.84 -0.5 -0.2
outer loop
vertex 371 1 2126
vertex 368 2 2136
vertex 368 6 2126
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 34 2050
vertex 368 81 2069
vertex 368 36 2050
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 368 36 2050
vertex 368 81 2069
vertex 368 79 2068
endloop
endfacet
facet normal -0.79 0.24 -0.57
outer loop
vertex 368 36 2050
vertex 368 79 2068
vertex 372 85 2065
endloop
endfacet
facet normal -0.87 -0.12 0.48
outer loop
vertex 371 49 2149
vertex 368 51 2144
vertex 368 47 2143
endloop
endfacet
facet normal -0.58 0.58 0.58
outer loop
vertex 368 55 2140
vertex 368 51 2144
vertex 371 49 2149
endloop
endfacet
facet normal -0.8 0.27 -0.53
outer loop
vertex 368 79 2068
vertex 368 81 2069
vertex 372 85 2065
endloop
endfacet
facet normal 0.87 -0.44 0.22
outer loop
vertex 369 -119 2144
vertex 368 -120 2146
vertex 369 -140 2102
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 -69 2118
vertex 368 -69 2120
vertex 369 -69 2120
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 368 -69 2118
vertex 369 -69 2120
vertex 372 -69 2120
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 368 51 2144
vertex 368 55 2140
vertex 368 53 2146
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex 370 -152 2061
vertex 370 -104 2041
vertex 371 -152 2061
endloop
endfacet
facet normal 0.6 -0.3 -0.75
outer loop
vertex 371 -152 2061
vertex 370 -104 2041
vertex 371 -102 2041
endloop
endfacet
facet normal 0.24 -0.36 -0.9
outer loop
vertex 371 -102 2041
vertex 374 -155 2063
vertex 371 -152 2061
endloop
endfacet
facet normal 0.094 -0.38 -0.92
outer loop
vertex 374 -155 2063
vertex 371 -102 2041
vertex 375 -101 2041
endloop
endfacet
facet normal 0.76 0.62 -0.21
outer loop
vertex 374 -155 2063
vertex 372 -157 2050
vertex 371 -152 2061
endloop
endfacet
facet normal 0.79 0.6 -0.13
outer loop
vertex 372 -150 2074
vertex 369 -140 2102
vertex 374 -155 2063
endloop
endfacet
facet normal 0.99 0.046 0.16
outer loop
vertex 374 -155 2063
vertex 375 -101 2041
vertex 372 -150 2074
endloop
endfacet
facet normal 0.97 0.095 0.23
outer loop
vertex 375 -101 2041
vertex 372 -97 2052
vertex 372 -150 2074
endloop
endfacet
facet normal 0.77 -0.57 0.29
outer loop
vertex 372 -150 2074
vertex 369 -119 2144
vertex 369 -140 2102
endloop
endfacet
facet normal 0.87 -0.44 0.23
outer loop
vertex 372 -150 2074
vertex 370 -117 2144
vertex 369 -119 2144
endloop
endfacet
facet normal 0.99 -0.1 0.076
outer loop
vertex 372 -150 2074
vertex 372 -102 2138
vertex 370 -117 2144
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -150 2074
vertex 372 -97 2052
vertex 372 -102 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -97 2052
vertex 372 -69 2120
vertex 372 -102 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 372 -69 2120
vertex 372 -49 2135
vertex 372 -102 2138
endloop
endfacet
facet normal 1 0.0013 0.023
outer loop
vertex 372 -49 2135
vertex 370 -17 2219
vertex 372 -102 2138
endloop
endfacet
facet normal 1 0.062 0
outer loop
vertex 372 -49 2135
vertex 370 -17 2190
vertex 370 -17 2219
endloop
endfacet
facet normal 1 0.0023 0.035
outer loop
vertex 372 -49 2135
vertex 370 14 2188
vertex 370 -17 2190
endloop
endfacet
facet normal 1 0.022 0.011
outer loop
vertex 372 -49 2135
vertex 371 1 2126
vertex 370 14 2188
endloop
endfacet
facet normal 1 -0.028 0.00086
outer loop
vertex 370 14 2188
vertex 371 49 2149
vertex 370 15 2220
endloop
endfacet
facet normal 1 -0.0086 0.018
outer loop
vertex 371 1 2126
vertex 371 49 2149
vertex 370 14 2188
endloop
endfacet
facet normal 1 0.032 -0.067
outer loop
vertex 371 1 2126
vertex 364 36 2039
vertex 371 49 2149
endloop
endfacet
facet normal 0.99 -0.14 -0.047
outer loop
vertex 364 36 2039
vertex 372 85 2065
vertex 371 49 2149
endloop
endfacet
facet normal 0.95 -0.29 -0.15
outer loop
vertex -308 87 2067
vertex -306 92 2070
vertex -306 65 2122
endloop
endfacet
facet normal 0.98 0.19 -0.079
outer loop
vertex -306 -3 2122
vertex -306 -25 2070
vertex -307 -21 2067
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -306 65 2122
vertex -306 123 2146
vertex -306 67 2186
endloop
endfacet
facet normal 0.99 -0.11 0.0033
outer loop
vertex -306 65 2122
vertex -306 67 2186
vertex -308 46 2119
endloop
endfacet
facet normal 1 -0.05 -0.014
outer loop
vertex -308 46 2119
vertex -306 67 2186
vertex -308 10 2248
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -308 46 2119
vertex -308 10 2248
vertex -308 20 2198
endloop
endfacet
facet normal 1 0.055 0.018
outer loop
vertex -308 46 2119
vertex -308 20 2198
vertex -306 7 2127
endloop
endfacet
facet normal 1 0.022 0.024
outer loop
vertex -306 7 2127
vertex -308 20 2198
vertex -307 -8 2182
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -308 20 2198
vertex -308 10 2248
vertex -308 -28 2224
endloop
endfacet
facet normal 1 -0.008 0.016
outer loop
vertex -306 7 2127
vertex -307 -8 2182
vertex -306 -3 2122
endloop
endfacet
facet normal 1 0.011 -0.022
outer loop
vertex -306 7 2127
vertex -306 -3 2122
vertex -307 -21 2067
endloop
endfacet
facet normal 1 -0.018 0.015
outer loop
vertex -306 -3 2122
vertex -307 -8 2182
vertex -308 -28 2224
endloop
endfacet
facet normal 1 0.0091 0.022
outer loop
vertex -306 -3 2122
vertex -308 -28 2224
vertex -306 -51 2142
endloop
endfacet
facet normal 0.99 -0.15 0.065
outer loop
vertex -306 -51 2142
vertex -308 -28 2224
vertex -307 -77 2099
endloop
endfacet
facet normal 0.99 -0.13 0.054
outer loop
vertex -306 -73 2090
vertex -306 -51 2142
vertex -307 -77 2099
endloop
endfacet
facet normal 0.75 0.61 0.27
outer loop
vertex -310 127 2148
vertex -306 123 2146
vertex -306 147 2092
endloop
endfacet
facet normal -0.46 0.85 0.27
outer loop
vertex -310 127 2148
vertex -306 147 2092
vertex -313 141 2099
endloop
endfacet
facet normal -0.79 0.27 -0.55
outer loop
vertex -313 141 2099
vertex -306 147 2092
vertex -307 140 2090
endloop
endfacet
facet normal 0.98 -0.17 -0.076
outer loop
vertex -307 119 2142
vertex -306 147 2092
vertex -306 123 2146
endloop
endfacet
facet normal 0.99 -0.13 -0.051
outer loop
vertex -307 119 2142
vertex -307 140 2090
vertex -306 147 2092
endloop
endfacet
facet normal 0.16 -0.31 0.94
outer loop
vertex -306 123 2146
vertex -310 127 2148
vertex -310 121 2146
endloop
endfacet
facet normal -0.45 0.89 0
outer loop
vertex -310 121 2150
vertex -306 123 2146
vertex -310 121 2146
endloop
endfacet
facet normal 0 0.58 0.81
outer loop
vertex -306 123 2146
vertex -310 67 2186
vertex -306 67 2186
endloop
endfacet
facet normal 0.49 0.49 0.73
outer loop
vertex -306 123 2146
vertex -310 121 2150
vertex -310 67 2186
endloop
endfacet
facet normal 0.92 0.15 -0.37
outer loop
vertex -306 123 2146
vertex -306 65 2122
vertex -307 71 2122
endloop
endfacet
facet normal 0.91 0.16 -0.39
outer loop
vertex -306 123 2146
vertex -307 71 2122
vertex -307 119 2142
endloop
endfacet
facet normal 0 0.51 -0.86
outer loop
vertex -306 92 2070
vertex -308 87 2067
vertex -307 92 2070
endloop
endfacet
facet normal 0.98 0.16 0.085
outer loop
vertex -307 71 2122
vertex -306 65 2122
vertex -306 92 2070
endloop
endfacet
facet normal 0 0.93 0.37
outer loop
vertex -307 71 2122
vertex -306 92 2070
vertex -307 92 2070
endloop
endfacet
facet normal 0.71 -0.64 -0.28
outer loop
vertex -310 61 2121
vertex -308 87 2067
vertex -306 65 2122
endloop
endfacet
facet normal 0.89 -0.42 -0.17
outer loop
vertex -310 61 2121
vertex -310 82 2069
vertex -308 87 2067
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -310 67 2186
vertex -310 67 2187
vertex -306 67 2186
endloop
endfacet
facet normal 0.17 0.72 0.67
outer loop
vertex -306 67 2186
vertex -310 67 2187
vertex -308 10 2248
endloop
endfacet
facet normal 0.079 -0.32 0.95
outer loop
vertex -306 65 2122
vertex -310 64 2122
vertex -310 61 2121
endloop
endfacet
facet normal -0.04 0.16 -0.99
outer loop
vertex -306 65 2122
vertex -308 46 2119
vertex -310 64 2122
endloop
endfacet
facet normal 0.55 0 0.83
outer loop
vertex -310 3 2184
vertex -310 -1 2184
vertex -307 -8 2182
endloop
endfacet
facet normal -0.24 -0.24 0.94
outer loop
vertex -310 7 2185
vertex -310 3 2184
vertex -307 -8 2182
endloop
endfacet
facet normal -0.88 -0.26 0.39
outer loop
vertex -308 20 2198
vertex -310 7 2185
vertex -307 -8 2182
endloop
endfacet
facet normal 0.5 0.8 -0.34
outer loop
vertex -306 7 2127
vertex -310 -15 2069
vertex -310 7 2121
endloop
endfacet
facet normal -0.81 0.22 0.54
outer loop
vertex -306 7 2127
vertex -310 7 2121
vertex -310 2 2123
endloop
endfacet
facet normal -0.44 0.75 -0.5
outer loop
vertex -306 7 2127
vertex -310 2 2123
vertex -310 4 2126
endloop
endfacet
facet normal 0 -0.92 0.39
outer loop
vertex -307 -3 2122
vertex -306 -25 2070
vertex -306 -3 2122
endloop
endfacet
facet normal 0 -0.92 0.39
outer loop
vertex -307 -3 2122
vertex -307 -25 2070
vertex -306 -25 2070
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -307 -3 2122
vertex -306 -3 2122
vertex -306 -51 2142
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -307 -3 2122
vertex -306 -51 2142
vertex -307 -51 2142
endloop
endfacet
facet normal 0.83 0.5 -0.25
outer loop
vertex -306 7 2127
vertex -307 -21 2067
vertex -310 -15 2069
endloop
endfacet
facet normal 0 -0.6 -0.8
outer loop
vertex -307 -21 2067
vertex -306 -25 2070
vertex -307 -25 2070
endloop
endfacet
facet normal -0.85 -0.49 0.18
outer loop
vertex -308 -28 2224
vertex -310 -54 2146
vertex -307 -77 2099
endloop
endfacet
facet normal 0 0.92 -0.39
outer loop
vertex -307 -51 2142
vertex -306 -51 2142
vertex -306 -73 2090
endloop
endfacet
facet normal 0 0.92 -0.39
outer loop
vertex -307 -51 2142
vertex -306 -73 2090
vertex -307 -73 2090
endloop
endfacet
facet normal 0 -0.91 -0.41
outer loop
vertex -306 -73 2090
vertex -307 -77 2099
vertex -307 -73 2090
endloop
endfacet
facet normal -0.048 0.92 0.39
outer loop
vertex -310 121 2146
vertex -313 141 2099
vertex -332 134 2113
endloop
endfacet
facet normal -0.021 0.93 0.37
outer loop
vertex -332 134 2113
vertex -339 155 2060
vertex -368 120 2146
endloop
endfacet
facet normal -0.016 0.93 0.38
outer loop
vertex -310 121 2146
vertex -332 134 2113
vertex -368 120 2146
endloop
endfacet
facet normal 0.12 0.9 0.41
outer loop
vertex -368 120 2146
vertex -339 155 2060
vertex -369 140 2102
endloop
endfacet
facet normal 0.03 0.93 0.36
outer loop
vertex -369 140 2102
vertex -339 155 2060
vertex -374 155 2063
endloop
endfacet
facet normal 0.013 0.99 0.15
outer loop
vertex -374 155 2063
vertex -339 155 2060
vertex -372 157 2050
endloop
endfacet
facet normal -0.068 -0.92 -0.38
outer loop
vertex -307 119 2141
vertex -339 155 2060
vertex -307 141 2088
endloop
endfacet
facet normal -0.17 -0.92 -0.34
outer loop
vertex -307 119 2141
vertex -332 134 2113
vertex -339 155 2060
endloop
endfacet
facet normal 0.057 -0.93 -0.37
outer loop
vertex -332 134 2113
vertex -372 157 2050
vertex -339 155 2060
endloop
endfacet
facet normal 0.55 -0.43 -0.72
outer loop
vertex -307 119 2141
vertex -366 107 2103
vertex -332 134 2113
endloop
endfacet
facet normal 0.17 -0.88 -0.43
outer loop
vertex -332 134 2113
vertex -370 152 2061
vertex -372 157 2050
endloop
endfacet
facet normal 0 -0.91 -0.41
outer loop
vertex -370 152 2061
vertex -371 152 2061
vertex -372 157 2050
endloop
endfacet
facet normal 0.28 0.95 0.15
outer loop
vertex -339 155 2060
vertex -313 141 2099
vertex -307 141 2088
endloop
endfacet
facet normal 0.63 0.69 0.35
outer loop
vertex -307 141 2088
vertex -313 141 2099
vertex -307 140 2090
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -307 141 2088
vertex -307 140 2090
vertex -307 119 2141
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 119 2141
vertex -307 140 2090
vertex -307 119 2142
endloop
endfacet
facet normal 0.99 -0.15 -0.076
outer loop
vertex -307 93 2068
vertex -307 92 2070
vertex -308 87 2067
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 92 2070
vertex -307 93 2068
vertex -307 71 2121
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 119 2141
vertex -307 119 2142
vertex -307 71 2121
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 71 2121
vertex -307 119 2142
vertex -307 71 2122
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -307 92 2070
vertex -307 71 2121
vertex -307 71 2122
endloop
endfacet
facet normal 0.46 0.34 -0.82
outer loop
vertex -307 119 2141
vertex -307 71 2121
vertex -366 107 2103
endloop
endfacet
facet normal -0.066 0.92 0.38
outer loop
vertex -307 71 2121
vertex -307 93 2068
vertex -335 113 2015
endloop
endfacet
facet normal -0.57 0.7 0.43
outer loop
vertex -307 71 2121
vertex -335 113 2015
vertex -320 83 2084
endloop
endfacet
facet normal 0.0072 0.92 0.4
outer loop
vertex -320 83 2084
vertex -335 113 2015
vertex -341 81 2089
endloop
endfacet
facet normal -0.016 0.95 0.31
outer loop
vertex -307 71 2121
vertex -320 83 2084
vertex -341 81 2089
endloop
endfacet
facet normal 0.069 0.91 0.4
outer loop
vertex -341 81 2089
vertex -335 113 2015
vertex -371 110 2028
endloop
endfacet
facet normal 0.56 0.74 -0.37
outer loop
vertex -307 71 2121
vertex -341 81 2089
vertex -366 107 2103
endloop
endfacet
facet normal 0.03 0.91 0.42
outer loop
vertex -341 81 2089
vertex -371 110 2028
vertex -370 104 2041
endloop
endfacet
facet normal -0.86 0.43 0.27
outer loop
vertex -370 104 2041
vertex -371 110 2028
vertex -371 102 2041
endloop
endfacet
facet normal -0.17 -0.93 -0.34
outer loop
vertex -310 67 2123
vertex -320 83 2084
vertex -308 87 2067
endloop
endfacet
facet normal -0.2 -0.91 -0.35
outer loop
vertex -308 87 2067
vertex -320 83 2084
vertex -335 113 2015
endloop
endfacet
facet normal -0.0021 -0.93 -0.38
outer loop
vertex -310 67 2123
vertex -341 81 2089
vertex -320 83 2084
endloop
endfacet
facet normal -0.0072 -0.92 -0.4
outer loop
vertex -320 83 2084
vertex -341 81 2089
vertex -335 113 2015
endloop
endfacet
facet normal 0.019 -0.92 -0.4
outer loop
vertex -341 81 2089
vertex -368 108 2025
vertex -335 113 2015
endloop
endfacet
facet normal -0.0077 -0.92 -0.39
outer loop
vertex -341 81 2089
vertex -368 67 2123
vertex -368 108 2025
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -310 67 2123
vertex -368 67 2123
vertex -341 81 2089
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 67 2123
vertex -368 69 2120
vertex -368 108 2025
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 69 2120
vertex -368 69 2118
vertex -368 108 2025
endloop
endfacet
facet normal -0.21 -0.9 -0.38
outer loop
vertex -368 69 2118
vertex -371 102 2041
vertex -368 108 2025
endloop
endfacet
facet normal 0.18 -0.9 -0.39
outer loop
vertex -368 69 2118
vertex -372 97 2052
vertex -371 102 2041
endloop
endfacet
facet normal -0.19 -0.91 -0.37
outer loop
vertex -368 69 2118
vertex -372 69 2120
vertex -372 97 2052
endloop
endfacet
facet normal -0.74 -0.58 -0.35
outer loop
vertex -371 102 2041
vertex -371 110 2028
vertex -368 108 2025
endloop
endfacet
facet normal 0.22 -0.89 -0.39
outer loop
vertex -372 97 2052
vertex -375 101 2041
vertex -371 102 2041
endloop
endfacet
facet normal 0.87 -0.065 -0.49
outer loop
vertex -308 87 2067
vertex -335 113 2015
vertex -307 93 2068
endloop
endfacet
facet normal -0.02 0.94 -0.35
outer loop
vertex -310 0 2123
vertex -307 -21 2067
vertex -331 -14 2087
endloop
endfacet
facet normal -0.085 0.9 -0.42
outer loop
vertex -331 -14 2087
vertex -307 -21 2067
vertex -324 -43 2023
endloop
endfacet
facet normal -0.006 0.91 -0.41
outer loop
vertex -331 -14 2087
vertex -324 -43 2023
vertex -364 -36 2039
endloop
endfacet
facet normal -0.067 0.92 -0.38
outer loop
vertex -331 -14 2087
vertex -364 -36 2039
vertex -371 -1 2126
endloop
endfacet
facet normal -0.032 0.94 -0.35
outer loop
vertex -310 0 2123
vertex -331 -14 2087
vertex -371 -1 2126
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -3 2122
vertex -307 -4 2121
vertex -307 -25 2070
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -25 2070
vertex -307 -4 2121
vertex -307 -26 2068
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -21 2067
vertex -307 -25 2070
vertex -307 -26 2068
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -4 2121
vertex -307 -3 2122
vertex -307 -51 2142
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -4 2121
vertex -307 -51 2142
vertex -307 -52 2141
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -307 -52 2141
vertex -307 -51 2142
vertex -307 -73 2090
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -52 2141
vertex -307 -73 2090
vertex -307 -73 2088
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -307 -73 2088
vertex -307 -73 2090
vertex -307 -77 2099
endloop
endfacet
facet normal -0.091 -0.92 0.38
outer loop
vertex -307 -4 2121
vertex -324 -43 2023
vertex -307 -26 2068
endloop
endfacet
facet normal -0.18 -0.9 0.39
outer loop
vertex -307 -4 2121
vertex -331 -14 2087
vertex -324 -43 2023
endloop
endfacet
facet normal 0.006 -0.91 0.41
outer loop
vertex -331 -14 2087
vertex -364 -36 2039
vertex -324 -43 2023
endloop
endfacet
facet normal 0.83 -0.22 -0.52
outer loop
vertex -331 -14 2087
vertex -307 -4 2121
vertex -307 -52 2141
endloop
endfacet
facet normal 0.91 -0.016 -0.42
outer loop
vertex -331 -14 2087
vertex -307 -52 2141
vertex -333 -77 2085
endloop
endfacet
facet normal -0.1 0.93 -0.37
outer loop
vertex -307 -52 2141
vertex -307 -73 2088
vertex -333 -77 2085
endloop
endfacet
facet normal -0.016 0.94 -0.34
outer loop
vertex -333 -77 2085
vertex -365 -90 2051
vertex -372 -85 2065
endloop
endfacet
facet normal -0.22 -0.88 0.42
outer loop
vertex -310 -54 2146
vertex -333 -77 2085
vertex -307 -77 2099
endloop
endfacet
facet normal 0.59 -0.75 0.31
outer loop
vertex -365 -90 2051
vertex -368 -53 2146
vertex -368 -94 2047
endloop
endfacet
facet normal -0.0068 -0.93 0.36
outer loop
vertex -333 -77 2085
vertex -368 -53 2146
vertex -365 -90 2051
endloop
endfacet
facet normal -0.016 -0.93 0.36
outer loop
vertex -310 -54 2146
vertex -368 -53 2146
vertex -333 -77 2085
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 -53 2146
vertex -368 -55 2140
vertex -368 -94 2047
endloop
endfacet
facet normal -0.32 -0.87 0.37
outer loop
vertex -368 -55 2140
vertex -372 -85 2065
vertex -368 -94 2047
endloop
endfacet
facet normal -0.53 -0.77 0.34
outer loop
vertex -368 -55 2140
vertex -371 -49 2149
vertex -372 -85 2065
endloop
endfacet
facet normal 0.18 -0.92 -0.34
outer loop
vertex -307 -77 2099
vertex -333 -77 2085
vertex -307 -73 2088
endloop
endfacet
facet normal 0.94 -0.066 -0.33
outer loop
vertex -324 -43 2023
vertex -307 -21 2067
vertex -307 -26 2068
endloop
endfacet
facet normal -0.89 0.43 0.18
outer loop
vertex -310 82 2069
vertex -310 67 2105
vertex -308 87 2067
endloop
endfacet
facet normal -0.85 -0.49 0.2
outer loop
vertex -310 0 2105
vertex -310 -15 2069
vertex -307 -21 2067
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 7 2121
vertex -310 -15 2069
vertex -310 0 2105
endloop
endfacet
facet normal -1 -0.019 0.056
outer loop
vertex -310 121 2146
vertex -310 127 2148
vertex -313 141 2099
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 121 2146
vertex -310 118 2144
vertex -310 121 2150
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 118 2144
vertex -310 70 2124
vertex -310 121 2150
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 118 2143
vertex -310 70 2124
vertex -310 118 2144
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 70 2124
vertex -310 70 2125
vertex -310 121 2150
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 70 2125
vertex -310 70 2140
vertex -310 121 2150
endloop
endfacet
facet normal -0.27 0.19 -0.95
outer loop
vertex -310 70 2140
vertex -347 68 2150
vertex -310 121 2150
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 70 2125
vertex -310 69 2138
vertex -310 70 2139
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 70 2125
vertex -310 67 2137
vertex -310 69 2138
endloop
endfacet
facet normal -0.27 0.19 0.94
outer loop
vertex -347 68 2150
vertex -310 67 2161
vertex -310 121 2150
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 67 2161
vertex -310 67 2186
vertex -310 121 2150
endloop
endfacet
facet normal -1 0.1 0
outer loop
vertex -310 67 2105
vertex -310 67 2123
vertex -308 87 2067
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 70 2125
vertex -310 67 2123
vertex -310 67 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 67 2105
vertex -310 65 2137
vertex -310 67 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 67 2161
vertex -310 65 2161
vertex -310 67 2187
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 67 2105
vertex -310 64 2138
vertex -310 65 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 65 2161
vertex -310 64 2159
vertex -310 67 2187
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -310 67 2105
vertex -310 64 2140
vertex -310 64 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -310 64 2159
vertex -310 64 2158
vertex -310 67 2187
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 67 2105
vertex -310 64 2122
vertex -310 64 2140
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 67 2105
vertex -310 61 2121
vertex -310 64 2122
endloop
endfacet
facet normal -0.99 -0.11 0
outer loop
vertex -310 64 2122
vertex -308 46 2119
vertex -310 64 2158
endloop
endfacet
facet normal -0.99 -0.14 0.015
outer loop
vertex -310 64 2158
vertex -308 46 2119
vertex -310 67 2187
endloop
endfacet
facet normal -1 -0.05 -0.014
outer loop
vertex -308 46 2119
vertex -308 10 2248
vertex -310 67 2187
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -310 82 2069
vertex -310 61 2121
vertex -310 67 2105
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -308 46 2119
vertex -308 20 2198
vertex -308 10 2248
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -308 20 2198
vertex -308 -28 2224
vertex -308 10 2248
endloop
endfacet
facet normal -1 -0.055 -0.018
outer loop
vertex -308 46 2119
vertex -306 7 2127
vertex -308 20 2198
endloop
endfacet
facet normal -0.97 0.22 -0.067
outer loop
vertex -306 7 2127
vertex -310 7 2185
vertex -308 20 2198
endloop
endfacet
facet normal -0.59 0.8 -0.041
outer loop
vertex -306 7 2127
vertex -310 4 2126
vertex -310 7 2185
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2126
vertex -310 4 2140
vertex -310 7 2185
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2140
vertex -310 4 2158
vertex -310 7 2185
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2158
vertex -310 4 2159
vertex -310 7 2185
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2159
vertex -310 3 2184
vertex -310 7 2185
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2126
vertex -310 3 2138
vertex -310 4 2139
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2159
vertex -310 3 2160
vertex -310 3 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 4 2126
vertex -310 2 2123
vertex -310 3 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 2 2123
vertex -310 1 2137
vertex -310 3 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 3 2160
vertex -310 1 2161
vertex -310 3 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 2 2123
vertex -310 0 2123
vertex -310 1 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 2 2123
vertex -310 0 2105
vertex -310 0 2123
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 7 2121
vertex -310 0 2105
vertex -310 2 2123
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 0 2123
vertex -310 -1 2137
vertex -310 1 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 1 2161
vertex -310 -1 2161
vertex -310 3 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 -1 2161
vertex -310 -1 2184
vertex -310 3 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 0 2123
vertex -310 -2 2138
vertex -310 -1 2137
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 -1 2161
vertex -310 -2 2159
vertex -310 -1 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -310 0 2123
vertex -310 -2 2140
vertex -310 -2 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -310 -2 2159
vertex -310 -2 2158
vertex -310 -1 2184
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 0 2123
vertex -310 -2 2125
vertex -310 -2 2140
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 -2 2125
vertex -310 -3 2124
vertex -310 -2 2158
endloop
endfacet
facet normal -0.91 -0.41 0.012
outer loop
vertex -310 -3 2124
vertex -307 -8 2182
vertex -310 -2 2158
endloop
endfacet
facet normal -0.92 -0.4 0.015
outer loop
vertex -310 -2 2158
vertex -307 -8 2182
vertex -310 -1 2184
endloop
endfacet
facet normal -0.99 -0.14 0
outer loop
vertex -310 0 2105
vertex -307 -21 2067
vertex -310 0 2123
endloop
endfacet
facet normal -0.98 0.19 0.067
outer loop
vertex -310 -3 2124
vertex -308 -28 2224
vertex -307 -8 2182
endloop
endfacet
facet normal -1 0.0095 0.022
outer loop
vertex -310 -3 2124
vertex -310 -50 2144
vertex -308 -28 2224
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -310 -3 2124
vertex -310 -50 2143
vertex -310 -50 2144
endloop
endfacet
facet normal -1 0.011 0.022
outer loop
vertex -310 -50 2144
vertex -310 -54 2146
vertex -308 -28 2224
endloop
endfacet
facet normal -0.0094 -0.55 0.83
outer loop
vertex -310 121 2146
vertex -369 119 2144
vertex -310 118 2144
endloop
endfacet
facet normal 0.015 -0.9 0.44
outer loop
vertex -310 121 2146
vertex -368 120 2146
vertex -369 119 2144
endloop
endfacet
facet normal 0 -0.37 0.93
outer loop
vertex -310 118 2143
vertex -368 70 2124
vertex -310 70 2124
endloop
endfacet
facet normal 0 -0.37 0.93
outer loop
vertex -310 118 2143
vertex -368 118 2143
vertex -368 70 2124
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -310 118 2144
vertex -368 118 2144
vertex -310 118 2143
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 118 2144
vertex -368 118 2143
vertex -310 118 2143
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -310 118 2144
vertex -369 119 2144
vertex -368 118 2144
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -368 70 2125
vertex -310 70 2125
vertex -310 70 2124
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -368 70 2125
vertex -310 70 2124
vertex -368 70 2124
endloop
endfacet
facet normal 0 -0.55 0.83
outer loop
vertex -310 70 2125
vertex -368 67 2123
vertex -310 67 2123
endloop
endfacet
facet normal 0 -0.55 0.83
outer loop
vertex -310 70 2125
vertex -368 70 2125
vertex -368 67 2123
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -310 70 2140
vertex -310 70 2139
vertex -368 70 2140
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -368 70 2139
vertex -368 70 2140
vertex -310 70 2139
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex -310 70 2139
vertex -310 69 2138
vertex -368 70 2139
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex -368 69 2138
vertex -368 70 2139
vertex -310 69 2138
endloop
endfacet
facet normal 0 0.45 -0.89
outer loop
vertex -310 69 2138
vertex -310 67 2137
vertex -368 69 2138
endloop
endfacet
facet normal 0 0.45 -0.89
outer loop
vertex -368 67 2137
vertex -368 69 2138
vertex -310 67 2137
endloop
endfacet
facet normal 0 0.98 0.2
outer loop
vertex -347 68 2150
vertex -310 70 2140
vertex -368 70 2140
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex -368 68 2160
vertex -368 67 2161
vertex -310 67 2161
endloop
endfacet
facet normal 0.017 1 0.035
outer loop
vertex -310 67 2161
vertex -347 68 2150
vertex -368 68 2160
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -310 67 2137
vertex -310 65 2137
vertex -368 67 2137
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -368 65 2137
vertex -368 67 2137
vertex -310 65 2137
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex -310 65 2137
vertex -310 64 2138
vertex -368 65 2137
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex -368 64 2138
vertex -368 65 2137
vertex -310 64 2138
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -310 64 2138
vertex -310 64 2140
vertex -368 64 2138
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 64 2140
vertex -368 64 2138
vertex -310 64 2140
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -310 64 2158
vertex -310 64 2159
vertex -368 64 2158
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 64 2159
vertex -368 64 2158
vertex -310 64 2159
endloop
endfacet
facet normal 0 -0.89 0.45
outer loop
vertex -310 64 2159
vertex -310 65 2161
vertex -368 64 2159
endloop
endfacet
facet normal 0 -0.89 0.45
outer loop
vertex -368 65 2161
vertex -368 64 2159
vertex -310 65 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -310 65 2161
vertex -310 67 2161
vertex -368 65 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -368 67 2161
vertex -368 65 2161
vertex -310 67 2161
endloop
endfacet
facet normal -0.11 -0.99 0
outer loop
vertex -310 64 2158
vertex -347 68 2150
vertex -310 64 2140
endloop
endfacet
facet normal 0 -0.89 -0.45
outer loop
vertex -310 64 2158
vertex -368 64 2158
vertex -347 68 2150
endloop
endfacet
facet normal 0.19 -0.98 0
outer loop
vertex -368 64 2158
vertex -368 64 2140
vertex -347 68 2150
endloop
endfacet
facet normal 0 -0.93 0.37
outer loop
vertex -347 68 2150
vertex -368 64 2140
vertex -310 64 2140
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -310 4 2140
vertex -310 4 2139
vertex -368 4 2140
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -368 4 2139
vertex -368 4 2140
vertex -310 4 2139
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex -310 4 2139
vertex -310 3 2138
vertex -368 4 2139
endloop
endfacet
facet normal 0 0.71 -0.71
outer loop
vertex -368 3 2138
vertex -368 4 2139
vertex -310 3 2138
endloop
endfacet
facet normal 0 0.45 -0.89
outer loop
vertex -310 3 2138
vertex -310 1 2137
vertex -368 3 2138
endloop
endfacet
facet normal 0 0.45 -0.89
outer loop
vertex -368 1 2137
vertex -368 3 2138
vertex -310 1 2137
endloop
endfacet
facet normal -0.075 1 0
outer loop
vertex -310 4 2158
vertex -310 4 2140
vertex -350 1 2149
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex -310 4 2158
vertex -350 1 2149
vertex -368 4 2158
endloop
endfacet
facet normal 0.16 0.99 0
outer loop
vertex -368 4 2158
vertex -350 1 2149
vertex -368 4 2140
endloop
endfacet
facet normal 0 0.95 0.32
outer loop
vertex -350 1 2149
vertex -310 4 2140
vertex -368 4 2140
endloop
endfacet
facet normal 0 0.45 0.89
outer loop
vertex -310 1 2161
vertex -310 3 2160
vertex -368 1 2161
endloop
endfacet
facet normal 0 0.45 0.89
outer loop
vertex -368 3 2160
vertex -368 1 2161
vertex -310 3 2160
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex -310 3 2160
vertex -310 4 2159
vertex -368 3 2160
endloop
endfacet
facet normal 0 0.71 0.71
outer loop
vertex -368 4 2159
vertex -368 3 2160
vertex -310 4 2159
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -310 4 2159
vertex -310 4 2158
vertex -368 4 2159
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -368 4 2158
vertex -368 4 2159
vertex -310 4 2158
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -310 1 2137
vertex -310 -1 2137
vertex -368 1 2137
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -368 -1 2137
vertex -368 1 2137
vertex -310 -1 2137
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex -310 -1 2137
vertex -310 -2 2138
vertex -368 -1 2137
endloop
endfacet
facet normal 0 -0.71 -0.71
outer loop
vertex -368 -2 2138
vertex -368 -1 2137
vertex -310 -2 2138
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -310 -2 2138
vertex -310 -2 2140
vertex -368 -2 2138
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 -2 2140
vertex -368 -2 2138
vertex -310 -2 2140
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -310 -2 2158
vertex -310 -2 2159
vertex -368 -2 2158
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 -2 2159
vertex -368 -2 2158
vertex -310 -2 2159
endloop
endfacet
facet normal 0 -0.89 0.45
outer loop
vertex -310 -2 2159
vertex -310 -1 2161
vertex -368 -2 2159
endloop
endfacet
facet normal 0 -0.89 0.45
outer loop
vertex -368 -1 2161
vertex -368 -2 2159
vertex -310 -1 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -310 -1 2161
vertex -310 1 2161
vertex -368 -1 2161
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -368 1 2161
vertex -368 -1 2161
vertex -310 1 2161
endloop
endfacet
facet normal 0.023 0.71 0.71
outer loop
vertex -310 0 2123
vertex -371 -1 2126
vertex -310 -2 2125
endloop
endfacet
facet normal -0.075 -1 0
outer loop
vertex -310 -2 2158
vertex -350 1 2149
vertex -310 -2 2140
endloop
endfacet
facet normal 0 -0.95 -0.32
outer loop
vertex -310 -2 2158
vertex -368 -2 2158
vertex -350 1 2149
endloop
endfacet
facet normal 0.16 -0.99 0
outer loop
vertex -368 -2 2158
vertex -368 -2 2140
vertex -350 1 2149
endloop
endfacet
facet normal 0 -0.95 0.32
outer loop
vertex -350 1 2149
vertex -368 -2 2140
vertex -310 -2 2140
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex -310 -2 2125
vertex -368 -3 2124
vertex -310 -3 2124
endloop
endfacet
facet normal 0 -0.71 0.71
outer loop
vertex -310 -2 2125
vertex -371 -1 2126
vertex -368 -3 2124
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex -368 -3 2124
vertex -310 -50 2143
vertex -310 -3 2124
endloop
endfacet
facet normal 0 0.37 0.93
outer loop
vertex -368 -3 2124
vertex -368 -50 2143
vertex -310 -50 2143
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -310 -50 2144
vertex -310 -50 2143
vertex -368 -50 2144
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -368 -50 2144
vertex -310 -50 2143
vertex -368 -50 2143
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -310 -50 2144
vertex -368 -50 2144
vertex -368 -51 2144
endloop
endfacet
facet normal -0.0077 0.45 0.89
outer loop
vertex -368 -51 2144
vertex -310 -54 2146
vertex -310 -50 2144
endloop
endfacet
facet normal 0.012 0.71 0.71
outer loop
vertex -368 -51 2144
vertex -368 -53 2146
vertex -310 -54 2146
endloop
endfacet
facet normal -0.064 0.92 0.37
outer loop
vertex -332 134 2113
vertex -313 141 2099
vertex -339 155 2060
endloop
endfacet
facet normal -0.31 0.62 -0.72
outer loop
vertex -335 113 2015
vertex -368 108 2025
vertex -371 110 2028
endloop
endfacet
facet normal 0.97 0.1 -0.2
outer loop
vertex -370 152 2061
vertex -368 149 2069
vertex -368 147 2068
endloop
endfacet
facet normal 0.056 -0.93 -0.36
outer loop
vertex -368 149 2069
vertex -370 152 2061
vertex -332 134 2113
endloop
endfacet
facet normal 0.97 0.089 -0.21
outer loop
vertex -370 152 2061
vertex -368 147 2068
vertex -370 104 2041
endloop
endfacet
facet normal 0.97 0.09 -0.22
outer loop
vertex -370 104 2041
vertex -368 147 2068
vertex -368 104 2050
endloop
endfacet
facet normal 0.98 0 -0.22
outer loop
vertex -370 104 2041
vertex -368 104 2050
vertex -368 102 2050
endloop
endfacet
facet normal 0.98 0 -0.22
outer loop
vertex -370 104 2041
vertex -368 102 2050
vertex -368 101 2050
endloop
endfacet
facet normal 0.79 0.23 -0.57
outer loop
vertex -368 149 2069
vertex -332 134 2113
vertex -368 101 2050
endloop
endfacet
facet normal 0.84 0.098 -0.53
outer loop
vertex -368 101 2050
vertex -332 134 2113
vertex -341 81 2089
endloop
endfacet
facet normal 0.35 0.91 0.23
outer loop
vertex -370 104 2041
vertex -368 101 2050
vertex -341 81 2089
endloop
endfacet
facet normal 0.068 -0.42 0.9
outer loop
vertex -332 134 2113
vertex -366 107 2103
vertex -341 81 2089
endloop
endfacet
facet normal 0.94 0 0.34
outer loop
vertex -368 -34 2050
vertex -368 -36 2050
vertex -364 -36 2039
endloop
endfacet
facet normal 0.25 -0.93 0.26
outer loop
vertex -331 -14 2087
vertex -368 -34 2050
vertex -364 -36 2039
endloop
endfacet
facet normal 0.71 0 -0.71
outer loop
vertex -368 -34 2050
vertex -331 -14 2087
vertex -333 -77 2085
endloop
endfacet
facet normal 0.94 0.028 0.34
outer loop
vertex -364 -36 2039
vertex -368 -36 2050
vertex -372 -85 2065
endloop
endfacet
facet normal 0.42 -0.34 -0.84
outer loop
vertex -368 -34 2050
vertex -333 -77 2085
vertex -368 -81 2069
endloop
endfacet
facet normal 0.31 0.5 -0.81
outer loop
vertex -368 -81 2069
vertex -333 -77 2085
vertex -372 -85 2065
endloop
endfacet
facet normal -0.4 0.78 -0.48
outer loop
vertex -368 -94 2047
vertex -372 -85 2065
vertex -365 -90 2051
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 149 2069
vertex -368 101 2050
vertex -368 102 2050
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 149 2069
vertex -368 102 2050
vertex -368 148 2069
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 148 2069
vertex -368 102 2050
vertex -368 104 2050
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 148 2069
vertex -368 104 2050
vertex -368 146 2068
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 148 2069
vertex -368 147 2068
vertex -368 149 2069
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 148 2069
vertex -368 146 2068
vertex -368 147 2068
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 146 2068
vertex -368 104 2050
vertex -368 147 2068
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -368 118 2144
vertex -369 119 2144
vertex -370 117 2144
endloop
endfacet
facet normal 0.45 -0.89 0
outer loop
vertex -368 118 2143
vertex -368 118 2144
vertex -370 117 2144
endloop
endfacet
facet normal 0.53 -0.25 0.81
outer loop
vertex -368 118 2143
vertex -370 117 2144
vertex -368 102 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 118 2143
vertex -368 102 2138
vertex -368 70 2124
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 70 2124
vertex -368 102 2138
vertex -368 70 2125
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 70 2125
vertex -368 102 2138
vertex -368 70 2140
endloop
endfacet
facet normal 0.42 -0.056 -0.9
outer loop
vertex -368 70 2140
vertex -368 102 2138
vertex -347 68 2150
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 70 2125
vertex -368 70 2139
vertex -368 69 2138
endloop
endfacet
facet normal 0.37 0.5 0.78
outer loop
vertex -347 68 2150
vertex -368 102 2138
vertex -368 68 2160
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 70 2125
vertex -368 69 2138
vertex -368 67 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 70 2125
vertex -368 67 2137
vertex -368 67 2123
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 67 2123
vertex -368 67 2137
vertex -368 65 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 67 2123
vertex -368 65 2137
vertex -368 64 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 67 2123
vertex -368 64 2138
vertex -368 64 2140
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 64 2158
vertex -368 64 2159
vertex -368 55 2131
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 64 2140
vertex -368 64 2158
vertex -368 55 2131
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 67 2123
vertex -368 64 2140
vertex -368 55 2131
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 69 2120
vertex -368 67 2123
vertex -368 55 2131
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 55 2131
vertex -368 64 2159
vertex -368 55 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 64 2159
vertex -368 65 2161
vertex -368 55 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 65 2161
vertex -368 67 2161
vertex -368 55 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 67 2161
vertex -368 68 2160
vertex -368 55 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 68 2160
vertex -368 102 2138
vertex -368 55 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 49 2135
vertex -368 69 2120
vertex -368 55 2131
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 55 2131
vertex -368 55 2184
vertex -368 49 2135
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 49 2135
vertex -368 55 2184
vertex -368 45 2193
endloop
endfacet
facet normal 1 -0.071 -0.0049
outer loop
vertex -368 49 2135
vertex -368 45 2193
vertex -370 17 2190
endloop
endfacet
facet normal 1 -0.071 0
outer loop
vertex -370 17 2190
vertex -368 45 2193
vertex -370 17 2219
endloop
endfacet
facet normal 0.98 0.14 0.12
outer loop
vertex -368 49 2135
vertex -370 17 2190
vertex -368 7 2185
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 49 2135
vertex -368 7 2185
vertex -368 4 2140
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 4 2140
vertex -368 7 2185
vertex -368 4 2158
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 49 2135
vertex -368 4 2140
vertex -368 4 2139
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 4 2158
vertex -368 7 2185
vertex -368 4 2159
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 4 2159
vertex -368 7 2185
vertex -368 3 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 49 2135
vertex -368 4 2139
vertex -368 3 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 4 2159
vertex -368 3 2184
vertex -368 3 2160
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 49 2135
vertex -368 3 2138
vertex -368 1 2137
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 3 2160
vertex -368 3 2184
vertex -368 1 2161
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 1 2161
vertex -368 3 2184
vertex -368 -1 2161
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -1 2161
vertex -368 3 2184
vertex -368 -1 2184
endloop
endfacet
facet normal 0.96 0 -0.26
outer loop
vertex -368 1 2137
vertex -368 -1 2137
vertex -371 -1 2126
endloop
endfacet
facet normal 0.97 -0.011 -0.26
outer loop
vertex -368 49 2135
vertex -368 1 2137
vertex -371 -1 2126
endloop
endfacet
facet normal 0.93 -0.25 -0.25
outer loop
vertex -371 -1 2126
vertex -368 -1 2137
vertex -368 -2 2138
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -1 2161
vertex -368 -1 2184
vertex -368 -2 2159
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex -371 -1 2126
vertex -368 -2 2138
vertex -368 -2 2136
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 -2 2159
vertex -368 -1 2184
vertex -368 -2 2158
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -2 2158
vertex -368 -1 2184
vertex -368 -5 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -2 2140
vertex -368 -2 2158
vertex -368 -5 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -2 2136
vertex -368 -2 2140
vertex -368 -5 2184
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -2 2136
vertex -368 -5 2184
vertex -368 -6 2126
endloop
endfacet
facet normal 0.98 -0.22 0.0037
outer loop
vertex -368 -6 2126
vertex -368 -5 2184
vertex -370 -14 2188
endloop
endfacet
facet normal 1 -0.028 -0.00086
outer loop
vertex -370 -14 2188
vertex -370 -15 2220
vertex -371 -49 2149
endloop
endfacet
facet normal 1 -0.056 0.025
outer loop
vertex -368 -6 2126
vertex -370 -14 2188
vertex -371 -49 2149
endloop
endfacet
facet normal 0.85 0.2 0.49
outer loop
vertex -368 -6 2126
vertex -371 -49 2149
vertex -368 -47 2143
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -3 2124
vertex -368 -6 2126
vertex -368 -47 2143
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -3 2124
vertex -368 -47 2143
vertex -368 -51 2144
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 -3 2124
vertex -368 -51 2144
vertex -368 -50 2144
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -3 2124
vertex -368 -50 2144
vertex -368 -50 2143
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 102 2138
vertex -368 45 2193
vertex -368 55 2184
endloop
endfacet
facet normal 0 -0.37 0.93
outer loop
vertex -370 117 2144
vertex -372 102 2138
vertex -368 102 2138
endloop
endfacet
facet normal 0 0.69 0.72
outer loop
vertex -368 102 2138
vertex -372 102 2138
vertex -368 45 2193
endloop
endfacet
facet normal 0 -0.6 -0.8
outer loop
vertex -368 69 2120
vertex -368 49 2135
vertex -372 69 2120
endloop
endfacet
facet normal 0 -0.6 -0.8
outer loop
vertex -372 69 2120
vertex -368 49 2135
vertex -372 49 2135
endloop
endfacet
facet normal 0 0.18 -0.98
outer loop
vertex -368 49 2135
vertex -371 -1 2126
vertex -372 49 2135
endloop
endfacet
facet normal -0.18 0.68 0.71
outer loop
vertex -368 45 2193
vertex -372 102 2138
vertex -370 17 2219
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex -368 -5 2184
vertex -368 -1 2184
vertex -370 -14 2188
endloop
endfacet
facet normal 0.89 0 0.45
outer loop
vertex -368 -1 2184
vertex -368 3 2184
vertex -370 -14 2188
endloop
endfacet
facet normal 0.93 -0.024 0.37
outer loop
vertex -370 17 2190
vertex -370 -14 2188
vertex -368 3 2184
endloop
endfacet
facet normal 0.77 -0.15 0.62
outer loop
vertex -368 3 2184
vertex -368 7 2185
vertex -370 17 2190
endloop
endfacet
facet normal 0.68 0.41 0.61
outer loop
vertex -368 -6 2126
vertex -368 -3 2124
vertex -371 -1 2126
endloop
endfacet
facet normal 0.84 0.5 -0.2
outer loop
vertex -371 -1 2126
vertex -368 -2 2136
vertex -368 -6 2126
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -34 2050
vertex -368 -81 2069
vertex -368 -36 2050
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -368 -36 2050
vertex -368 -81 2069
vertex -368 -79 2068
endloop
endfacet
facet normal 0.79 -0.24 -0.57
outer loop
vertex -368 -36 2050
vertex -368 -79 2068
vertex -372 -85 2065
endloop
endfacet
facet normal 0.87 0.12 0.48
outer loop
vertex -371 -49 2149
vertex -368 -51 2144
vertex -368 -47 2143
endloop
endfacet
facet normal 0.58 -0.58 0.58
outer loop
vertex -368 -55 2140
vertex -368 -51 2144
vertex -371 -49 2149
endloop
endfacet
facet normal 0.8 -0.27 -0.53
outer loop
vertex -368 -79 2068
vertex -368 -81 2069
vertex -372 -85 2065
endloop
endfacet
facet normal -0.87 0.44 0.22
outer loop
vertex -369 119 2144
vertex -368 120 2146
vertex -369 140 2102
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 69 2118
vertex -368 69 2120
vertex -369 69 2120
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -368 69 2118
vertex -369 69 2120
vertex -372 69 2120
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -368 -51 2144
vertex -368 -55 2140
vertex -368 -53 2146
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex -370 152 2061
vertex -370 104 2041
vertex -371 152 2061
endloop
endfacet
facet normal -0.6 0.3 -0.75
outer loop
vertex -371 152 2061
vertex -370 104 2041
vertex -371 102 2041
endloop
endfacet
facet normal -0.24 0.36 -0.9
outer loop
vertex -371 102 2041
vertex -374 155 2063
vertex -371 152 2061
endloop
endfacet
facet normal -0.094 0.38 -0.92
outer loop
vertex -374 155 2063
vertex -371 102 2041
vertex -375 101 2041
endloop
endfacet
facet normal -0.76 -0.62 -0.21
outer loop
vertex -374 155 2063
vertex -372 157 2050
vertex -371 152 2061
endloop
endfacet
facet normal -0.79 -0.6 -0.13
outer loop
vertex -372 150 2074
vertex -369 140 2102
vertex -374 155 2063
endloop
endfacet
facet normal -0.99 -0.046 0.16
outer loop
vertex -374 155 2063
vertex -375 101 2041
vertex -372 150 2074
endloop
endfacet
facet normal -0.97 -0.095 0.23
outer loop
vertex -375 101 2041
vertex -372 97 2052
vertex -372 150 2074
endloop
endfacet
facet normal -0.77 0.57 0.29
outer loop
vertex -372 150 2074
vertex -369 119 2144
vertex -369 140 2102
endloop
endfacet
facet normal -0.87 0.44 0.23
outer loop
vertex -372 150 2074
vertex -370 117 2144
vertex -369 119 2144
endloop
endfacet
facet normal -0.99 0.1 0.076
outer loop
vertex -372 150 2074
vertex -372 102 2138
vertex -370 117 2144
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 150 2074
vertex -372 97 2052
vertex -372 102 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 97 2052
vertex -372 69 2120
vertex -372 102 2138
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -372 69 2120
vertex -372 49 2135
vertex -372 102 2138
endloop
endfacet
facet normal -1 -0.0013 0.023
outer loop
vertex -372 49 2135
vertex -370 17 2219
vertex -372 102 2138
endloop
endfacet
facet normal -1 -0.062 0
outer loop
vertex -372 49 2135
vertex -370 17 2190
vertex -370 17 2219
endloop
endfacet
facet normal -1 -0.0023 0.035
outer loop
vertex -372 49 2135
vertex -370 -14 2188
vertex -370 17 2190
endloop
endfacet
facet normal -1 -0.022 0.011
outer loop
vertex -372 49 2135
vertex -371 -1 2126
vertex -370 -14 2188
endloop
endfacet
facet normal -1 0.028 0.00086
outer loop
vertex -370 -14 2188
vertex -371 -49 2149
vertex -370 -15 2220
endloop
endfacet
facet normal -1 0.0086 0.018
outer loop
vertex -371 -1 2126
vertex -371 -49 2149
vertex -370 -14 2188
endloop
endfacet
facet normal -1 -0.032 -0.067
outer loop
vertex -371 -1 2126
vertex -364 -36 2039
vertex -371 -49 2149
endloop
endfacet
facet normal -0.99 0.14 -0.047
outer loop
vertex -364 -36 2039
vertex -372 -85 2065
vertex -371 -49 2149
endloop
endfacet
endsolid station
```

### Watch it unfold

Click a step to open the 3D model at that moment.

<p align="center">
  <a href="https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/?t=0"><img alt="Step 1: folded, 750 mm long" src="images/readme/fold-1.svg" width="24%"></a>
  <a href="https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/?t=0.5"><img alt="Step 2: the legs swing out on one hinge each" src="images/readme/fold-2.svg" width="24%"></a>
  <a href="https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/?t=0.7"><img alt="Step 3: the legs get longer" src="images/readme/fold-3.svg" width="24%"></a>
  <a href="https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/?t=1"><img alt="Step 4: the dip bars go on" src="images/readme/fold-4.svg" width="24%"></a>
</p>

## How it works

![The station with six numbered parts](images/readme/anatomy.svg)

Open a number to see what the part does, what it's made of and where its files are.

<details>
<summary><b>1. Pull-up bar</b>: 4130 steel, one piece</summary>
<br>

The bar bends the most in the middle, so there's no joint there. Steel is strong, stiff and easy to weld.

Files: [drawing FPS-005](drawings/FPS-005.png) · [STEP](model/parts/pullup_bar.step)

</details>

<details>
<summary><b>2. Hub</b>: 4130 steel, joins the bar to two legs</summary>
<br>

![The hub that joins the bar to two legs](images/detail-hub.png)

The orange part is the *hub*. Every load passes through it. Each leg turns about 105° on one hinge here, like the leg of a folding table.

Files: [drawing FPS-004](drawings/FPS-004.png) · [flat plates FPS-013](drawings/FPS-013.png) · [STEP](model/parts/hub.step)

</details>

<details>
<summary><b>3. Leg</b>: 6005A and 6061 aluminum, five sliding tubes</summary>
<br>

Each leg is five square tubes that slide inside each other, like a tripod leg. Two spring pins lock every joint. If a pin isn't all the way in, you can see red.

Aluminum is light, and these tubes are sold in sizes that slide together.

Files: [leg FPS-003](drawings/FPS-003.png) · [tubes FPS-009](drawings/FPS-009.png) · [foot tube FPS-006](drawings/FPS-006.png) · STEP for tubes [1](model/parts/leg_tube_1.step), [2](model/parts/leg_tube_2.step), [3](model/parts/leg_tube_3.step), [4](model/parts/leg_tube_4.step), [5](model/parts/leg_tube_5.step)

</details>

<details>
<summary><b>4. Dip arm</b>: swings out, and the dip bar drops on</summary>
<br>

![A dip bar held up by an arm and two slings](images/detail-dip-arm.png)

The dip bars sit on four swing-out arms. A 7075 aluminum *collar* holds each arm to its leg. 7075 is very strong for its weight, and the collar doesn't need welding.

Files: [arm FPS-011](drawings/FPS-011.png) · [collar FPS-010](drawings/FPS-010.png) · [dip bar FPS-005](drawings/FPS-005.png) · STEP for the [arm](model/parts/dip_arm_a.step), [collar](model/parts/arm_collar_a.step), [dip bar](model/parts/dip_bar.step)

</details>

<details>
<summary><b>5. Slings</b>: HMPE webbing, hold the arms up from the hubs</summary>
<br>

The slings made the biggest difference. My earlier version held the dip bars on stiff arms, and those arms twisted the legs. Now the slings carry the weight up to the hubs, so the legs mostly get *pushed* along their length. Tubes are much better at that than at being bent.

HMPE barely stretches and weighs almost nothing.

</details>

<details>
<summary><b>6. Foot strap</b>: HMPE webbing, ties the feet together</summary>
<br>

It stops the legs from sliding apart, even on a slippery floor. The frame depends on it, and that's one of [the things that still worry me](#what-still-worries-me).

</details>

### Where your weight goes

The dip load skips the arms and travels up the slings, so the legs mostly get pushed.

![Animated load path: the bar bends, the slings and foot strap are pulled, and the four legs are pushed](images/readme/load-path.svg)

## How the design changed

![Estimated weight at each step, from 14 kg to 70.7 kg and down to 25.4 kg](images/readme/weight-history.svg)

Almost every fix made it heavier. The one big drop came from changing how the load travels through the frame. That saved far more weight than thinner tubes ever could.

<details>
<summary><b>Version 1</b>: a kit of tubes and pins, 21.6 kg</summary>
<br>

<img alt="Version 1 set up" src="history/version-1-pin-kit/open.png" width="420">

It passed its strength checks, but it was a pile of loose parts and slow to put together.

**What I changed next:** everything stays connected and folds.

</details>

<details>
<summary><b>Version 2</b>: one piece that folds, 40.3 kg</summary>
<br>

<img alt="Version 2 set up" src="history/version-2-one-piece-fold/open.png" width="420">

All eight strength checks passed, and then the safety review found ten faults. The worst one: the leg locks couldn't close all the way.

**What I changed next:** new locks, wider feet and a longer bundle.

</details>

<details>
<summary><b>Version 3</b>: strength first, 70.7 kg</summary>
<br>

<img alt="Version 3 set up" src="history/version-3-strength-first/open.png" width="420">

I put strength first and worried about weight later. It worked on paper, but nobody wants to carry 71 kg.

**What I changed next:** a new way to carry the load.

</details>

<details>
<summary><b>Version 4</b>: the folding table, 25.4 kg</summary>
<br>

<img alt="Version 4 set up" src="images/station-open.png" width="420">

The slings came back, the knees are gone and the bar is one piece. The review of the first draft found loose collars, weak welds and rubbing slings. I fixed those, and the fixes still need their own review.

</details>

The full story, with every failure and why I made each choice, is in **[DESIGN_HISTORY.md](DESIGN_HISTORY.md)**.

> [!IMPORTANT]
> The biggest lesson so far: **passing a stress test doesn't mean a design is safe.** Several versions passed every test and still had serious problems, because the tests only covered the loads I had thought of.

## The engineering behind it

**[Try the load calculator](https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/loads.html).** Change the person's weight and the load on the bar, and watch the forces move.

Or guess each answer first, then open the working. These are the checks on [sheet FPS-008](drawings/FPS-008.png) and in [`hand_checks.py`](analysis/hand_checks.py).

<details>
<summary><b>How hard can you pull sideways before it tips?</b></summary>
<br>

About **655 N**. I treat the whole frame as one free body and take moments about the feet on one side:

$$H \times 2200 = (1275 + 249) \times 945 \quad\Rightarrow\quad H \approx 655 \text{ N}$$

Here 1275 N is a 130 kg person and 249 N is the frame. If only half of the person's weight is on the bar, it drops to about 381 N. That's why swinging isn't allowed.

</details>

<details>
<summary><b>How close is the bar to bending for good?</b></summary>
<br>

The *safety factor* is about **2.5**. My target is 2.

I put twice body weight in the middle and treat the ends as pinned, which is the cautious choice:

$$M = \frac{PL}{4} = \frac{2550 \times 611}{4} \approx 390 \text{ N·m}$$

$$\sigma = \frac{Mc}{I} \approx 172 \text{ MPa} \quad\Rightarrow\quad \frac{435}{172} \approx 2.5$$

The bar is 38.1 mm across with a 2.41 mm wall, and the steel yields at 435 MPa.

</details>

<details>
<summary><b>How hard does each leg get pushed?</b></summary>
<br>

About **785 N**. Each foot carries a quarter of the load:

$$R = \frac{2550 + 249}{4} \approx 700 \text{ N}$$

The leg leans 27° from vertical, so the push along it is a bit more, and the foot tries to slide out:

$$N = \frac{700}{\cos 27°} \approx 785 \text{ N} \qquad T = 700 \tan 27° \approx 356 \text{ N}$$

The foot strap has to supply that 356 N if the floor gives no grip.

</details>

<details>
<summary><b>What if one small pin has to hold a whole leg?</b></summary>
<br>

I load one 5 mm lock pin with 1467 N by itself:

$$\tau = \frac{1467}{\frac{\pi}{4} \times 5^2} \approx 75 \text{ MPa}$$

The tube wall gets squeezed at about 105 MPa. This is only the pin on paper. Nobody has tested the real locks, and I haven't found a load rating for them.

</details>

### Where it's closest to the limit

![Estimated safety factors: bar 2.04 against 1.5, hub 2.10 against 2, leg tube 4 2.25 against 2, leg tube 3 2.31 against 2](images/readme/safety-factors.svg)

These come from the [Python frame model](analysis/README.md) and the hub check, not from a test. The bar is lower here than in the hand check because the load is bigger.

## Drawings

All 13 sheets are in one **[PDF drawing set](drawings/drawing-set.pdf)**. Click a sheet to open it.

| | |
|:---:|:---:|
| [![General arrangement drawing](drawings/FPS-001.png)](drawings/FPS-001.png)<br>**FPS-001** The whole station | [![Leg drawing with a section through a lock](drawings/FPS-003.png)](drawings/FPS-003.png)<br>**FPS-003** One leg, cut through a lock |
| [![Hub drawing](drawings/FPS-004.png)](drawings/FPS-004.png)<br>**FPS-004** The hub | [![Free-body diagrams](drawings/FPS-008.png)](drawings/FPS-008.png)<br>**FPS-008** Free-body diagrams |

<details>
<summary><b>See all 13 sheets</b></summary>
<br>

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

</details>

I found a gap by using them. When I modeled the dip bar in Onshape from sheet 5, the holes had no sizes. Checking the rest turned up more missing dimensions, so I went to revision B and added five sheets.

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

**I used AI on this project, and I want to be clear about how.** I came up with the idea, set the requirements, compared it with products you can buy, and made the calls on what to change. Claude did the CAD modeling, the first simulations, the drawings and the graphics on this page under my direction, and ChatGPT helped with some of the research. My job now is to check all of it myself, by hand, in Ansys, and then with real parts.

## What's in this repo

| Open | To see |
|---|---|
| **[DESIGN_HISTORY.md](DESIGN_HISTORY.md)** | Every version, what failed and why I changed it |
| **[NEXT_STEPS.md](NEXT_STEPS.md)** | What's left to do, and every test |
| **[MAKING_IT.md](MAKING_IT.md)** | How I'd build it, one leg first |
| **[drawings](drawings)** | Engineering drawings (PDF and PNG) |
| **[model](model)** | 3D files: STEP for CAD, STL for viewing |
| **[analysis](analysis)** | Python calculations and their results |
| **[history](history)** | 3D files and pictures of the older versions |
| **[docs](docs)** | The interactive 3D viewer and the load calculator |
