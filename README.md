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

### Spin a part right here

This is the *hub*, the part that joins the bar to two legs. Every load passes through it. Drag to turn it, scroll to zoom. To turn and fold the whole station, open the [full 3D model](https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/).

<!-- The numbers in the next block are the 3D model. Scroll past them to keep editing. -->

```stl
solid hub
facet normal -1 0 0
outer loop
vertex -34.9 -106.6 70.3
vertex -34.9 -115 74.3
vertex -34.9 -88.6 127.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -49.7 47.2
vertex -34.9 -58.6 50.3
vertex -34.9 -37.2 101.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 33.4 85.2
vertex -34.9 49.9 47.3
vertex -34.9 48.3 49.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -85.2 121.8
vertex -34.9 -106.6 70.3
vertex -34.9 -88.6 127.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -28.4 102
vertex -34.9 -49.7 47.2
vertex -34.9 -37.2 101.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 37.2 101.9
vertex -34.9 58.6 50.3
vertex -34.9 49.9 47.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -88.6 127.9
vertex -34.9 -115 74.3
vertex -34.9 -93.1 128.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -85.2 121.8
vertex -34.9 -88.6 127.9
vertex -34.9 -37.2 101.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -37.2 101.9
vertex -34.9 -88.6 127.9
vertex -34.9 -33.4 166.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -37.2 101.9
vertex -34.9 -33.4 166.6
vertex -34.9 -28.4 102
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -28.4 102
vertex -34.9 -33.4 166.6
vertex -34.9 -24.2 106.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -24.2 106.7
vertex -34.9 -33.4 166.6
vertex -34.9 -12.9 101.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 -12.9 101.1
vertex -34.9 -33.4 166.6
vertex -34.9 5.4 98.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 5.4 98.9
vertex -34.9 -33.4 166.6
vertex -34.9 9.4 218.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 5.4 98.9
vertex -34.9 9.4 218.2
vertex -34.9 14.8 178.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 14.8 178.3
vertex -34.9 9.4 218.2
vertex -34.9 17.8 194.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 5.4 98.9
vertex -34.9 14.8 178.3
vertex -34.9 21.7 168.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 5.4 98.9
vertex -34.9 21.7 168.3
vertex -34.9 28.8 109.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 17.8 194.5
vertex -34.9 9.4 218.2
vertex -34.9 34.7 225.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 28.8 109.8
vertex -34.9 21.7 168.3
vertex -34.9 26.7 165.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 17.8 194.5
vertex -34.9 34.7 225.7
vertex -34.9 32.1 202.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 28.8 109.8
vertex -34.9 26.7 165.4
vertex -34.9 31.3 102.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 31.3 102.9
vertex -34.9 26.7 165.4
vertex -34.9 30.7 164.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 31.3 102.9
vertex -34.9 30.7 164.3
vertex -34.9 33.4 85.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 26.8 101
vertex -34.9 31.3 102.9
vertex -34.9 33.4 85.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 33.4 85.2
vertex -34.9 30.7 164.3
vertex -34.9 37.2 164.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 33.4 85.2
vertex -34.9 37.2 164.3
vertex -34.9 37.2 101.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 37.2 101.9
vertex -34.9 37.2 164.3
vertex -34.9 44.8 167.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 32.1 202.6
vertex -34.9 34.7 225.7
vertex -34.9 47.6 197
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 33.4 85.2
vertex -34.9 37.2 101.9
vertex -34.9 49.9 47.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 37.2 101.9
vertex -34.9 44.8 167.5
vertex -34.9 51.5 175.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 47.6 197
vertex -34.9 34.7 225.7
vertex -34.9 52.6 220.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 47.6 197
vertex -34.9 52.6 220.8
vertex -34.9 52.8 185.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 52.8 185.6
vertex -34.9 52.6 220.8
vertex -34.9 67.6 209
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 51.5 175.5
vertex -34.9 52.8 185.6
vertex -34.9 67.6 209
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 37.2 101.9
vertex -34.9 51.5 175.5
vertex -34.9 67.6 209
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 37.2 101.9
vertex -34.9 67.6 209
vertex -34.9 70.7 163
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 70.7 163
vertex -34.9 67.6 209
vertex -34.9 74.7 173.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 74.7 173.2
vertex -34.9 67.6 209
vertex -34.9 75.7 188.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 37.2 101.9
vertex -34.9 70.7 163
vertex -34.9 85.2 121.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 85.2 121.8
vertex -34.9 70.7 163
vertex -34.9 88.6 126.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 85.2 121.8
vertex -34.9 88.6 126.7
vertex -34.9 93.1 128.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 85.2 121.8
vertex -34.9 93.1 128.6
vertex -34.9 115 74.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 48.3 49.3
vertex -34.9 26.8 101
vertex -34.9 33.4 85.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -34.9 106.6 70.3
vertex -34.9 85.2 121.8
vertex -34.9 115 74.1
endloop
endfacet
facet normal 0 -0.93 0.37
outer loop
vertex -30.9 -93.1 128.6
vertex -34.9 -93.1 128.6
vertex -34.9 -115 74.3
endloop
endfacet
facet normal 0.032 -0.93 0.37
outer loop
vertex -30.9 -93.1 128.6
vertex -34.9 -115 74.3
vertex -30.9 -114.9 74.2
endloop
endfacet
facet normal -0.12 -0.43 -0.9
outer loop
vertex -34.9 -115 74.3
vertex -34.9 -106.6 70.3
vertex -33.5 -109.3 71.4
endloop
endfacet
facet normal 0 -0.38 -0.93
outer loop
vertex -33.5 -109.3 71.4
vertex -34.9 -106.6 70.3
vertex -33.4 -106.6 70.3
endloop
endfacet
facet normal -0.011 -0.45 -0.89
outer loop
vertex -34.9 -115 74.3
vertex -33.5 -109.3 71.4
vertex -30.9 -114.9 74.2
endloop
endfacet
facet normal 0 -0.45 -0.89
outer loop
vertex -30.9 -114.9 74.2
vertex -33.5 -109.3 71.4
vertex -30.9 -109.3 71.4
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -33.4 -85.2 121.8
vertex -34.9 -106.6 70.3
vertex -34.9 -85.2 121.8
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -33.4 -85.2 121.8
vertex -33.4 -106.6 70.3
vertex -34.9 -106.6 70.3
endloop
endfacet
facet normal 0.39 0.14 0.91
outer loop
vertex -34.9 -93.1 128.6
vertex -30.9 -86.8 125.9
vertex -34.9 -88.6 127.9
endloop
endfacet
facet normal 0 0.39 0.92
outer loop
vertex -34.9 -93.1 128.6
vertex -30.9 -93.1 128.6
vertex -30.9 -86.8 125.9
endloop
endfacet
facet normal 0.39 -0.92 -0.042
outer loop
vertex -30.9 -87 130.3
vertex -34.9 -88.6 127.9
vertex -30.9 -86.8 125.9
endloop
endfacet
facet normal 0 -0.57 0.82
outer loop
vertex -34.9 -88.6 127.9
vertex -30.9 -33.4 166.6
vertex -34.9 -33.4 166.6
endloop
endfacet
facet normal -0.26 -0.54 0.8
outer loop
vertex -34.9 -88.6 127.9
vertex -30.9 -87 130.3
vertex -30.9 -33.4 166.6
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -34.9 -85.2 121.8
vertex -34.9 -37.2 101.9
vertex -33.4 -37.2 101.9
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -34.9 -85.2 121.8
vertex -33.4 -37.2 101.9
vertex -33.4 -85.2 121.8
endloop
endfacet
facet normal 0 -0.33 -0.94
outer loop
vertex -34.9 -58.6 50.3
vertex -34.9 -49.7 47.2
vertex -33.4 -58.6 50.3
endloop
endfacet
facet normal -0.31 -0.36 -0.88
outer loop
vertex -33.4 -58.6 50.3
vertex -34.9 -49.7 47.2
vertex -33.4 -55.9 49.2
endloop
endfacet
facet normal 0 -0.31 -0.95
outer loop
vertex -33.4 -55.9 49.2
vertex -34.9 -49.7 47.2
vertex -30.9 -55.9 49.2
endloop
endfacet
facet normal 0.041 -0.28 -0.96
outer loop
vertex -30.9 -55.9 49.2
vertex -34.9 -49.7 47.2
vertex -30.9 -49.8 47.4
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.4 -37.2 101.9
vertex -34.9 -37.2 101.9
vertex -34.9 -58.6 50.3
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.4 -37.2 101.9
vertex -34.9 -58.6 50.3
vertex -33.4 -58.6 50.3
endloop
endfacet
facet normal 0.051 0.78 -0.62
outer loop
vertex -30.9 -48.3 49.3
vertex -30.9 -49.8 47.4
vertex -34.9 -49.7 47.2
endloop
endfacet
facet normal -0.42 0.85 -0.33
outer loop
vertex -30.9 -26.8 101
vertex -34.9 -49.7 47.2
vertex -34.9 -28.4 102
endloop
endfacet
facet normal -0.12 0.92 -0.38
outer loop
vertex -30.9 -26.8 101
vertex -30.9 -48.3 49.3
vertex -34.9 -49.7 47.2
endloop
endfacet
facet normal -0.0039 -0.78 0.62
outer loop
vertex -30.9 -33.1 167
vertex -30.9 -32.7 167.5
vertex -34.9 -33.4 166.6
endloop
endfacet
facet normal 0 -0.8 0.6
outer loop
vertex -30.9 -33.4 166.6
vertex -30.9 -33.1 167
vertex -34.9 -33.4 166.6
endloop
endfacet
facet normal -0.13 -0.76 0.63
outer loop
vertex -34.9 -33.4 166.6
vertex -30.9 6.4 215.4
vertex -34.9 9.4 218.2
endloop
endfacet
facet normal -0.0067 -0.77 0.63
outer loop
vertex -34.9 -33.4 166.6
vertex -30.9 -32.7 167.5
vertex -30.9 6.4 215.4
endloop
endfacet
facet normal 0.07 0.4 0.92
outer loop
vertex -34.9 -28.4 102
vertex -30.9 -29.8 102.3
vertex -30.9 -26.8 101
endloop
endfacet
facet normal -0.002 0.75 -0.67
outer loop
vertex -34.9 -28.4 102
vertex -34.9 -24.2 106.7
vertex -30.9 -24.1 106.8
endloop
endfacet
facet normal 0.27 0.6 -0.76
outer loop
vertex -34.9 -28.4 102
vertex -30.9 -24.1 106.8
vertex -30.9 -29.8 102.3
endloop
endfacet
facet normal 0.034 -0.46 -0.89
outer loop
vertex -30.9 -11.3 100.1
vertex -30.9 -24.1 106.8
vertex -34.9 -24.2 106.7
endloop
endfacet
facet normal -0.046 -0.44 -0.9
outer loop
vertex -34.9 -24.2 106.7
vertex -34.9 -12.9 101.1
vertex -30.9 -11.3 100.1
endloop
endfacet
facet normal -0.2 -0.12 -0.97
outer loop
vertex -34.9 -12.9 101.1
vertex -34.9 5.4 98.9
vertex -30.9 -11.3 100.1
endloop
endfacet
facet normal 0.29 0 -0.96
outer loop
vertex -30.9 10.2 100.1
vertex -30.9 -11.3 100.1
vertex -34.9 5.4 98.9
endloop
endfacet
facet normal -0.23 0.41 -0.88
outer loop
vertex -34.9 5.4 98.9
vertex -34.9 28.8 109.8
vertex -30.9 10.2 100.1
endloop
endfacet
facet normal 0.046 0.47 -0.88
outer loop
vertex -30.9 28.6 109.9
vertex -30.9 10.2 100.1
vertex -34.9 28.8 109.8
endloop
endfacet
facet normal -0.0091 0.93 -0.37
outer loop
vertex -34.9 70.7 163
vertex -34.9 74.7 173.2
vertex -30.9 70.7 162.9
endloop
endfacet
facet normal 0.12 0.94 -0.32
outer loop
vertex -30.9 75.7 177.6
vertex -30.9 70.7 162.9
vertex -34.9 74.7 173.2
endloop
endfacet
facet normal -0.18 0.98 -0.064
outer loop
vertex -34.9 74.7 173.2
vertex -34.9 75.7 188.6
vertex -30.9 75.7 177.6
endloop
endfacet
facet normal 0.24 0.97 0.087
outer loop
vertex -30.9 74 196.4
vertex -30.9 75.7 177.6
vertex -34.9 75.7 188.6
endloop
endfacet
facet normal -0.31 0.88 0.35
outer loop
vertex -34.9 75.7 188.6
vertex -34.9 67.6 209
vertex -30.9 74 196.4
endloop
endfacet
facet normal 0.26 0.82 0.5
outer loop
vertex -30.9 64.2 212.5
vertex -30.9 74 196.4
vertex -34.9 67.6 209
endloop
endfacet
facet normal -0.16 0.61 0.78
outer loop
vertex -34.9 67.6 209
vertex -34.9 52.6 220.8
vertex -30.9 64.2 212.5
endloop
endfacet
facet normal 0.054 0.57 0.82
outer loop
vertex -30.9 51.5 221.3
vertex -30.9 64.2 212.5
vertex -34.9 52.6 220.8
endloop
endfacet
facet normal -0.048 0.26 0.96
outer loop
vertex -34.9 52.6 220.8
vertex -34.9 34.7 225.7
vertex -30.9 51.5 221.3
endloop
endfacet
facet normal -0.018 0.26 0.97
outer loop
vertex -30.9 36.1 225.4
vertex -30.9 51.5 221.3
vertex -34.9 34.7 225.7
endloop
endfacet
facet normal 0.12 -0.14 0.98
outer loop
vertex -30.9 20.8 223.2
vertex -30.9 36.1 225.4
vertex -34.9 34.7 225.7
endloop
endfacet
facet normal -0.36 -0.26 0.89
outer loop
vertex -34.9 34.7 225.7
vertex -34.9 9.4 218.2
vertex -30.9 20.8 223.2
endloop
endfacet
facet normal 0.25 -0.46 0.85
outer loop
vertex -30.9 6.4 215.4
vertex -30.9 20.8 223.2
vertex -34.9 9.4 218.2
endloop
endfacet
facet normal -0.038 -0.99 0.13
outer loop
vertex -34.9 52.8 185.6
vertex -34.9 51.5 175.5
vertex -30.9 52.8 186.8
endloop
endfacet
facet normal -0.18 -0.97 0.18
outer loop
vertex -30.9 50.2 172.5
vertex -30.9 52.8 186.8
vertex -34.9 51.5 175.5
endloop
endfacet
facet normal 0.23 -0.75 0.63
outer loop
vertex -34.9 51.5 175.5
vertex -34.9 44.8 167.5
vertex -30.9 50.2 172.5
endloop
endfacet
facet normal -0.18 -0.59 0.79
outer loop
vertex -30.9 40.5 165.2
vertex -30.9 50.2 172.5
vertex -34.9 44.8 167.5
endloop
endfacet
facet normal 0.11 -0.39 0.92
outer loop
vertex -34.9 44.8 167.5
vertex -34.9 37.2 164.3
vertex -30.9 40.5 165.2
endloop
endfacet
facet normal -0.064 -0.19 0.98
outer loop
vertex -30.9 34.8 164.1
vertex -30.9 40.5 165.2
vertex -34.9 37.2 164.3
endloop
endfacet
facet normal 0.05 0 1
outer loop
vertex -34.9 37.2 164.3
vertex -34.9 30.7 164.3
vertex -30.9 34.8 164.1
endloop
endfacet
facet normal 0 0.049 1
outer loop
vertex -30.9 30.7 164.3
vertex -30.9 34.8 164.1
vertex -34.9 30.7 164.3
endloop
endfacet
facet normal 0 0.27 0.96
outer loop
vertex -34.9 30.7 164.3
vertex -34.9 26.7 165.4
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 0 0.27 0.96
outer loop
vertex -30.9 26.7 165.4
vertex -30.9 30.7 164.3
vertex -34.9 26.7 165.4
endloop
endfacet
facet normal 0 0.5 0.87
outer loop
vertex -34.9 26.7 165.4
vertex -34.9 21.7 168.3
vertex -30.9 26.7 165.4
endloop
endfacet
facet normal -0.029 0.52 0.85
outer loop
vertex -30.9 21.1 168.8
vertex -30.9 26.7 165.4
vertex -34.9 21.7 168.3
endloop
endfacet
facet normal 0.052 0.82 0.57
outer loop
vertex -34.9 21.7 168.3
vertex -34.9 14.8 178.3
vertex -30.9 21.1 168.8
endloop
endfacet
facet normal -0.093 0.85 0.52
outer loop
vertex -30.9 14.5 179.5
vertex -30.9 21.1 168.8
vertex -34.9 14.8 178.3
endloop
endfacet
facet normal 0.13 0.98 -0.18
outer loop
vertex -34.9 14.8 178.3
vertex -34.9 17.8 194.5
vertex -30.9 14.5 179.5
endloop
endfacet
facet normal 0.027 0.98 -0.21
outer loop
vertex -30.9 17.5 193.6
vertex -30.9 14.5 179.5
vertex -34.9 17.8 194.5
endloop
endfacet
facet normal -0.13 0.59 -0.8
outer loop
vertex -30.9 29.1 202.2
vertex -30.9 17.5 193.6
vertex -34.9 17.8 194.5
endloop
endfacet
facet normal 0.27 0.47 -0.84
outer loop
vertex -34.9 17.8 194.5
vertex -34.9 32.1 202.6
vertex -30.9 29.1 202.2
endloop
endfacet
facet normal -0.24 -0.19 -0.95
outer loop
vertex -30.9 45.3 199
vertex -30.9 29.1 202.2
vertex -34.9 32.1 202.6
endloop
endfacet
facet normal 0.27 -0.33 -0.91
outer loop
vertex -34.9 32.1 202.6
vertex -34.9 47.6 197
vertex -30.9 45.3 199
endloop
endfacet
facet normal -0.22 -0.83 -0.51
outer loop
vertex -30.9 52.8 186.8
vertex -30.9 45.3 199
vertex -34.9 47.6 197
endloop
endfacet
facet normal 0.12 -0.9 -0.41
outer loop
vertex -34.9 47.6 197
vertex -34.9 52.8 185.6
vertex -30.9 52.8 186.8
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -34.9 26.8 101
vertex -34.9 48.3 49.3
vertex -30.9 48.3 49.3
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -34.9 26.8 101
vertex -30.9 48.3 49.3
vertex -30.9 26.8 101
endloop
endfacet
facet normal 0.0097 -0.39 0.92
outer loop
vertex -34.9 26.8 101
vertex -30.9 31.4 102.9
vertex -34.9 31.3 102.9
endloop
endfacet
facet normal 0 -0.38 0.92
outer loop
vertex -34.9 26.8 101
vertex -30.9 26.8 101
vertex -30.9 31.4 102.9
endloop
endfacet
facet normal -0.014 -0.94 -0.34
outer loop
vertex -34.9 28.8 109.8
vertex -34.9 31.3 102.9
vertex -30.9 29.9 106.6
endloop
endfacet
facet normal -0.037 -0.93 -0.37
outer loop
vertex -34.9 28.8 109.8
vertex -30.9 29.9 106.6
vertex -30.9 28.6 109.9
endloop
endfacet
facet normal 0.023 -0.93 -0.38
outer loop
vertex -34.9 31.3 102.9
vertex -30.9 31.4 102.9
vertex -30.9 29.9 106.6
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 37.2 101.9
vertex -34.9 58.6 50.3
vertex -34.9 37.2 101.9
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 37.2 101.9
vertex -33.4 58.6 50.3
vertex -34.9 58.6 50.3
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex -33.4 37.2 101.9
vertex -34.9 37.2 101.9
vertex -34.9 85.2 121.8
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex -33.4 37.2 101.9
vertex -34.9 85.2 121.8
vertex -33.4 85.2 121.8
endloop
endfacet
facet normal 0 -0.78 -0.62
outer loop
vertex -34.9 48.3 49.3
vertex -34.9 49.9 47.3
vertex -30.9 48.3 49.3
endloop
endfacet
facet normal 0.037 -0.74 -0.67
outer loop
vertex -30.9 50.1 47.3
vertex -30.9 48.3 49.3
vertex -34.9 49.9 47.3
endloop
endfacet
facet normal -0.11 0.32 -0.94
outer loop
vertex -34.9 49.9 47.3
vertex -34.9 58.6 50.3
vertex -33.5 55.9 49.2
endloop
endfacet
facet normal 0 0.38 -0.93
outer loop
vertex -33.5 55.9 49.2
vertex -34.9 58.6 50.3
vertex -33.4 58.6 50.3
endloop
endfacet
facet normal -0.015 0.31 -0.95
outer loop
vertex -34.9 49.9 47.3
vertex -33.5 55.9 49.2
vertex -30.9 50.1 47.3
endloop
endfacet
facet normal -0.49 0.068 -0.87
outer loop
vertex -30.9 50.1 47.3
vertex -33.5 55.9 49.2
vertex -32.2 56.2 48.5
endloop
endfacet
facet normal 0.011 0.9 0.44
outer loop
vertex -30.9 70.7 162.9
vertex -34.9 88.6 126.7
vertex -34.9 70.7 163
endloop
endfacet
facet normal 0 0.9 0.44
outer loop
vertex -30.9 70.7 162.9
vertex -30.9 88.6 126.7
vertex -34.9 88.6 126.7
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -33.4 85.2 121.8
vertex -34.9 85.2 121.8
vertex -34.9 106.6 70.3
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -33.4 85.2 121.8
vertex -34.9 106.6 70.3
vertex -33.4 106.6 70.3
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -30.9 88.6 126.7
vertex -34.9 93.1 128.6
vertex -34.9 88.6 126.7
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -30.9 88.6 126.7
vertex -30.9 93.1 128.6
vertex -34.9 93.1 128.6
endloop
endfacet
facet normal 0 0.93 0.37
outer loop
vertex -30.9 93.1 128.6
vertex -34.9 115 74.1
vertex -34.9 93.1 128.6
endloop
endfacet
facet normal 0.014 0.93 0.37
outer loop
vertex -30.9 93.1 128.6
vertex -30.9 114.9 74.2
vertex -34.9 115 74.1
endloop
endfacet
facet normal 0 0.41 -0.91
outer loop
vertex -34.9 106.6 70.3
vertex -34.9 115 74.1
vertex -33.4 106.6 70.3
endloop
endfacet
facet normal -0.23 0.37 -0.9
outer loop
vertex -33.4 106.6 70.3
vertex -34.9 115 74.1
vertex -33.4 109.3 71.4
endloop
endfacet
facet normal 0 0.43 -0.9
outer loop
vertex -33.4 109.3 71.4
vertex -34.9 115 74.1
vertex -30.9 109.3 71.4
endloop
endfacet
facet normal 0.034 0.45 -0.89
outer loop
vertex -30.9 109.3 71.4
vertex -34.9 115 74.1
vertex -30.9 114.9 74.2
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.5 -109.3 71.4
vertex -32.8 -110.7 68
vertex -30.9 -109.3 71.4
endloop
endfacet
facet normal 0.0062 -0.92 0.38
outer loop
vertex -30.9 -86.8 125.9
vertex -30.9 -109.3 71.4
vertex -21.9 -100.9 91.6
endloop
endfacet
facet normal -0.0014 -0.92 0.38
outer loop
vertex -21.9 -100.9 91.6
vertex -30.9 -109.3 71.4
vertex -21.4 -102.9 86.8
endloop
endfacet
facet normal 0.061 -0.93 0.35
outer loop
vertex -30.9 -109.3 71.4
vertex -32.8 -110.7 68
vertex -21.4 -102.9 86.8
endloop
endfacet
facet normal 0.0072 -0.93 0.38
outer loop
vertex -21.4 -102.9 86.8
vertex -32.8 -110.7 68
vertex -19.8 -104.2 83.6
endloop
endfacet
facet normal 0.0077 -0.92 0.38
outer loop
vertex -30.9 -86.8 125.9
vertex -21.9 -100.9 91.6
vertex -16.9 -97.8 99
endloop
endfacet
facet normal 0.00099 -0.92 0.38
outer loop
vertex -19.8 -104.2 83.6
vertex -32.8 -110.7 68
vertex -15.5 -129.1 23.7
endloop
endfacet
facet normal -0.0061 -0.92 0.38
outer loop
vertex -19.8 -104.2 83.6
vertex -15.5 -129.1 23.7
vertex -16.7 -105.3 81
endloop
endfacet
facet normal 0.014 -0.92 0.38
outer loop
vertex -16.7 -105.3 81
vertex -15.5 -129.1 23.7
vertex -15 -122.4 39.8
endloop
endfacet
facet normal -0.051 -0.92 0.39
outer loop
vertex -15 -122.4 39.8
vertex -15.5 -129.1 23.7
vertex -14.3 -123.4 37.5
endloop
endfacet
facet normal -0.39 -0.86 0.34
outer loop
vertex -16.7 -105.3 81
vertex -15 -122.4 39.8
vertex -13.5 -107.1 80.1
endloop
endfacet
facet normal 0.014 -0.93 0.35
outer loop
vertex -13.5 -107.1 80.1
vertex -15 -122.4 39.8
vertex -12 -121.9 41
endloop
endfacet
facet normal 0.018 -0.92 0.38
outer loop
vertex -14.3 -123.4 37.5
vertex -15.5 -129.1 23.7
vertex -11.2 -123.3 37.6
endloop
endfacet
facet normal 0.59 -0.75 0.31
outer loop
vertex -13.5 -107.1 80.1
vertex -12 -121.9 41
vertex -11.7 -106 79.3
endloop
endfacet
facet normal 0.0082 -0.92 0.38
outer loop
vertex -11.2 -123.3 37.6
vertex -15.5 -129.1 23.7
vertex -11.1 -129.6 22.4
endloop
endfacet
facet normal 0.013 -0.92 0.38
outer loop
vertex -11.7 -106 79.3
vertex -12 -121.9 41
vertex -11.2 -123.3 37.6
endloop
endfacet
facet normal -0.0051 -0.93 0.38
outer loop
vertex -30.9 -86.8 125.9
vertex -16.9 -97.8 99
vertex -5.1 -97.5 99.9
endloop
endfacet
facet normal 0.0061 -0.92 0.38
outer loop
vertex -11.2 -123.3 37.6
vertex -11.1 -129.6 22.4
vertex -9 -106 79.3
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -11.7 -106 79.3
vertex -11.2 -123.3 37.6
vertex -9 -106 79.3
endloop
endfacet
facet normal -0.0076 -0.92 0.38
outer loop
vertex -9 -106 79.3
vertex -11.1 -129.6 22.4
vertex -4.2 -105.5 80.6
endloop
endfacet
facet normal 0.0063 -0.92 0.38
outer loop
vertex -4.2 -105.5 80.6
vertex -11.1 -129.6 22.4
vertex -0.8 -123 38.2
endloop
endfacet
facet normal 0.02 -0.92 0.38
outer loop
vertex -4.2 -105.5 80.6
vertex -0.8 -123 38.2
vertex -0.4 -103.8 84.5
endloop
endfacet
facet normal -0.029 -0.92 0.38
outer loop
vertex -0.4 -103.8 84.5
vertex -0.8 -123 38.2
vertex 0.1 -121.7 41.4
endloop
endfacet
facet normal -0.045 -0.92 0.38
outer loop
vertex -0.4 -103.8 84.5
vertex 0.1 -121.7 41.4
vertex 0.7 -102.9 86.8
endloop
endfacet
facet normal -0.097 -0.92 0.38
outer loop
vertex 0.7 -102.9 86.8
vertex 0.1 -121.7 41.4
vertex 0.8 -121.4 42.3
endloop
endfacet
facet normal 0.0051 -0.92 0.38
outer loop
vertex 0.7 -102.9 86.8
vertex 0.8 -121.4 42.3
vertex 1.1 -101.9 89.2
endloop
endfacet
facet normal -0.0056 -0.92 0.39
outer loop
vertex -0.8 -123 38.2
vertex -11.1 -129.6 22.4
vertex 3.9 -124.8 34
endloop
endfacet
facet normal 0.049 -0.92 0.38
outer loop
vertex 1.1 -101.9 89.2
vertex 0.8 -121.4 42.3
vertex 2.7 -120.8 43.5
endloop
endfacet
facet normal -0.028 -0.92 0.38
outer loop
vertex 1.1 -101.9 89.2
vertex 2.7 -120.8 43.5
vertex 5.4 -120.8 43.7
endloop
endfacet
facet normal -0.25 -0.9 0.35
outer loop
vertex 1 -100.9 91.7
vertex 1.1 -101.9 89.2
vertex 5.4 -120.8 43.7
endloop
endfacet
facet normal -0.0008 -0.92 0.38
outer loop
vertex 1 -100.9 91.7
vertex 5.4 -120.8 43.7
vertex 8.4 -121.3 42.5
endloop
endfacet
facet normal -0.013 -0.92 0.4
outer loop
vertex 3.9 -124.8 34
vertex -11.1 -129.6 22.4
vertex 9.7 -123.5 37.2
endloop
endfacet
facet normal -0.0045 -0.92 0.38
outer loop
vertex 1 -100.9 91.7
vertex 8.4 -121.3 42.5
vertex 9.7 -123.5 37.2
endloop
endfacet
facet normal -0.0013 -0.92 0.38
outer loop
vertex 9.7 -123.5 37.2
vertex -11.1 -129.6 22.4
vertex 19 -129.6 22.5
endloop
endfacet
facet normal -0.00056 -0.92 0.38
outer loop
vertex 1 -100.9 91.7
vertex 9.7 -123.5 37.2
vertex 19 -129.6 22.5
endloop
endfacet
facet normal 0.01 -0.92 0.39
outer loop
vertex 1 -100.9 91.7
vertex 19 -129.6 22.5
vertex 19.9 -122.7 39
endloop
endfacet
facet normal 0.11 -0.9 0.41
outer loop
vertex 0.2 -99.9 94.1
vertex 1 -100.9 91.7
vertex 19.9 -122.7 39
endloop
endfacet
facet normal -0.015 -0.93 0.38
outer loop
vertex 0.2 -99.9 94.1
vertex 19.9 -122.7 39
vertex 22.3 -121.8 41.3
endloop
endfacet
facet normal -0.076 -0.92 0.39
outer loop
vertex 19.9 -122.7 39
vertex 19 -129.6 22.5
vertex 20.7 -123.4 37.5
endloop
endfacet
facet normal 0.0094 -0.92 0.38
outer loop
vertex 20.7 -123.4 37.5
vertex 19 -129.6 22.5
vertex 24.7 -128.8 24.3
endloop
endfacet
facet normal 0.017 -0.92 0.38
outer loop
vertex 20.7 -123.4 37.5
vertex 24.7 -128.8 24.3
vertex 23.8 -123.3 37.6
endloop
endfacet
facet normal -0.002 -0.92 0.38
outer loop
vertex 23.8 -123.3 37.6
vertex 24.7 -128.8 24.3
vertex 27.3 -127.4 27.7
endloop
endfacet
facet normal 0.00081 -0.92 0.38
outer loop
vertex 23.8 -123.3 37.6
vertex 27.3 -127.4 27.7
vertex 28.1 -86.7 125.9
endloop
endfacet
facet normal 0.018 -0.92 0.38
outer loop
vertex 22.3 -121.8 41.3
vertex 23.8 -123.3 37.6
vertex 28.1 -86.7 125.9
endloop
endfacet
facet normal 0.00023 -0.92 0.38
outer loop
vertex 0.2 -99.9 94.1
vertex 22.3 -121.8 41.3
vertex 28.1 -86.7 125.9
endloop
endfacet
facet normal 0.00067 -0.92 0.38
outer loop
vertex -5.1 -97.5 99.9
vertex 0.2 -99.9 94.1
vertex 28.1 -86.7 125.9
endloop
endfacet
facet normal 0.0016 -0.92 0.38
outer loop
vertex -30.9 -86.8 125.9
vertex -5.1 -97.5 99.9
vertex 28.1 -86.7 125.9
endloop
endfacet
facet normal 0.39 -0.85 0.35
outer loop
vertex 28.1 -86.7 125.9
vertex 27.3 -127.4 27.7
vertex 28.1 -89 120.3
endloop
endfacet
facet normal -0.016 -0.92 0.38
outer loop
vertex 28.1 -89 120.3
vertex 27.3 -127.4 27.7
vertex 31 -121.2 42.8
endloop
endfacet
facet normal 0.064 -0.92 0.38
outer loop
vertex 28.1 -89 120.3
vertex 31 -121.2 42.8
vertex 31.6 -116.1 54.9
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex 28.1 -89 120.3
vertex 31.6 -116.1 54.9
vertex 31.6 -89 120.3
endloop
endfacet
facet normal 0.52 -0.83 0.21
outer loop
vertex 31 -121.2 42.8
vertex 27.3 -127.4 27.7
vertex 32.1 -122.1 36.6
endloop
endfacet
facet normal -0.0051 -0.92 0.39
outer loop
vertex 31.6 -116.1 54.9
vertex 31 -121.2 42.8
vertex 34.9 -120.8 43.8
endloop
endfacet
facet normal -0.0036 0.92 -0.38
outer loop
vertex -33.4 -85.4 121
vertex -16.7 -125.4 24.7
vertex -33.3 -107.2 68.6
endloop
endfacet
facet normal 0.049 0.93 -0.38
outer loop
vertex -33.4 -85.4 121
vertex -15.4 -126.2 22.9
vertex -16.7 -125.4 24.7
endloop
endfacet
facet normal -6.9e-05 0.92 -0.38
outer loop
vertex -33.4 -85.4 121
vertex -15.3 -98.5 89.5
vertex -15.4 -126.2 22.9
endloop
endfacet
facet normal 1 0.069 -0.03
outer loop
vertex -15.3 -98.5 89.5
vertex -15.3 -99.2 87.9
vertex -15.4 -126.2 22.9
endloop
endfacet
facet normal -0.22 0.9 -0.37
outer loop
vertex -15.3 -99.2 87.9
vertex -15.1 -119.9 37.9
vertex -15.4 -126.2 22.9
endloop
endfacet
facet normal -0.00062 0.92 -0.38
outer loop
vertex -33.4 -85.4 121
vertex -13.1 -97 93.1
vertex -15.3 -98.5 89.5
endloop
endfacet
facet normal -0.033 0.92 -0.38
outer loop
vertex -15.3 -99.2 87.9
vertex -14.7 -99.8 86.4
vertex -15.1 -119.9 37.9
endloop
endfacet
facet normal 0.13 0.92 -0.38
outer loop
vertex -14.7 -99.8 86.4
vertex -14.7 -119.5 39
vertex -15.1 -119.9 37.9
endloop
endfacet
facet normal 0.029 0.92 -0.39
outer loop
vertex -15.1 -119.9 37.9
vertex -12.7 -120.9 35.7
vertex -15.4 -126.2 22.9
endloop
endfacet
facet normal -0.034 0.92 -0.38
outer loop
vertex -14.7 -99.8 86.4
vertex -13.6 -100.3 85.1
vertex -14.7 -119.5 39
endloop
endfacet
facet normal -0.0072 0.92 -0.38
outer loop
vertex -13.6 -100.3 85.1
vertex -13.6 -119.2 39.7
vertex -14.7 -119.5 39
endloop
endfacet
facet normal 0.0013 0.92 -0.38
outer loop
vertex -12.7 -120.9 35.7
vertex -13.4 -126.7 21.7
vertex -15.4 -126.2 22.9
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -13.6 -100.3 85.1
vertex -12.3 -119.2 39.7
vertex -13.6 -119.2 39.7
endloop
endfacet
facet normal 0.042 0.92 -0.38
outer loop
vertex -13.6 -100.3 85.1
vertex -12.1 -100.7 84.3
vertex -12.3 -119.2 39.7
endloop
endfacet
facet normal 0.0089 0.92 -0.38
outer loop
vertex -12.1 -100.7 84.3
vertex -11.3 -119.5 39
vertex -12.3 -119.2 39.7
endloop
endfacet
facet normal -0.026 0.92 -0.38
outer loop
vertex -12.7 -120.9 35.7
vertex -11.1 -126.8 21.3
vertex -13.4 -126.7 21.7
endloop
endfacet
facet normal -0.14 0.91 -0.38
outer loop
vertex -12.1 -100.7 84.3
vertex -10.9 -119.9 37.9
vertex -11.3 -119.5 39
endloop
endfacet
facet normal -0.045 0.92 -0.38
outer loop
vertex -12.7 -120.9 35.7
vertex -10.9 -119.9 37.9
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal -0.013 0.92 -0.38
outer loop
vertex -12.1 -100.7 84.3
vertex -10.4 -100.8 84
vertex -10.9 -119.9 37.9
endloop
endfacet
facet normal 0.014 0.93 -0.38
outer loop
vertex -33.4 -85.4 121
vertex -7.8 -97.2 92.8
vertex -13.1 -97 93.1
endloop
endfacet
facet normal 0.012 0.92 -0.38
outer loop
vertex -10.4 -100.8 84
vertex -8.6 -100.7 84.3
vertex -10.9 -119.9 37.9
endloop
endfacet
facet normal 0.046 0.92 -0.38
outer loop
vertex -10.9 -119.9 37.9
vertex -8.6 -100.7 84.3
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal -0.024 0.92 -0.38
outer loop
vertex -8.6 -100.7 84.3
vertex -5.8 -99.8 86.3
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal 0.0062 0.92 -0.38
outer loop
vertex -5.8 -99.8 86.3
vertex -0.6 -119.8 38.3
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal 0.041 0.92 -0.38
outer loop
vertex -5.4 -98.5 89.5
vertex -0.6 -119.8 38.3
vertex -5.8 -99.8 86.3
endloop
endfacet
facet normal 0.0052 0.92 -0.38
outer loop
vertex -0.6 -119.8 38.3
vertex 0.3 -121.3 34.7
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal -0.039 0.92 -0.39
outer loop
vertex -5.4 -98.5 89.5
vertex 0.2 -118.8 40.6
vertex -0.6 -119.8 38.3
endloop
endfacet
facet normal -0.0086 0.92 -0.38
outer loop
vertex -5.4 -98.5 89.5
vertex 4.8 -117.8 42.9
vertex 0.2 -118.8 40.6
endloop
endfacet
facet normal -0.0089 0.93 -0.37
outer loop
vertex 0.3 -121.3 34.7
vertex 6.9 -121.8 33.3
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal 0.0095 0.92 -0.38
outer loop
vertex -5.4 -98.5 89.5
vertex 9.9 -119.5 38.9
vertex 4.8 -117.8 42.9
endloop
endfacet
facet normal 0.0052 0.92 -0.38
outer loop
vertex 9.9 -119.5 38.9
vertex 20.4 -126.8 21.4
vertex 6.9 -121.8 33.3
endloop
endfacet
facet normal 0.0012 0.92 -0.39
outer loop
vertex 6.9 -121.8 33.3
vertex 20.4 -126.8 21.4
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal 0.0066 0.92 -0.38
outer loop
vertex -5.4 -98.5 89.5
vertex 20.4 -126.8 21.4
vertex 9.9 -119.5 38.9
endloop
endfacet
facet normal -0.0069 0.92 -0.39
outer loop
vertex -5.4 -98.5 89.5
vertex 19.9 -119.9 37.9
vertex 20.4 -126.8 21.4
endloop
endfacet
facet normal 0.15 0.94 -0.31
outer loop
vertex -6 -97.9 91
vertex 19.9 -119.9 37.9
vertex -5.4 -98.5 89.5
endloop
endfacet
facet normal 0.0036 0.92 -0.38
outer loop
vertex -6 -97.9 91
vertex 21.8 -119 40.1
vertex 19.9 -119.9 37.9
endloop
endfacet
facet normal -0.011 0.92 -0.39
outer loop
vertex 19.9 -119.9 37.9
vertex 20.9 -120.6 36.2
vertex 20.4 -126.8 21.4
endloop
endfacet
facet normal 0.015 0.92 -0.39
outer loop
vertex 20.9 -120.6 36.2
vertex 24 -120.4 36.8
vertex 20.4 -126.8 21.4
endloop
endfacet
facet normal 0.00014 0.92 -0.38
outer loop
vertex -6 -97.9 91
vertex 22.7 -108.1 66.4
vertex 21.8 -119 40.1
endloop
endfacet
facet normal 0.15 0.96 -0.23
outer loop
vertex -7.8 -97.2 92.8
vertex 22.7 -108.1 66.4
vertex -6 -97.9 91
endloop
endfacet
facet normal -0.021 0.92 -0.4
outer loop
vertex -33.4 -85.4 121
vertex 22.7 -108.1 66.4
vertex -7.8 -97.2 92.8
endloop
endfacet
facet normal 0.013 0.92 -0.38
outer loop
vertex 22.7 -108.1 66.4
vertex 24 -120.4 36.8
vertex 21.8 -119 40.1
endloop
endfacet
facet normal -0.0071 0.92 -0.38
outer loop
vertex 24 -120.4 36.8
vertex 25.8 -125.6 24.2
vertex 20.4 -126.8 21.4
endloop
endfacet
facet normal -0.027 0.92 -0.38
outer loop
vertex 22.7 -108.1 66.4
vertex 25.8 -125.6 24.2
vertex 24 -120.4 36.8
endloop
endfacet
facet normal -0.00017 0.92 -0.38
outer loop
vertex -33.4 -85.4 121
vertex 27.5 -107.6 67.6
vertex 22.7 -108.1 66.4
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -33.4 -85.4 121
vertex 27.6 -85.4 121
vertex 27.5 -107.6 67.6
endloop
endfacet
facet normal 0.3 0.88 -0.37
outer loop
vertex 27.6 -85.4 121
vertex 27.6 -107.8 67.2
vertex 27.5 -107.6 67.6
endloop
endfacet
facet normal 0.0055 0.92 -0.38
outer loop
vertex 22.7 -108.1 66.4
vertex 30 -118.5 41.4
vertex 25.8 -125.6 24.2
endloop
endfacet
facet normal 0.024 0.92 -0.39
outer loop
vertex 30 -118.5 41.4
vertex 31 -118.4 41.7
vertex 25.8 -125.6 24.2
endloop
endfacet
facet normal 0.47 0.76 -0.45
outer loop
vertex 31 -118.4 41.7
vertex 32.1 -122.1 36.6
vertex 25.8 -125.6 24.2
endloop
endfacet
facet normal -0.98 -0.11 -0.16
outer loop
vertex -32.8 -110.7 68
vertex -33.5 -109.3 71.4
vertex -33.3 -107.2 68.6
endloop
endfacet
facet normal -1 0.011 -0.063
outer loop
vertex -33.3 -107.2 68.6
vertex -33.5 -109.3 71.4
vertex -33.4 -106.6 70.3
endloop
endfacet
facet normal -0.71 0.65 -0.27
outer loop
vertex -33.3 -107.2 68.6
vertex -33.4 -106.6 70.3
vertex -33.4 -85.4 121
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -85.4 121
vertex -33.4 -106.6 70.3
vertex -33.4 -85.2 121.8
endloop
endfacet
facet normal -1 -0.02 -0.049
outer loop
vertex -33.3 -59.4 48.6
vertex -33.4 -58.6 50.3
vertex -33.4 -55.9 49.2
endloop
endfacet
facet normal -0.67 -0.68 0.28
outer loop
vertex -33.4 -58.6 50.3
vertex -33.3 -59.4 48.6
vertex -33.4 -37.6 101.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -85.4 121
vertex -33.4 -85.2 121.8
vertex -33.4 -37.6 101.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -37.6 101.2
vertex -33.4 -85.2 121.8
vertex -33.4 -37.2 101.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -58.6 50.3
vertex -33.4 -37.6 101.2
vertex -33.4 -37.2 101.9
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -33.4 -85.4 121
vertex -33.4 -37.6 101.2
vertex 27.6 -37.6 101.2
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -33.4 -85.4 121
vertex 27.6 -37.6 101.2
vertex 27.6 -85.4 121
endloop
endfacet
facet normal -0.005 -0.92 0.38
outer loop
vertex -33.4 -37.6 101.2
vertex -33.3 -59.4 48.6
vertex -16.7 -77.6 4.9
endloop
endfacet
facet normal 0.084 -0.91 0.39
outer loop
vertex -33.4 -37.6 101.2
vertex -16.7 -77.6 4.9
vertex -15.4 -78.3 3
endloop
endfacet
facet normal -0.0031 -0.92 0.38
outer loop
vertex -33.4 -37.6 101.2
vertex -15.4 -78.3 3
vertex -15.5 -51.4 68
endloop
endfacet
facet normal 0.0068 -0.92 0.39
outer loop
vertex -33.4 -37.6 101.2
vertex -15.5 -51.4 68
vertex -13.1 -49.2 73.2
endloop
endfacet
facet normal 0.0085 -0.92 0.38
outer loop
vertex -15.5 -51.4 68
vertex -15.4 -78.3 3
vertex -13.6 -52.5 65.3
endloop
endfacet
facet normal -0.0014 -0.92 0.38
outer loop
vertex -13.6 -52.5 65.3
vertex -15.4 -78.3 3
vertex -13.4 -78.8 1.8
endloop
endfacet
facet normal 0.019 -0.92 0.38
outer loop
vertex -13.6 -52.5 65.3
vertex -13.4 -78.8 1.8
vertex -12.1 -52.8 64.5
endloop
endfacet
facet normal -0.014 -0.92 0.38
outer loop
vertex -12.1 -52.8 64.5
vertex -13.4 -78.8 1.8
vertex -11.1 -79 1.4
endloop
endfacet
facet normal -0.0043 -0.92 0.38
outer loop
vertex -12.1 -52.8 64.5
vertex -11.1 -79 1.4
vertex -6.8 -52.7 64.8
endloop
endfacet
facet normal 0.0044 -0.92 0.39
outer loop
vertex -33.4 -37.6 101.2
vertex -13.1 -49.2 73.2
vertex -7.8 -49.3 72.9
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -6.8 -52.7 64.8
vertex -11.1 -79 1.4
vertex 18.3 -79 1.4
endloop
endfacet
facet normal -0.009 -0.92 0.38
outer loop
vertex -5.4 -50.7 69.7
vertex -6.8 -52.7 64.8
vertex 18.3 -79 1.4
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -5.4 -50.7 69.7
vertex 18.3 -79 1.4
vertex 19 -79 1.4
endloop
endfacet
facet normal 0.0029 -0.92 0.38
outer loop
vertex -5.4 -50.7 69.7
vertex 19 -79 1.4
vertex 21.9 -78.7 2.1
endloop
endfacet
facet normal 0.92 -0.067 0.4
outer loop
vertex -6 -50 71.2
vertex -5.4 -50.7 69.7
vertex 21.9 -78.7 2.1
endloop
endfacet
facet normal -0.002 -0.92 0.38
outer loop
vertex -6 -50 71.2
vertex 21.9 -78.7 2.1
vertex 22.7 -60.3 46.5
endloop
endfacet
facet normal -0.048 -0.94 0.34
outer loop
vertex -7.8 -49.3 72.9
vertex -6 -50 71.2
vertex 22.7 -60.3 46.5
endloop
endfacet
facet normal -0.012 -0.93 0.37
outer loop
vertex -33.4 -37.6 101.2
vertex -7.8 -49.3 72.9
vertex 22.7 -60.3 46.5
endloop
endfacet
facet normal -0.017 -0.92 0.38
outer loop
vertex 22.7 -60.3 46.5
vertex 21.9 -78.7 2.1
vertex 26.1 -77.7 4.7
endloop
endfacet
facet normal 0.00031 -0.92 0.38
outer loop
vertex -33.4 -37.6 101.2
vertex 22.7 -60.3 46.5
vertex 27.5 -59.8 47.7
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.4 -37.6 101.2
vertex 27.5 -59.8 47.7
vertex 27.6 -37.6 101.2
endloop
endfacet
facet normal 0.22 -0.9 0.37
outer loop
vertex 27.6 -37.6 101.2
vertex 27.5 -59.8 47.7
vertex 27.6 -59.9 47.4
endloop
endfacet
facet normal 0.019 -0.92 0.39
outer loop
vertex 22.7 -60.3 46.5
vertex 26.1 -77.7 4.7
vertex 30 -70.6 21.5
endloop
endfacet
facet normal -0.026 -0.92 0.39
outer loop
vertex 30 -70.6 21.5
vertex 26.1 -77.7 4.7
vertex 31 -70.5 21.8
endloop
endfacet
facet normal 0.48 -0.85 0.22
outer loop
vertex 31 -70.5 21.8
vertex 26.1 -77.7 4.7
vertex 32.1 -71.5 15.6
endloop
endfacet
facet normal 0 0.92 -0.39
outer loop
vertex -33.4 -55.9 49.2
vertex -30.9 -55.9 49.2
vertex -31.5 -59.1 41.6
endloop
endfacet
facet normal 0.0026 0.92 -0.38
outer loop
vertex -30.9 -33.3 103.7
vertex -21.9 -49 65.9
vertex -30.9 -55.9 49.2
endloop
endfacet
facet normal 0.0068 0.92 -0.38
outer loop
vertex -30.9 -33.3 103.7
vertex -19.8 -45.5 74.4
vertex -21.9 -49 65.9
endloop
endfacet
facet normal 0.016 0.92 -0.39
outer loop
vertex -30.9 -55.9 49.2
vertex -21.9 -49 65.9
vertex -31.5 -59.1 41.6
endloop
endfacet
facet normal 0.0056 0.92 -0.39
outer loop
vertex -21.9 -49 65.9
vertex -17.9 -51.7 59.5
vertex -31.5 -59.1 41.6
endloop
endfacet
facet normal 0.0021 0.92 -0.38
outer loop
vertex -17.9 -51.7 59.5
vertex -15.4 -75.7 1.7
vertex -31.5 -59.1 41.6
endloop
endfacet
facet normal -0.0033 0.92 -0.39
outer loop
vertex -30.9 -33.3 103.7
vertex -11.8 -43.8 78.4
vertex -19.8 -45.5 74.4
endloop
endfacet
facet normal -0.015 0.92 -0.38
outer loop
vertex -17.9 -51.7 59.5
vertex -10.1 -52.7 56.8
vertex -15.4 -75.7 1.7
endloop
endfacet
facet normal -0.016 0.92 -0.38
outer loop
vertex -10.1 -52.7 56.8
vertex -9.3 -76.3 0
vertex -15.4 -75.7 1.7
endloop
endfacet
facet normal 0.0036 0.92 -0.38
outer loop
vertex -30.9 -33.3 103.7
vertex -3 -44.7 76.3
vertex -11.8 -43.8 78.4
endloop
endfacet
facet normal 0.015 0.92 -0.38
outer loop
vertex -10.1 -52.7 56.8
vertex -2.8 -51.7 59.5
vertex -9.3 -76.3 0
endloop
endfacet
facet normal -0.02 0.92 -0.38
outer loop
vertex -2.8 -51.7 59.5
vertex 1.6 -48.4 67.3
vertex -9.3 -76.3 0
endloop
endfacet
facet normal 0.0016 0.92 -0.38
outer loop
vertex 1.6 -48.4 67.3
vertex 23.3 -75.9 1.1
vertex -9.3 -76.3 0
endloop
endfacet
facet normal -0.0052 0.92 -0.39
outer loop
vertex 1.6 -48.4 67.3
vertex 27.3 -74 5.6
vertex 23.3 -75.9 1.1
endloop
endfacet
facet normal 6.2e-05 0.92 -0.38
outer loop
vertex 1.6 -48.4 67.3
vertex 27.6 -33.3 103.7
vertex 27.3 -74 5.6
endloop
endfacet
facet normal -0.0028 0.92 -0.38
outer loop
vertex -3 -44.7 76.3
vertex 27.6 -33.3 103.7
vertex 1.6 -48.4 67.3
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -30.9 -33.3 103.7
vertex 27.6 -33.3 103.7
vertex -3 -44.7 76.3
endloop
endfacet
facet normal -0.98 0.2 -0.08
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -34.7 100.2
vertex 27.3 -74 5.6
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex 27.6 -34.7 100.2
vertex 28.1 -34.7 100.2
vertex 27.3 -74 5.6
endloop
endfacet
facet normal 0.97 0.24 -0.11
outer loop
vertex 28.1 -34.7 100.2
vertex 28.1 -35.6 98.2
vertex 27.3 -74 5.6
endloop
endfacet
facet normal 0.0053 0.92 -0.38
outer loop
vertex 28.1 -35.6 98.2
vertex 31 -67.8 20.6
vertex 27.3 -74 5.6
endloop
endfacet
facet normal 0.018 0.92 -0.38
outer loop
vertex 28.1 -35.6 98.2
vertex 31.6 -62.8 32.7
vertex 31 -67.8 20.6
endloop
endfacet
facet normal 0.038 0.92 -0.38
outer loop
vertex 28.1 -35.6 98.2
vertex 31.6 -35 100
vertex 31.6 -62.8 32.7
endloop
endfacet
facet normal 0.52 0.74 -0.43
outer loop
vertex 31 -67.8 20.6
vertex 32.1 -71.5 15.6
vertex 27.3 -74 5.6
endloop
endfacet
facet normal 0.0032 0.92 -0.38
outer loop
vertex 31.6 -62.8 32.7
vertex 34.9 -67.4 21.6
vertex 31 -67.8 20.6
endloop
endfacet
facet normal -0.97 0.015 -0.25
outer loop
vertex -33.4 -55.9 49.2
vertex -31.5 -59.1 41.6
vertex -33.3 -59.4 48.6
endloop
endfacet
facet normal -0.00028 -0.92 -0.38
outer loop
vertex -30.9 33.3 103.7
vertex -32.2 56.2 48.5
vertex -22.2 47.9 68.5
endloop
endfacet
facet normal -0.0072 -0.92 -0.38
outer loop
vertex -22.2 47.9 68.5
vertex -32.2 56.2 48.5
vertex -19.8 50.8 61.4
endloop
endfacet
facet normal -0.0072 -0.92 -0.38
outer loop
vertex -30.9 33.3 103.7
vertex -22.2 47.9 68.5
vertex -16.9 44.4 76.8
endloop
endfacet
facet normal -0.0024 -0.92 -0.38
outer loop
vertex -19.8 50.8 61.4
vertex -32.2 56.2 48.5
vertex -16.7 74.8 3.7
endloop
endfacet
facet normal 0.0058 -0.92 -0.38
outer loop
vertex -19.8 50.8 61.4
vertex -16.7 74.8 3.7
vertex -16.7 51.9 58.8
endloop
endfacet
facet normal 0.037 -0.92 -0.38
outer loop
vertex -16.7 51.9 58.8
vertex -16.7 74.8 3.7
vertex -15.4 75.6 1.9
endloop
endfacet
facet normal 0.016 -0.92 -0.38
outer loop
vertex -16.7 51.9 58.8
vertex -15.4 75.6 1.9
vertex -14.3 52.4 57.7
endloop
endfacet
facet normal 0.00049 -0.92 -0.38
outer loop
vertex -14.3 52.4 57.7
vertex -15.4 75.6 1.9
vertex -13.4 76.1 0.7
endloop
endfacet
facet normal -0.018 -0.92 -0.38
outer loop
vertex -14.3 52.4 57.7
vertex -13.4 76.1 0.7
vertex -11.7 52.6 57.1
endloop
endfacet
facet normal -0.027 -0.92 -0.38
outer loop
vertex -11.7 52.6 57.1
vertex -13.4 76.1 0.7
vertex -11.1 76.2 0.3
endloop
endfacet
facet normal 0.0054 -0.93 -0.38
outer loop
vertex -30.9 33.3 103.7
vertex -16.9 44.4 76.8
vertex -5.1 44.1 77.7
endloop
endfacet
facet normal 0.0045 -0.92 -0.38
outer loop
vertex -11.7 52.6 57.1
vertex -11.1 76.2 0.3
vertex -5.1 52.3 57.9
endloop
endfacet
facet normal -0.0035 -0.92 -0.38
outer loop
vertex -5.1 52.3 57.9
vertex -11.1 76.2 0.3
vertex 0.8 49.5 64.6
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex 0.8 49.5 64.6
vertex -11.1 76.2 0.3
vertex 18.3 76.2 0.3
endloop
endfacet
facet normal 0.021 -0.93 -0.38
outer loop
vertex 1 47.5 69.5
vertex 0.8 49.5 64.6
vertex 18.3 76.2 0.3
endloop
endfacet
facet normal 0.0076 -0.92 -0.38
outer loop
vertex 1 47.5 69.5
vertex 18.3 76.2 0.3
vertex 21.2 76.1 0.6
endloop
endfacet
facet normal 0.0014 -0.92 -0.38
outer loop
vertex 1 47.5 69.5
vertex 21.2 76.1 0.6
vertex 24.5 75.4 2.3
endloop
endfacet
facet normal -0.083 -0.91 -0.41
outer loop
vertex 0.2 46.5 71.9
vertex 1 47.5 69.5
vertex 24.5 75.4 2.3
endloop
endfacet
facet normal 0.01 -0.92 -0.38
outer loop
vertex 0.2 46.5 71.9
vertex 24.5 75.4 2.3
vertex 26.5 74.6 4.3
endloop
endfacet
facet normal -0.042 -0.92 -0.4
outer loop
vertex 0.2 46.5 71.9
vertex 26.5 74.6 4.3
vertex 27.3 74 5.6
endloop
endfacet
facet normal -0.00022 -0.92 -0.38
outer loop
vertex 0.2 46.5 71.9
vertex 27.3 74 5.6
vertex 28.1 33.3 103.7
endloop
endfacet
facet normal -0.00067 -0.92 -0.38
outer loop
vertex -5.1 44.1 77.7
vertex 0.2 46.5 71.9
vertex 28.1 33.3 103.7
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -30.9 33.3 103.7
vertex -5.1 44.1 77.7
vertex 28.1 33.3 103.7
endloop
endfacet
facet normal 0.35 -0.86 -0.36
outer loop
vertex 28.1 33.3 103.7
vertex 27.3 74 5.6
vertex 28.1 35.6 98.2
endloop
endfacet
facet normal 0.0053 -0.92 -0.38
outer loop
vertex 28.1 35.6 98.2
vertex 27.3 74 5.6
vertex 31 67.8 20.6
endloop
endfacet
facet normal 0.018 -0.92 -0.38
outer loop
vertex 28.1 35.6 98.2
vertex 31 67.8 20.6
vertex 31.6 62.8 32.7
endloop
endfacet
facet normal 0.065 -0.92 -0.38
outer loop
vertex 28.1 35.6 98.2
vertex 31.6 62.8 32.7
vertex 31.6 34.9 100.5
endloop
endfacet
facet normal 0.52 -0.74 -0.43
outer loop
vertex 31 67.8 20.6
vertex 27.3 74 5.6
vertex 32.1 71.5 15.6
endloop
endfacet
facet normal 0.0032 -0.92 -0.38
outer loop
vertex 31.6 62.8 32.7
vertex 31 67.8 20.6
vertex 34.9 67.4 21.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 37.2 101.9
vertex -33.4 37.6 101.2
vertex -33.4 58.6 50.3
endloop
endfacet
facet normal -0.67 0.68 0.28
outer loop
vertex -33.4 58.6 50.3
vertex -33.4 37.6 101.2
vertex -33.3 59.4 48.6
endloop
endfacet
facet normal -1 0.051 -0.035
outer loop
vertex -33.5 55.9 49.2
vertex -33.4 58.6 50.3
vertex -33.3 59.4 48.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 37.6 101.2
vertex -33.4 37.2 101.9
vertex -33.4 85.2 121.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 37.6 101.2
vertex -33.4 85.2 121.8
vertex -33.4 85.4 121
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 85.4 121
vertex -33.4 85.2 121.8
vertex -33.4 106.6 70.3
endloop
endfacet
facet normal -0.71 -0.65 -0.27
outer loop
vertex -33.4 85.4 121
vertex -33.4 106.6 70.3
vertex -33.3 107.2 68.6
endloop
endfacet
facet normal -1 0.021 -0.051
outer loop
vertex -33.3 107.2 68.6
vertex -33.4 106.6 70.3
vertex -33.4 109.3 71.4
endloop
endfacet
facet normal -0.005 0.92 0.38
outer loop
vertex -33.4 37.6 101.2
vertex -16.7 77.6 4.9
vertex -33.3 59.4 48.6
endloop
endfacet
facet normal 0.084 0.91 0.39
outer loop
vertex -33.4 37.6 101.2
vertex -15.4 78.3 3
vertex -16.7 77.6 4.9
endloop
endfacet
facet normal -0.0031 0.92 0.38
outer loop
vertex -33.4 37.6 101.2
vertex -15.5 51.4 68
vertex -15.4 78.3 3
endloop
endfacet
facet normal 0.0068 0.92 0.39
outer loop
vertex -33.4 37.6 101.2
vertex -13.1 49.2 73.2
vertex -15.5 51.4 68
endloop
endfacet
facet normal 0.0085 0.92 0.38
outer loop
vertex -15.5 51.4 68
vertex -13.6 52.5 65.3
vertex -15.4 78.3 3
endloop
endfacet
facet normal -0.0014 0.92 0.38
outer loop
vertex -13.6 52.5 65.3
vertex -13.4 78.8 1.8
vertex -15.4 78.3 3
endloop
endfacet
facet normal 0.019 0.92 0.38
outer loop
vertex -13.6 52.5 65.3
vertex -12.1 52.8 64.5
vertex -13.4 78.8 1.8
endloop
endfacet
facet normal -0.014 0.92 0.38
outer loop
vertex -12.1 52.8 64.5
vertex -11.1 79 1.4
vertex -13.4 78.8 1.8
endloop
endfacet
facet normal -0.0043 0.92 0.38
outer loop
vertex -12.1 52.8 64.5
vertex -6.8 52.7 64.8
vertex -11.1 79 1.4
endloop
endfacet
facet normal 0.0044 0.92 0.39
outer loop
vertex -33.4 37.6 101.2
vertex -7.8 49.3 72.9
vertex -13.1 49.2 73.2
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -6.8 52.7 64.8
vertex 18.3 79 1.4
vertex -11.1 79 1.4
endloop
endfacet
facet normal -0.009 0.92 0.38
outer loop
vertex -5.4 50.7 69.7
vertex 18.3 79 1.4
vertex -6.8 52.7 64.8
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -5.4 50.7 69.7
vertex 19 79 1.4
vertex 18.3 79 1.4
endloop
endfacet
facet normal 0.0029 0.92 0.38
outer loop
vertex -5.4 50.7 69.7
vertex 21.9 78.7 2.1
vertex 19 79 1.4
endloop
endfacet
facet normal 0.92 0.067 0.4
outer loop
vertex -6 50 71.2
vertex 21.9 78.7 2.1
vertex -5.4 50.7 69.7
endloop
endfacet
facet normal -0.002 0.92 0.38
outer loop
vertex -6 50 71.2
vertex 22.7 60.3 46.5
vertex 21.9 78.7 2.1
endloop
endfacet
facet normal -0.048 0.94 0.34
outer loop
vertex -7.8 49.3 72.9
vertex 22.7 60.3 46.5
vertex -6 50 71.2
endloop
endfacet
facet normal -0.012 0.93 0.37
outer loop
vertex -33.4 37.6 101.2
vertex 22.7 60.3 46.5
vertex -7.8 49.3 72.9
endloop
endfacet
facet normal -0.012 0.92 0.38
outer loop
vertex 22.7 60.3 46.5
vertex 25.9 77.8 4.4
vertex 21.9 78.7 2.1
endloop
endfacet
facet normal 0.00031 0.92 0.38
outer loop
vertex -33.4 37.6 101.2
vertex 27.5 59.8 47.7
vertex 22.7 60.3 46.5
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 37.6 101.2
vertex 27.6 37.6 101.2
vertex 27.5 59.8 47.7
endloop
endfacet
facet normal 0.22 0.9 0.37
outer loop
vertex 27.6 37.6 101.2
vertex 27.6 59.9 47.4
vertex 27.5 59.8 47.7
endloop
endfacet
facet normal 0.016 0.92 0.38
outer loop
vertex 22.7 60.3 46.5
vertex 30 70.6 21.5
vertex 25.9 77.8 4.4
endloop
endfacet
facet normal -0.026 0.92 0.39
outer loop
vertex 30 70.6 21.5
vertex 31 70.5 21.8
vertex 25.9 77.8 4.4
endloop
endfacet
facet normal 0.47 0.85 0.22
outer loop
vertex 31 70.5 21.8
vertex 32.1 71.5 15.6
vertex 25.9 77.8 4.4
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 27.6 37.6 101.2
vertex -33.4 37.6 101.2
vertex -33.4 85.4 121
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 27.6 37.6 101.2
vertex -33.4 85.4 121
vertex 27.6 85.4 121
endloop
endfacet
facet normal -0.45 -0.13 -0.89
outer loop
vertex -32.2 56.2 48.5
vertex -33.5 55.9 49.2
vertex -33.3 59.4 48.6
endloop
endfacet
facet normal -0.0036 -0.92 -0.38
outer loop
vertex -33.4 85.4 121
vertex -33.3 107.2 68.6
vertex -16.7 125.4 24.7
endloop
endfacet
facet normal 0.049 -0.93 -0.38
outer loop
vertex -33.4 85.4 121
vertex -16.7 125.4 24.7
vertex -15.4 126.2 22.9
endloop
endfacet
facet normal -6.9e-05 -0.92 -0.38
outer loop
vertex -33.4 85.4 121
vertex -15.4 126.2 22.9
vertex -15.3 98.5 89.5
endloop
endfacet
facet normal 1 -0.069 -0.03
outer loop
vertex -15.3 98.5 89.5
vertex -15.4 126.2 22.9
vertex -15.3 99.2 87.9
endloop
endfacet
facet normal -0.22 -0.9 -0.37
outer loop
vertex -15.3 99.2 87.9
vertex -15.4 126.2 22.9
vertex -15.1 119.9 37.9
endloop
endfacet
facet normal -0.00062 -0.92 -0.38
outer loop
vertex -33.4 85.4 121
vertex -15.3 98.5 89.5
vertex -13.1 97 93.1
endloop
endfacet
facet normal -0.033 -0.92 -0.38
outer loop
vertex -15.3 99.2 87.9
vertex -15.1 119.9 37.9
vertex -14.7 99.8 86.4
endloop
endfacet
facet normal 0.13 -0.92 -0.38
outer loop
vertex -14.7 99.8 86.4
vertex -15.1 119.9 37.9
vertex -14.7 119.5 39
endloop
endfacet
facet normal 0.036 -0.92 -0.39
outer loop
vertex -15.1 119.9 37.9
vertex -15.4 126.2 22.9
vertex -13.2 120.9 35.7
endloop
endfacet
facet normal -0.034 -0.92 -0.38
outer loop
vertex -14.7 99.8 86.4
vertex -14.7 119.5 39
vertex -13.6 100.3 85.1
endloop
endfacet
facet normal -0.0072 -0.92 -0.38
outer loop
vertex -13.6 100.3 85.1
vertex -14.7 119.5 39
vertex -13.6 119.2 39.7
endloop
endfacet
facet normal 0.0013 -0.92 -0.38
outer loop
vertex -13.2 120.9 35.7
vertex -15.4 126.2 22.9
vertex -13.4 126.7 21.7
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -13.6 100.3 85.1
vertex -13.6 119.2 39.7
vertex -12.3 119.2 39.7
endloop
endfacet
facet normal 0.042 -0.92 -0.38
outer loop
vertex -13.6 100.3 85.1
vertex -12.3 119.2 39.7
vertex -12.1 100.7 84.3
endloop
endfacet
facet normal 0.0089 -0.92 -0.38
outer loop
vertex -12.1 100.7 84.3
vertex -12.3 119.2 39.7
vertex -11.3 119.5 39
endloop
endfacet
facet normal -0.026 -0.92 -0.38
outer loop
vertex -13.2 120.9 35.7
vertex -13.4 126.7 21.7
vertex -11.1 126.8 21.3
endloop
endfacet
facet normal -0.14 -0.91 -0.38
outer loop
vertex -12.1 100.7 84.3
vertex -11.3 119.5 39
vertex -10.9 119.9 37.9
endloop
endfacet
facet normal -0.035 -0.92 -0.38
outer loop
vertex -13.2 120.9 35.7
vertex -11.1 126.8 21.3
vertex -10.9 119.9 37.9
endloop
endfacet
facet normal -0.013 -0.92 -0.38
outer loop
vertex -12.1 100.7 84.3
vertex -10.9 119.9 37.9
vertex -10.4 100.8 84
endloop
endfacet
facet normal 0.014 -0.93 -0.38
outer loop
vertex -33.4 85.4 121
vertex -13.1 97 93.1
vertex -7.8 97.2 92.8
endloop
endfacet
facet normal 0.012 -0.92 -0.38
outer loop
vertex -10.4 100.8 84
vertex -10.9 119.9 37.9
vertex -8.6 100.7 84.3
endloop
endfacet
facet normal 0.046 -0.92 -0.38
outer loop
vertex -10.9 119.9 37.9
vertex -11.1 126.8 21.3
vertex -8.6 100.7 84.3
endloop
endfacet
facet normal -0.024 -0.92 -0.38
outer loop
vertex -8.6 100.7 84.3
vertex -11.1 126.8 21.3
vertex -5.8 99.8 86.3
endloop
endfacet
facet normal 0.0029 -0.92 -0.38
outer loop
vertex -5.8 99.8 86.3
vertex -11.1 126.8 21.3
vertex -0.6 120.1 37.5
endloop
endfacet
facet normal 0.039 -0.92 -0.38
outer loop
vertex -5.4 98.5 89.5
vertex -5.8 99.8 86.3
vertex -0.6 120.1 37.5
endloop
endfacet
facet normal -0.0035 -0.92 -0.38
outer loop
vertex -5.4 98.5 89.5
vertex -0.6 120.1 37.5
vertex 0.3 118.6 41.1
endloop
endfacet
facet normal 0.02 -0.92 -0.39
outer loop
vertex -0.6 120.1 37.5
vertex -11.1 126.8 21.3
vertex 0.2 121.1 35.2
endloop
endfacet
facet normal -0.012 -0.93 -0.37
outer loop
vertex 0.2 121.1 35.2
vertex -11.1 126.8 21.3
vertex 4.8 122 32.8
endloop
endfacet
facet normal 0.011 -0.92 -0.38
outer loop
vertex -5.4 98.5 89.5
vertex 0.3 118.6 41.1
vertex 6.9 118.1 42.5
endloop
endfacet
facet normal -0.021 -0.92 -0.39
outer loop
vertex -5.4 98.5 89.5
vertex 6.9 118.1 42.5
vertex 9.9 120.4 36.9
endloop
endfacet
facet normal 0.0098 -0.93 -0.37
outer loop
vertex 9.9 120.4 36.9
vertex 4.8 122 32.8
vertex 22.1 126.7 21.6
endloop
endfacet
facet normal 0.00071 -0.92 -0.39
outer loop
vertex 4.8 122 32.8
vertex -11.1 126.8 21.3
vertex 22.1 126.7 21.6
endloop
endfacet
facet normal -0.0083 -0.92 -0.39
outer loop
vertex -5.4 98.5 89.5
vertex 9.9 120.4 36.9
vertex 22.1 126.7 21.6
endloop
endfacet
facet normal -0.0064 -0.92 -0.39
outer loop
vertex -5.4 98.5 89.5
vertex 22.1 126.7 21.6
vertex 19.9 119.9 37.9
endloop
endfacet
facet normal 0.15 -0.94 -0.31
outer loop
vertex -6 97.9 91
vertex -5.4 98.5 89.5
vertex 19.9 119.9 37.9
endloop
endfacet
facet normal 0.0022 -0.92 -0.38
outer loop
vertex -6 97.9 91
vertex 19.9 119.9 37.9
vertex 20.9 119.2 39.6
endloop
endfacet
facet normal 0.047 -0.92 -0.38
outer loop
vertex 19.9 119.9 37.9
vertex 22.1 126.7 21.6
vertex 21.8 120.9 35.7
endloop
endfacet
facet normal 0.017 -0.93 -0.38
outer loop
vertex -6 97.9 91
vertex 20.9 119.2 39.6
vertex 24 119.5 39
endloop
endfacet
facet normal -0.0012 -0.92 -0.38
outer loop
vertex -6 97.9 91
vertex 24 119.5 39
vertex 22.7 108.1 66.4
endloop
endfacet
facet normal 0.15 -0.96 -0.23
outer loop
vertex -7.8 97.2 92.8
vertex -6 97.9 91
vertex 22.7 108.1 66.4
endloop
endfacet
facet normal -0.021 -0.92 -0.4
outer loop
vertex -33.4 85.4 121
vertex -7.8 97.2 92.8
vertex 22.7 108.1 66.4
endloop
endfacet
facet normal -0.017 -0.92 -0.38
outer loop
vertex 21.8 120.9 35.7
vertex 22.1 126.7 21.6
vertex 24 119.5 39
endloop
endfacet
facet normal 0.0031 -0.92 -0.38
outer loop
vertex 24 119.5 39
vertex 22.1 126.7 21.6
vertex 26.7 125.1 25.5
endloop
endfacet
facet normal -0.0075 -0.92 -0.38
outer loop
vertex 22.7 108.1 66.4
vertex 24 119.5 39
vertex 26.7 125.1 25.5
endloop
endfacet
facet normal -0.00017 -0.92 -0.38
outer loop
vertex -33.4 85.4 121
vertex 22.7 108.1 66.4
vertex 27.5 107.6 67.6
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -33.4 85.4 121
vertex 27.5 107.6 67.6
vertex 27.6 85.4 121
endloop
endfacet
facet normal 0.3 -0.88 -0.37
outer loop
vertex 27.6 85.4 121
vertex 27.5 107.6 67.6
vertex 27.6 107.8 67.2
endloop
endfacet
facet normal 0.0017 -0.92 -0.38
outer loop
vertex 22.7 108.1 66.4
vertex 26.7 125.1 25.5
vertex 30 118.5 41.4
endloop
endfacet
facet normal 0.024 -0.92 -0.39
outer loop
vertex 30 118.5 41.4
vertex 26.7 125.1 25.5
vertex 31 118.4 41.7
endloop
endfacet
facet normal 0.49 -0.75 -0.44
outer loop
vertex 31 118.4 41.7
vertex 26.7 125.1 25.5
vertex 32.1 122.1 36.6
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 109.3 71.4
vertex -30.9 109.3 71.4
vertex -31.5 112.5 63.7
endloop
endfacet
facet normal 0.0035 0.92 0.38
outer loop
vertex -30.9 86.7 125.9
vertex -21.5 103.5 85.3
vertex -30.9 109.3 71.4
endloop
endfacet
facet normal 0.014 0.92 0.39
outer loop
vertex -30.9 86.7 125.9
vertex -19.8 98.8 96.5
vertex -21.5 103.5 85.3
endloop
endfacet
facet normal 0.0026 0.92 0.38
outer loop
vertex -30.9 109.3 71.4
vertex -21.5 103.5 85.3
vertex -31.5 112.5 63.7
endloop
endfacet
facet normal 0.0014 0.92 0.38
outer loop
vertex -21.5 103.5 85.3
vertex -16 128.7 24.7
vertex -31.5 112.5 63.7
endloop
endfacet
facet normal -0.01 0.92 0.38
outer loop
vertex -21.5 103.5 85.3
vertex -15.5 105.6 80.4
vertex -16 128.7 24.7
endloop
endfacet
facet normal 0.013 0.92 0.38
outer loop
vertex -15.5 105.6 80.4
vertex -14.9 122.3 40.1
vertex -16 128.7 24.7
endloop
endfacet
facet normal 0.027 0.92 0.38
outer loop
vertex -14.9 122.3 40.1
vertex -12.7 123.6 36.8
vertex -16 128.7 24.7
endloop
endfacet
facet normal -0.0085 0.93 0.38
outer loop
vertex -30.9 86.7 125.9
vertex -11.8 97.2 100.6
vertex -19.8 98.8 96.5
endloop
endfacet
facet normal 0.018 0.92 0.38
outer loop
vertex -12.7 123.6 36.8
vertex -13.4 129.4 22.9
vertex -16 128.7 24.7
endloop
endfacet
facet normal 0.024 0.92 0.38
outer loop
vertex -15.5 105.6 80.4
vertex -11.8 106 79.2
vertex -14.9 122.3 40.1
endloop
endfacet
facet normal 0.019 0.92 0.38
outer loop
vertex -11.8 106 79.2
vertex -11.2 122.1 40.4
vertex -14.9 122.3 40.1
endloop
endfacet
facet normal 0.0034 0.92 0.38
outer loop
vertex -12.7 123.6 36.8
vertex -11.1 129.6 22.4
vertex -13.4 129.4 22.9
endloop
endfacet
facet normal -3.6e-16 0.92 0.38
outer loop
vertex -12.7 123.6 36.8
vertex -11.2 122.1 40.4
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal -0.0055 0.92 0.38
outer loop
vertex -11.8 106 79.2
vertex -7.7 105.9 79.5
vertex -11.2 122.1 40.4
endloop
endfacet
facet normal -0.023 0.92 0.38
outer loop
vertex -11.2 122.1 40.4
vertex -7.7 105.9 79.5
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal 0.0017 0.92 0.38
outer loop
vertex -30.9 86.7 125.9
vertex -3 98.1 98.4
vertex -11.8 97.2 100.6
endloop
endfacet
facet normal 0.0048 0.92 0.38
outer loop
vertex -7.7 105.9 79.5
vertex -4 105.3 80.9
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal -0.029 0.92 0.39
outer loop
vertex -4 105.3 80.9
vertex -1.1 104.3 83.5
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal -0.0058 0.92 0.38
outer loop
vertex -1.1 104.3 83.5
vertex -0.6 122.9 38.7
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal 0.31 0.88 0.37
outer loop
vertex -1.1 104.3 83.5
vertex -0.4 122.2 40.2
vertex -0.6 122.9 38.7
endloop
endfacet
facet normal 0.0095 0.93 0.37
outer loop
vertex -0.6 122.9 38.7
vertex 0.9 124.3 35.2
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal 0.022 0.92 0.38
outer loop
vertex -1.1 104.3 83.5
vertex 0.2 103.4 85.6
vertex -0.4 122.2 40.2
endloop
endfacet
facet normal 0.032 0.92 0.38
outer loop
vertex 0.2 103.4 85.6
vertex 0.2 121.6 41.6
vertex -0.4 122.2 40.2
endloop
endfacet
facet normal -0.39 0.85 0.35
outer loop
vertex 0.2 103.4 85.6
vertex 1.2 102.5 88.9
vertex 0.2 121.6 41.6
endloop
endfacet
facet normal -0.0024 0.93 0.37
outer loop
vertex 1.2 102.5 88.9
vertex 3.9 120.6 44.1
vertex 0.2 121.6 41.6
endloop
endfacet
facet normal -0.0022 0.92 0.38
outer loop
vertex 0.9 124.3 35.2
vertex 7.8 124.4 35
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal -0.011 0.93 0.37
outer loop
vertex 1.2 102.5 88.9
vertex 9.7 122 40.8
vertex 3.9 120.6 44.1
endloop
endfacet
facet normal 0.00087 0.92 0.38
outer loop
vertex 9.7 122 40.8
vertex 18.3 129.6 22.4
vertex 7.8 124.4 35
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex 7.8 124.4 35
vertex 18.3 129.6 22.4
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal -0.024 0.93 0.37
outer loop
vertex 1.2 102.5 88.9
vertex 18.3 129.6 22.4
vertex 9.7 122 40.8
endloop
endfacet
facet normal 0.6 0.67 0.43
outer loop
vertex 0.7 100.4 92.9
vertex 18.3 129.6 22.4
vertex 1.2 102.5 88.9
endloop
endfacet
facet normal -0.0056 0.92 0.38
outer loop
vertex 0.7 100.4 92.9
vertex 23.3 129.3 23.2
vertex 18.3 129.6 22.4
endloop
endfacet
facet normal 0.015 0.92 0.39
outer loop
vertex 0.7 100.4 92.9
vertex 19.8 123.1 38.1
vertex 23.3 129.3 23.2
endloop
endfacet
facet normal -0.00038 0.92 0.38
outer loop
vertex 0.7 100.4 92.9
vertex 21.9 121.9 41
vertex 19.8 123.1 38.1
endloop
endfacet
facet normal -0.0016 0.92 0.38
outer loop
vertex 19.8 123.1 38.1
vertex 24.4 122.9 38.6
vertex 23.3 129.3 23.2
endloop
endfacet
facet normal -0.0035 0.92 0.38
outer loop
vertex 0.7 100.4 92.9
vertex 24.4 122.9 38.6
vertex 21.9 121.9 41
endloop
endfacet
facet normal 0.0075 0.92 0.38
outer loop
vertex 24.4 122.9 38.6
vertex 27.3 127.4 27.7
vertex 23.3 129.3 23.2
endloop
endfacet
facet normal 0.0054 0.92 0.38
outer loop
vertex 24.4 122.9 38.6
vertex 28.1 86.7 125.9
vertex 27.3 127.4 27.7
endloop
endfacet
facet normal 0.00057 0.92 0.38
outer loop
vertex 0.7 100.4 92.9
vertex 28.1 86.7 125.9
vertex 24.4 122.9 38.6
endloop
endfacet
facet normal -0.0019 0.92 0.38
outer loop
vertex -3 98.1 98.4
vertex 28.1 86.7 125.9
vertex 0.7 100.4 92.9
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -30.9 86.7 125.9
vertex 28.1 86.7 125.9
vertex -3 98.1 98.4
endloop
endfacet
facet normal 0.39 0.85 0.35
outer loop
vertex 28.1 86.7 125.9
vertex 28.1 89 120.3
vertex 27.3 127.4 27.7
endloop
endfacet
facet normal -0.016 0.92 0.38
outer loop
vertex 28.1 89 120.3
vertex 31 121.2 42.8
vertex 27.3 127.4 27.7
endloop
endfacet
facet normal 0.1 0.92 0.38
outer loop
vertex 28.1 89 120.3
vertex 31.6 116.1 54.8
vertex 31 121.2 42.8
endloop
endfacet
facet normal 0.24 0.89 0.38
outer loop
vertex 28.1 89 120.3
vertex 31.6 86.6 123.7
vertex 31.6 116.1 54.8
endloop
endfacet
facet normal 0.52 0.83 0.21
outer loop
vertex 31 121.2 42.8
vertex 32.1 122.1 36.6
vertex 27.3 127.4 27.7
endloop
endfacet
facet normal -0.006 0.92 0.39
outer loop
vertex 31.6 116.1 54.8
vertex 34.9 120.8 43.8
vertex 31 121.2 42.8
endloop
endfacet
facet normal -0.97 0.18 -0.17
outer loop
vertex -33.4 109.3 71.4
vertex -31.5 112.5 63.7
vertex -33.3 107.2 68.6
endloop
endfacet
facet normal -0.94 -0.079 -0.32
outer loop
vertex -32.8 -110.7 68
vertex -33.3 -107.2 68.6
vertex -16.7 -125.4 24.7
endloop
endfacet
facet normal -0.94 -0.23 -0.27
outer loop
vertex -32.8 -110.7 68
vertex -16.7 -125.4 24.7
vertex -15.5 -129.1 23.7
endloop
endfacet
facet normal -0.94 -0.25 -0.25
outer loop
vertex -33.3 -59.4 48.6
vertex -31.5 -59.1 41.6
vertex -16.7 -77.6 4.9
endloop
endfacet
facet normal -0.86 -0.28 -0.42
outer loop
vertex -16.7 74.8 3.7
vertex -32.2 56.2 48.5
vertex -33.3 59.4 48.6
endloop
endfacet
facet normal -0.94 0.13 -0.3
outer loop
vertex -16.7 74.8 3.7
vertex -33.3 59.4 48.6
vertex -16.7 77.6 4.9
endloop
endfacet
facet normal -0.93 -0.015 -0.36
outer loop
vertex -16.7 125.4 24.7
vertex -33.3 107.2 68.6
vertex -31.5 112.5 63.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -109.3 71.4
vertex -30.9 -86.8 125.9
vertex -30.9 -114.9 74.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -49.8 47.4
vertex -30.9 -48.3 49.3
vertex -30.9 -55.9 49.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -48.3 49.3
vertex -30.9 -33.4 85.2
vertex -30.9 -55.9 49.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.4 85.2
vertex -30.9 48.3 49.3
vertex -30.9 50.1 47.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 26.8 101
vertex -30.9 48.3 49.3
vertex -30.9 33.4 85.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -86.8 125.9
vertex -30.9 -93.1 128.6
vertex -30.9 -114.9 74.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -86.8 125.9
vertex -30.9 -83.9 124.7
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -83.9 124.7
vertex -30.9 -36.4 103.9
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -84.3 123.8
vertex -30.9 -36.4 103.9
vertex -30.9 -83.9 124.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.4 103.9
vertex -30.9 -36.1 104.9
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.9
vertex -30.9 -36 120
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36 120
vertex -30.9 -36 138.2
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.9
vertex -30.9 -35.9 119.2
vertex -30.9 -36 120
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36 138.2
vertex -30.9 -35.9 139.1
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.9
vertex -30.9 -35 117.8
vertex -30.9 -35.9 119.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -35.9 139.1
vertex -30.9 -35 140.4
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.9
vertex -30.9 -33.5 117.2
vertex -30.9 -35 117.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -35 140.4
vertex -30.9 -33.5 141.1
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.5 141.1
vertex -30.9 -33.4 166.6
vertex -30.9 -87 130.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -33.3 103.7
vertex -30.9 -55.9 49.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.9
vertex -30.9 -33.3 103.7
vertex -30.9 -33.5 117.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.3 103.7
vertex -30.9 -33.1 117.1
vertex -30.9 -33.5 117.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -33.1 117.1
vertex -30.9 -33.3 103.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.5 141.1
vertex -30.9 -33.1 141.1
vertex -30.9 -33.4 166.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.1 141.1
vertex -30.9 -33.1 167
vertex -30.9 -33.4 166.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -32.9 117.1
vertex -30.9 -33.1 117.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.1 141.1
vertex -30.9 -32.9 141.1
vertex -30.9 -33.1 167
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -32.9 141.1
vertex -30.9 -32.7 167.5
vertex -30.9 -33.1 167
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -31.7 117.4
vertex -30.9 -32.9 117.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -32.9 141.1
vertex -30.9 -31.7 140.9
vertex -30.9 -32.7 167.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -30.5 118.5
vertex -30.9 -31.7 117.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -31.7 140.9
vertex -30.9 -30.5 139.8
vertex -30.9 -32.7 167.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -30 120
vertex -30.9 -30.5 118.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -30.5 139.8
vertex -30.9 -30 138.2
vertex -30.9 -32.7 167.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -30 120
vertex -30.9 -29.8 102.3
vertex -30.9 -30 138.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -29.8 102.3
vertex -30.9 -30 120
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 85.2
vertex -30.9 -26.8 101
vertex -30.9 -29.8 102.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -29.8 102.3
vertex -30.9 -24.1 106.8
vertex -30.9 -30 138.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -30 138.2
vertex -30.9 -24.1 106.8
vertex -30.9 -32.7 167.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -24.1 106.8
vertex -30.9 -11.3 100.1
vertex -30.9 -32.7 167.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -11.3 100.1
vertex -30.9 6.4 215.4
vertex -30.9 -32.7 167.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -48.3 49.3
vertex -30.9 -26.8 101
vertex -30.9 -33.4 85.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -11.3 100.1
vertex -30.9 10.2 100.1
vertex -30.9 6.4 215.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 10.2 100.1
vertex -30.9 14.5 179.5
vertex -30.9 6.4 215.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 14.5 179.5
vertex -30.9 17.5 193.6
vertex -30.9 6.4 215.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 17.5 193.6
vertex -30.9 20.8 223.2
vertex -30.9 6.4 215.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 10.2 100.1
vertex -30.9 21.1 168.8
vertex -30.9 14.5 179.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 10.2 100.1
vertex -30.9 28.6 109.9
vertex -30.9 21.1 168.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 17.5 193.6
vertex -30.9 29.1 202.2
vertex -30.9 20.8 223.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 28.6 109.9
vertex -30.9 26.7 165.4
vertex -30.9 21.1 168.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 28.6 109.9
vertex -30.9 29.9 106.6
vertex -30.9 26.7 165.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 106.6
vertex -30.9 30 120
vertex -30.9 26.7 165.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30 120
vertex -30.9 30 138.2
vertex -30.9 26.7 165.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 106.6
vertex -30.9 30.1 119.2
vertex -30.9 30 120
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30 138.2
vertex -30.9 30.1 139.1
vertex -30.9 26.7 165.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.1 202.2
vertex -30.9 36.1 225.4
vertex -30.9 20.8 223.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30.1 139.1
vertex -30.9 30.7 164.3
vertex -30.9 26.7 165.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 106.6
vertex -30.9 31 117.8
vertex -30.9 30.1 119.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30.1 139.1
vertex -30.9 31 140.4
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 106.6
vertex -30.9 31.4 102.9
vertex -30.9 31 117.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.9
vertex -30.9 32.5 117.2
vertex -30.9 31 117.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31 140.4
vertex -30.9 32.5 141.1
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.9
vertex -30.9 32.9 117.1
vertex -30.9 32.5 117.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 32.5 141.1
vertex -30.9 32.9 141.1
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.9
vertex -30.9 33.1 117.1
vertex -30.9 32.9 117.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 32.9 141.1
vertex -30.9 33.1 141.1
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.9
vertex -30.9 33.3 103.7
vertex -30.9 33.1 117.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.9
vertex -30.9 33.4 85.2
vertex -30.9 33.3 103.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 26.8 101
vertex -30.9 33.4 85.2
vertex -30.9 31.4 102.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103.7
vertex -30.9 34.3 117.4
vertex -30.9 33.1 117.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.1 141.1
vertex -30.9 34.3 140.9
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 34.3 140.9
vertex -30.9 34.8 164.1
vertex -30.9 30.7 164.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103.7
vertex -30.9 35.5 118.5
vertex -30.9 34.3 117.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 34.3 140.9
vertex -30.9 35.5 139.8
vertex -30.9 34.8 164.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103.7
vertex -30.9 36 120
vertex -30.9 35.5 118.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 35.5 139.8
vertex -30.9 36 138.2
vertex -30.9 34.8 164.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36 120
vertex -30.9 36.1 104.9
vertex -30.9 36 138.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103.7
vertex -30.9 36.1 104.9
vertex -30.9 36 120
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.1 104.9
vertex -30.9 36.4 103.9
vertex -30.9 36 138.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 88.6 126.7
vertex -30.9 109.3 71.4
vertex -30.9 114.9 74.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 86.7 125.9
vertex -30.9 109.3 71.4
vertex -30.9 88.6 126.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.9
vertex -30.9 40.5 165.2
vertex -30.9 36 138.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36 138.2
vertex -30.9 40.5 165.2
vertex -30.9 34.8 164.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.1 202.2
vertex -30.9 45.3 199
vertex -30.9 36.1 225.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.4 85.2
vertex -30.9 50.1 47.3
vertex -30.9 33.3 103.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.9
vertex -30.9 50.2 172.5
vertex -30.9 40.5 165.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 45.3 199
vertex -30.9 51.5 221.3
vertex -30.9 36.1 225.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 45.3 199
vertex -30.9 52.8 186.8
vertex -30.9 51.5 221.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 52.8 186.8
vertex -30.9 64.2 212.5
vertex -30.9 51.5 221.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 50.2 172.5
vertex -30.9 64.2 212.5
vertex -30.9 52.8 186.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.9
vertex -30.9 64.2 212.5
vertex -30.9 50.2 172.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.9
vertex -30.9 70.7 162.9
vertex -30.9 64.2 212.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 70.7 162.9
vertex -30.9 74 196.4
vertex -30.9 64.2 212.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 70.7 162.9
vertex -30.9 75.7 177.6
vertex -30.9 74 196.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.9
vertex -30.9 83.9 124.7
vertex -30.9 70.7 162.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.9
vertex -30.9 84.3 123.8
vertex -30.9 83.9 124.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 83.9 124.7
vertex -30.9 86.7 125.9
vertex -30.9 70.7 162.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 86.7 125.9
vertex -30.9 88.6 126.7
vertex -30.9 70.7 162.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 88.6 126.7
vertex -30.9 114.9 74.2
vertex -30.9 93.1 128.6
endloop
endfacet
facet normal 0.98 0.2 0.059
outer loop
vertex -32.2 56.2 48.5
vertex -30.9 33.3 103.7
vertex -30.9 50.1 47.3
endloop
endfacet
facet normal 0.0073 0.38 0.92
outer loop
vertex -30.9 -86.8 125.9
vertex 28.1 -84.3 124.4
vertex -30.9 -83.9 124.7
endloop
endfacet
facet normal -0.0009 0.53 0.85
outer loop
vertex -30.9 -86.8 125.9
vertex 28.1 -86.7 125.9
vertex 28.1 -84.3 124.4
endloop
endfacet
facet normal 0 0.38 0.92
outer loop
vertex -30.9 -84.3 123.8
vertex 27.6 -36.4 103.9
vertex -30.9 -36.4 103.9
endloop
endfacet
facet normal 0 0.38 0.92
outer loop
vertex -30.9 -84.3 123.8
vertex 27.6 -84.3 123.8
vertex 27.6 -36.4 103.9
endloop
endfacet
facet normal -0.00017 0.91 -0.41
outer loop
vertex -30.9 -83.9 124.7
vertex 27.6 -84.2 124
vertex -30.9 -84.3 123.8
endloop
endfacet
facet normal 0 0.89 -0.45
outer loop
vertex 27.6 -84.2 124
vertex 27.6 -84.3 123.8
vertex -30.9 -84.3 123.8
endloop
endfacet
facet normal 0.0078 0.97 0.23
outer loop
vertex -30.9 -83.9 124.7
vertex 28.1 -84.3 124.4
vertex 27.6 -84.2 124
endloop
endfacet
facet normal 0 -0.96 0.29
outer loop
vertex 27.6 -36.1 104.9
vertex -30.9 -36.1 104.9
vertex -30.9 -36.4 103.9
endloop
endfacet
facet normal 0 -0.96 0.29
outer loop
vertex 27.6 -36.1 104.9
vertex -30.9 -36.4 103.9
vertex 27.6 -36.4 103.9
endloop
endfacet
facet normal 0 0.39 0.92
outer loop
vertex -30.9 -36.1 104.9
vertex 27.6 -33.3 103.7
vertex -30.9 -33.3 103.7
endloop
endfacet
facet normal 0 0.39 0.92
outer loop
vertex -30.9 -36.1 104.9
vertex 27.6 -36.1 104.9
vertex 27.6 -33.3 103.7
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex -30.9 -36 120
vertex -30.9 -35.9 119.2
vertex 27.6 -36 120
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex 27.6 -35.9 119.2
vertex 27.6 -36 120
vertex -30.9 -35.9 119.2
endloop
endfacet
facet normal 0 -0.84 -0.54
outer loop
vertex -30.9 -35.9 119.2
vertex -30.9 -35 117.8
vertex 27.6 -35.9 119.2
endloop
endfacet
facet normal 0 -0.84 -0.54
outer loop
vertex 27.6 -35 117.8
vertex 27.6 -35.9 119.2
vertex -30.9 -35 117.8
endloop
endfacet
facet normal 0 -0.37 -0.93
outer loop
vertex -30.9 -35 117.8
vertex -30.9 -33.5 117.2
vertex 27.6 -35 117.8
endloop
endfacet
facet normal 0 -0.37 -0.93
outer loop
vertex 27.6 -33.5 117.2
vertex 27.6 -35 117.8
vertex -30.9 -33.5 117.2
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex -30.9 -33.5 117.2
vertex -30.9 -33.1 117.1
vertex 27.6 -33.5 117.2
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex 27.6 -33.1 117.1
vertex 27.6 -33.5 117.2
vertex -30.9 -33.1 117.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30.9 -36 138.2
vertex -30.9 -36 120
vertex 3.1 -36 128.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30.9 -36 138.2
vertex 3.1 -36 128.2
vertex 8.7 -36 135.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 3.1 -36 128.2
vertex -30.9 -36 120
vertex 8.2 -36 123.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14.9 -36 132.4
vertex 14.9 -36 125.2
vertex 27.6 -36 138.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8.7 -36 135.6
vertex 14.9 -36 132.4
vertex 27.6 -36 138.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30.9 -36 138.2
vertex 8.7 -36 135.6
vertex 27.6 -36 138.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.6 -36 138.2
vertex 14.9 -36 125.2
vertex 27.6 -36 120
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14.9 -36 125.2
vertex 8.2 -36 123.2
vertex 27.6 -36 120
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8.2 -36 123.2
vertex -30.9 -36 120
vertex 27.6 -36 120
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 -33.1 141.1
vertex -30.9 -33.5 141.1
vertex 27.6 -33.1 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.6 -33.5 141.1
vertex 27.6 -33.1 141.1
vertex -30.9 -33.5 141.1
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex -30.9 -33.5 141.1
vertex -30.9 -35 140.4
vertex 27.6 -33.5 141.1
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex 27.6 -35 140.4
vertex 27.6 -33.5 141.1
vertex -30.9 -35 140.4
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex -30.9 -35 140.4
vertex -30.9 -35.9 139.1
vertex 27.6 -35 140.4
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex 27.6 -35.9 139.1
vertex 27.6 -35 140.4
vertex -30.9 -35.9 139.1
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex -30.9 -35.9 139.1
vertex -30.9 -36 138.2
vertex 27.6 -35.9 139.1
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex 27.6 -36 138.2
vertex 27.6 -35.9 139.1
vertex -30.9 -36 138.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 -33.1 117.1
vertex -30.9 -32.9 117.1
vertex 27.6 -32.9 117.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 -33.1 117.1
vertex 27.6 -32.9 117.1
vertex 27.6 -33.1 117.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 -33.1 141.1
vertex 27.6 -32.9 141.1
vertex -30.9 -32.9 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 -33.1 141.1
vertex 27.6 -33.1 141.1
vertex 27.6 -32.9 141.1
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex -30.9 -32.9 117.1
vertex -30.9 -31.7 117.4
vertex 27.6 -32.9 117.1
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex 27.6 -31.7 117.4
vertex 27.6 -32.9 117.1
vertex -30.9 -31.7 117.4
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex -30.9 -31.7 117.4
vertex -30.9 -30.5 118.5
vertex 27.6 -31.7 117.4
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex 27.6 -30.5 118.5
vertex 27.6 -31.7 117.4
vertex -30.9 -30.5 118.5
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex -30.9 -30.5 118.5
vertex -30.9 -30 120
vertex 27.6 -30.5 118.5
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex 27.6 -30 120
vertex 27.6 -30.5 118.5
vertex -30.9 -30 120
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex -30.9 -30 138.2
vertex -30.9 -30.5 139.8
vertex 27.6 -30 138.2
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex 27.6 -30.5 139.8
vertex 27.6 -30 138.2
vertex -30.9 -30.5 139.8
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex -30.9 -30.5 139.8
vertex -30.9 -31.7 140.9
vertex 27.6 -30.5 139.8
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex 27.6 -31.7 140.9
vertex 27.6 -30.5 139.8
vertex -30.9 -31.7 140.9
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex -30.9 -31.7 140.9
vertex -30.9 -32.9 141.1
vertex 27.6 -31.7 140.9
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex 27.6 -32.9 141.1
vertex 27.6 -31.7 140.9
vertex -30.9 -32.9 141.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30.9 -30 138.2
vertex 3.3 -30 127.5
vertex -30.9 -30 120
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30.9 -30 138.2
vertex 8 -30 135.5
vertex 3.3 -30 127.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 3.3 -30 127.5
vertex 8.7 -30 123.1
vertex -30.9 -30 120
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 14.6 -30 132.7
vertex 27.6 -30 138.2
vertex 15.3 -30 125.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 8 -30 135.5
vertex 27.6 -30 138.2
vertex 14.6 -30 132.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30.9 -30 138.2
vertex 27.6 -30 138.2
vertex 8 -30 135.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.6 -30 138.2
vertex 27.6 -30 120
vertex 15.3 -30 125.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 15.3 -30 125.8
vertex 27.6 -30 120
vertex 8.7 -30 123.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 8.7 -30 123.1
vertex 27.6 -30 120
vertex -30.9 -30 120
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex -30.9 30 120
vertex -30.9 30.1 119.2
vertex 27.6 30 120
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex 27.6 30.1 119.2
vertex 27.6 30 120
vertex -30.9 30.1 119.2
endloop
endfacet
facet normal 0 -0.84 -0.54
outer loop
vertex -30.9 30.1 119.2
vertex -30.9 31 117.8
vertex 27.6 30.1 119.2
endloop
endfacet
facet normal 0 -0.84 -0.54
outer loop
vertex 27.6 31 117.8
vertex 27.6 30.1 119.2
vertex -30.9 31 117.8
endloop
endfacet
facet normal 0 -0.37 -0.93
outer loop
vertex -30.9 31 117.8
vertex -30.9 32.5 117.2
vertex 27.6 31 117.8
endloop
endfacet
facet normal 0 -0.37 -0.93
outer loop
vertex 27.6 32.5 117.2
vertex 27.6 31 117.8
vertex -30.9 32.5 117.2
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex -30.9 32.5 117.2
vertex -30.9 32.9 117.1
vertex 27.6 32.5 117.2
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex 27.6 32.9 117.1
vertex 27.6 32.5 117.2
vertex -30.9 32.9 117.1
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30.9 30 138.2
vertex -30.9 30 120
vertex 3.1 30 128.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30.9 30 138.2
vertex 3.1 30 128.2
vertex 8.7 30 135.6
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 3.1 30 128.2
vertex -30.9 30 120
vertex 8.2 30 123.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14.9 30 132.4
vertex 14.9 30 125.2
vertex 27.6 30 138.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8.7 30 135.6
vertex 14.9 30 132.4
vertex 27.6 30 138.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30.9 30 138.2
vertex 8.7 30 135.6
vertex 27.6 30 138.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 27.6 30 138.2
vertex 14.9 30 125.2
vertex 27.6 30 120
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14.9 30 125.2
vertex 8.2 30 123.2
vertex 27.6 30 120
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 8.2 30 123.2
vertex -30.9 30 120
vertex 27.6 30 120
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 32.9 141.1
vertex -30.9 32.5 141.1
vertex 27.6 32.9 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.6 32.5 141.1
vertex 27.6 32.9 141.1
vertex -30.9 32.5 141.1
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex -30.9 32.5 141.1
vertex -30.9 31 140.4
vertex 27.6 32.5 141.1
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex 27.6 31 140.4
vertex 27.6 32.5 141.1
vertex -30.9 31 140.4
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex -30.9 31 140.4
vertex -30.9 30.1 139.1
vertex 27.6 31 140.4
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex 27.6 30.1 139.1
vertex 27.6 31 140.4
vertex -30.9 30.1 139.1
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex -30.9 30.1 139.1
vertex -30.9 30 138.2
vertex 27.6 30.1 139.1
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex 27.6 30 138.2
vertex 27.6 30.1 139.1
vertex -30.9 30 138.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 32.9 117.1
vertex -30.9 33.1 117.1
vertex 27.6 33.1 117.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 32.9 117.1
vertex 27.6 33.1 117.1
vertex 27.6 32.9 117.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 32.9 141.1
vertex 27.6 33.1 141.1
vertex -30.9 33.1 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 32.9 141.1
vertex 27.6 32.9 141.1
vertex 27.6 33.1 141.1
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex -30.9 33.1 117.1
vertex -30.9 34.3 117.4
vertex 27.6 33.1 117.1
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex 27.6 34.3 117.4
vertex 27.6 33.1 117.1
vertex -30.9 34.3 117.4
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex -30.9 34.3 117.4
vertex -30.9 35.5 118.5
vertex 27.6 34.3 117.4
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex 27.6 35.5 118.5
vertex 27.6 34.3 117.4
vertex -30.9 35.5 118.5
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex -30.9 35.5 118.5
vertex -30.9 36 120
vertex 27.6 35.5 118.5
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex 27.6 36 120
vertex 27.6 35.5 118.5
vertex -30.9 36 120
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex -30.9 36 138.2
vertex -30.9 35.5 139.8
vertex 27.6 36 138.2
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex 27.6 35.5 139.8
vertex 27.6 36 138.2
vertex -30.9 35.5 139.8
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex -30.9 35.5 139.8
vertex -30.9 34.3 140.9
vertex 27.6 35.5 139.8
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex 27.6 34.3 140.9
vertex 27.6 35.5 139.8
vertex -30.9 34.3 140.9
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex -30.9 34.3 140.9
vertex -30.9 33.1 141.1
vertex 27.6 34.3 140.9
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex 27.6 33.1 141.1
vertex 27.6 34.3 140.9
vertex -30.9 33.1 141.1
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -30.9 33.3 103.7
vertex 28.1 36.1 104.9
vertex -30.9 36.1 104.9
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -30.9 33.3 103.7
vertex 28.1 33.3 103.7
vertex 28.1 36.1 104.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30.9 36 138.2
vertex 3.3 36 127.5
vertex -30.9 36 120
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30.9 36 138.2
vertex 8 36 135.5
vertex 3.3 36 127.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 3.3 36 127.5
vertex 8.7 36 123.1
vertex -30.9 36 120
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 14.6 36 132.7
vertex 27.6 36 138.2
vertex 15.3 36 125.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 8 36 135.5
vertex 27.6 36 138.2
vertex 14.6 36 132.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30.9 36 138.2
vertex 27.6 36 138.2
vertex 8 36 135.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.6 36 138.2
vertex 27.6 36 120
vertex 15.3 36 125.8
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 15.3 36 125.8
vertex 27.6 36 120
vertex 8.7 36 123.1
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 8.7 36 123.1
vertex 27.6 36 120
vertex -30.9 36 120
endloop
endfacet
facet normal -0.00098 0.96 0.29
outer loop
vertex -30.9 36.1 104.9
vertex 27.6 36.4 104.1
vertex -30.9 36.4 103.9
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.6 36.4 104.1
vertex 27.6 36.4 103.9
vertex -30.9 36.4 103.9
endloop
endfacet
facet normal 0 0.94 0.35
outer loop
vertex -30.9 36.1 104.9
vertex 28.1 36.1 104.9
vertex 27.6 36.4 104.1
endloop
endfacet
facet normal 0.73 0.65 -0.22
outer loop
vertex 28.1 36.1 104.9
vertex 28.1 35.2 102.2
vertex 27.6 36.4 104.1
endloop
endfacet
facet normal 0 -0.38 0.92
outer loop
vertex 27.6 36.4 103.9
vertex -30.9 84.3 123.8
vertex -30.9 36.4 103.9
endloop
endfacet
facet normal 0 -0.38 0.92
outer loop
vertex 27.6 36.4 103.9
vertex 27.6 84.3 123.8
vertex -30.9 84.3 123.8
endloop
endfacet
facet normal -0.00017 -0.91 -0.41
outer loop
vertex -30.9 83.9 124.7
vertex -30.9 84.3 123.8
vertex 27.6 84.2 124
endloop
endfacet
facet normal 0 -0.89 -0.45
outer loop
vertex 27.6 84.2 124
vertex -30.9 84.3 123.8
vertex 27.6 84.3 123.8
endloop
endfacet
facet normal 0.0092 -0.93 0.37
outer loop
vertex -30.9 83.9 124.7
vertex 27.6 84.2 124
vertex 27.9 84.4 124.5
endloop
endfacet
facet normal 0.0065 -0.39 0.92
outer loop
vertex 27.9 84.4 124.5
vertex -30.9 86.7 125.9
vertex -30.9 83.9 124.7
endloop
endfacet
facet normal 0 -0.52 0.85
outer loop
vertex 27.9 84.4 124.5
vertex 28.1 86.7 125.9
vertex -30.9 86.7 125.9
endloop
endfacet
facet normal 0.75 -0.49 -0.45
outer loop
vertex -4.2 -105.5 80.6
vertex 1.6 -104.2 88.9
vertex -5.4 -107.5 80.8
endloop
endfacet
facet normal 0.66 -0.65 -0.36
outer loop
vertex -4.2 -105.5 80.6
vertex -0.4 -103.8 84.5
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal 0.91 -0.045 -0.42
outer loop
vertex -0.4 -103.8 84.5
vertex 0.7 -102.9 86.8
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal 0.94 0.24 -0.26
outer loop
vertex 0.7 -102.9 86.8
vertex 1.1 -101.9 89.2
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal 0.97 0.22 -0.048
outer loop
vertex 1.1 -101.9 89.2
vertex 1 -100.9 91.7
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal 0.92 -0.14 0.37
outer loop
vertex 1 -100.9 91.7
vertex 0.2 -99.9 94.1
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal 0.75 -0.4 0.53
outer loop
vertex 0.2 -99.9 94.1
vertex -3.8 -99.6 100
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal 0.74 0.48 0.48
outer loop
vertex 0.2 -99.9 94.1
vertex -5.1 -97.5 99.9
vertex -3.8 -99.6 100
endloop
endfacet
facet normal 0.093 0.1 0.99
outer loop
vertex -5.1 -97.5 99.9
vertex -13.8 -99.2 100.9
vertex -3.8 -99.6 100
endloop
endfacet
facet normal -0.07 0.75 0.66
outer loop
vertex -5.1 -97.5 99.9
vertex -16.9 -97.8 99
vertex -13.8 -99.2 100.9
endloop
endfacet
facet normal -0.55 -0.089 0.83
outer loop
vertex -16.9 -97.8 99
vertex -20.3 -101.1 96.4
vertex -13.8 -99.2 100.9
endloop
endfacet
facet normal -0.77 0.57 0.28
outer loop
vertex -16.9 -97.8 99
vertex -21.9 -100.9 91.6
vertex -20.3 -101.1 96.4
endloop
endfacet
facet normal -0.86 -0.43 0.27
outer loop
vertex -21.9 -100.9 91.6
vertex -21.4 -105.4 86.1
vertex -20.3 -101.1 96.4
endloop
endfacet
facet normal -0.99 0.033 -0.12
outer loop
vertex -21.9 -100.9 91.6
vertex -21.4 -102.9 86.8
vertex -21.4 -105.4 86.1
endloop
endfacet
facet normal -0.86 0.14 -0.49
outer loop
vertex -21.4 -102.9 86.8
vertex -19.8 -104.2 83.6
vertex -21.4 -105.4 86.1
endloop
endfacet
facet normal -0.67 -0.41 -0.62
outer loop
vertex -19.8 -104.2 83.6
vertex -16.7 -105.3 81
vertex -21.4 -105.4 86.1
endloop
endfacet
facet normal -0.53 -0.69 -0.5
outer loop
vertex -16.7 -105.3 81
vertex -13.5 -107.1 80.1
vertex -21.4 -105.4 86.1
endloop
endfacet
facet normal 0 -0.59 -0.81
outer loop
vertex -11.7 -106 79.3
vertex -9 -106 79.3
vertex -13.5 -107.1 80.1
endloop
endfacet
facet normal 0.031 -0.67 -0.74
outer loop
vertex -9 -106 79.3
vertex -5.4 -107.5 80.8
vertex -13.5 -107.1 80.1
endloop
endfacet
facet normal 0.28 -0.26 -0.93
outer loop
vertex -9 -106 79.3
vertex -4.2 -105.5 80.6
vertex -5.4 -107.5 80.8
endloop
endfacet
facet normal 0.015 -0.92 0.38
outer loop
vertex -20.3 -101.1 96.4
vertex -21.4 -105.4 86.1
vertex -15.5 -102.6 92.6
endloop
endfacet
facet normal 0.0094 -0.93 0.38
outer loop
vertex -20.3 -101.1 96.4
vertex -15.5 -102.6 92.6
vertex -13.8 -99.2 100.9
endloop
endfacet
facet normal 0.062 -0.94 0.35
outer loop
vertex -15.5 -102.6 92.6
vertex -21.4 -105.4 86.1
vertex -13.5 -107.1 80.1
endloop
endfacet
facet normal -0.18 -0.93 0.31
outer loop
vertex -15.5 -102.6 92.6
vertex -13.5 -107.1 80.1
vertex -12.1 -105.5 85.8
endloop
endfacet
facet normal -0.0083 -0.92 0.38
outer loop
vertex -13.8 -99.2 100.9
vertex -15.5 -102.6 92.6
vertex -9.7 -101.5 95.4
endloop
endfacet
facet normal -0.0023 -0.92 0.38
outer loop
vertex -13.8 -99.2 100.9
vertex -9.7 -101.5 95.4
vertex -3.8 -99.6 100
endloop
endfacet
facet normal -0.072 -0.96 0.29
outer loop
vertex -12.1 -105.5 85.8
vertex -13.5 -107.1 80.1
vertex -5.4 -107.5 80.8
endloop
endfacet
facet normal -0.00025 -0.92 0.38
outer loop
vertex -3.8 -99.6 100
vertex -9.7 -101.5 95.4
vertex -5.5 -102.7 92.5
endloop
endfacet
facet normal 0.0044 -0.93 0.38
outer loop
vertex -12.1 -105.5 85.8
vertex -5.4 -107.5 80.8
vertex -6.2 -104.7 87.7
endloop
endfacet
facet normal 0.038 -0.92 0.38
outer loop
vertex -6.2 -104.7 87.7
vertex -5.4 -107.5 80.8
vertex -5.5 -102.7 92.5
endloop
endfacet
facet normal 0.012 -0.93 0.38
outer loop
vertex -5.5 -102.7 92.5
vertex -5.4 -107.5 80.8
vertex -3.8 -99.6 100
endloop
endfacet
facet normal -0.0048 -0.92 0.38
outer loop
vertex -3.8 -99.6 100
vertex -5.4 -107.5 80.8
vertex 1.6 -104.2 88.9
endloop
endfacet
facet normal -0.36 -0.32 -0.88
outer loop
vertex -10.1 -52.7 56.8
vertex -19.4 -49.5 59.5
vertex -10.3 -50.8 56.2
endloop
endfacet
facet normal -0.34 -0.24 -0.91
outer loop
vertex -10.1 -52.7 56.8
vertex -17.9 -51.7 59.5
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.8 -0.54 -0.27
outer loop
vertex -17.9 -51.7 59.5
vertex -21.9 -49 65.9
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.88 0.29 -0.37
outer loop
vertex -21.9 -49 65.9
vertex -21.9 -45.7 68.5
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.91 -0.26 0.33
outer loop
vertex -21.9 -49 65.9
vertex -19.8 -45.5 74.4
vertex -21.9 -45.7 68.5
endloop
endfacet
facet normal -0.82 0.5 0.27
outer loop
vertex -19.8 -45.5 74.4
vertex -18 -43 75.2
vertex -21.9 -45.7 68.5
endloop
endfacet
facet normal -0.45 0.042 0.89
outer loop
vertex -19.8 -45.5 74.4
vertex -11.8 -43.8 78.4
vertex -18 -43 75.2
endloop
endfacet
facet normal -0.33 0.53 0.78
outer loop
vertex -11.8 -43.8 78.4
vertex -10.4 -41.9 77.7
vertex -18 -43 75.2
endloop
endfacet
facet normal 0.25 0.17 0.95
outer loop
vertex -11.8 -43.8 78.4
vertex -3 -44.7 76.3
vertex -10.4 -41.9 77.7
endloop
endfacet
facet normal 0.37 0.64 0.67
outer loop
vertex -3 -44.7 76.3
vertex -1.1 -43.4 74
vertex -10.4 -41.9 77.7
endloop
endfacet
facet normal 0.81 -0.26 0.52
outer loop
vertex -3 -44.7 76.3
vertex 1.6 -48.4 67.3
vertex -1.1 -43.4 74
endloop
endfacet
facet normal 0.91 0.41 0.06
outer loop
vertex 1.6 -48.4 67.3
vertex 1.1 -47 65.3
vertex -1.1 -43.4 74
endloop
endfacet
facet normal 0.88 -0.25 -0.4
outer loop
vertex 1.6 -48.4 67.3
vertex -2.8 -49.9 58.5
vertex 1.1 -47 65.3
endloop
endfacet
facet normal 0.89 -0.22 -0.4
outer loop
vertex 1.6 -48.4 67.3
vertex -2.8 -51.7 59.5
vertex -2.8 -49.9 58.5
endloop
endfacet
facet normal 0.36 -0.45 -0.81
outer loop
vertex -2.8 -51.7 59.5
vertex -10.1 -52.7 56.8
vertex -2.8 -49.9 58.5
endloop
endfacet
facet normal 0.31 -0.26 -0.92
outer loop
vertex -10.3 -50.8 56.2
vertex -2.8 -49.9 58.5
vertex -10.1 -52.7 56.8
endloop
endfacet
facet normal 0.021 0.92 -0.38
outer loop
vertex -21.9 -45.7 68.5
vertex -18 -43 75.2
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.0025 0.92 -0.38
outer loop
vertex -18 -43 75.2
vertex -15.5 -45.6 68.9
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.0032 0.92 -0.38
outer loop
vertex -15.5 -45.6 68.9
vertex -12.1 -48.4 62.1
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.0073 0.92 -0.38
outer loop
vertex -18 -43 75.2
vertex -10.4 -41.9 77.7
vertex -15.5 -45.6 68.9
endloop
endfacet
facet normal -0.0048 0.93 -0.38
outer loop
vertex -12.1 -48.4 62.1
vertex -10.3 -50.8 56.2
vertex -19.4 -49.5 59.5
endloop
endfacet
facet normal -0.005 0.92 -0.39
outer loop
vertex -10.4 -41.9 77.7
vertex -9.7 -44.4 71.7
vertex -15.5 -45.6 68.9
endloop
endfacet
facet normal -0.002 0.92 -0.38
outer loop
vertex -10.4 -41.9 77.7
vertex -5.5 -45.6 68.8
vertex -9.7 -44.4 71.7
endloop
endfacet
facet normal -0.0039 0.93 -0.38
outer loop
vertex -12.1 -48.4 62.1
vertex -6.2 -47.6 64
vertex -10.3 -50.8 56.2
endloop
endfacet
facet normal -0.0049 0.92 -0.39
outer loop
vertex -10.4 -41.9 77.7
vertex -1.1 -43.4 74
vertex -5.5 -45.6 68.8
endloop
endfacet
facet normal 0.0064 0.92 -0.38
outer loop
vertex -6.2 -47.6 64
vertex -2.8 -49.9 58.5
vertex -10.3 -50.8 56.2
endloop
endfacet
facet normal 0.0018 0.92 -0.38
outer loop
vertex -6.2 -47.6 64
vertex -5.5 -45.6 68.8
vertex -2.8 -49.9 58.5
endloop
endfacet
facet normal -0.0047 0.92 -0.39
outer loop
vertex -5.5 -45.6 68.8
vertex -1.1 -43.4 74
vertex -2.8 -49.9 58.5
endloop
endfacet
facet normal -0.014 0.92 -0.39
outer loop
vertex -1.1 -43.4 74
vertex 1.1 -47 65.3
vertex -2.8 -49.9 58.5
endloop
endfacet
facet normal -0.0014 -0.92 -0.38
outer loop
vertex -16.9 42.5 76.3
vertex -22.2 46.5 66.7
vertex -16.5 50.4 57.3
endloop
endfacet
facet normal 0.017 -0.92 -0.38
outer loop
vertex -16.9 42.5 76.3
vertex -16.5 50.4 57.3
vertex -15.5 45.6 68.9
endloop
endfacet
facet normal -0.0032 -0.92 -0.38
outer loop
vertex -15.5 45.6 68.9
vertex -16.5 50.4 57.3
vertex -12.1 48.4 62.1
endloop
endfacet
facet normal -0.0039 -0.92 -0.39
outer loop
vertex -16.9 42.5 76.3
vertex -15.5 45.6 68.9
vertex -9.7 44.4 71.7
endloop
endfacet
facet normal -0.0023 -0.92 -0.38
outer loop
vertex -16.9 42.5 76.3
vertex -9.7 44.4 71.7
vertex -7.2 42.1 77.2
endloop
endfacet
facet normal 0.0014 -0.92 -0.39
outer loop
vertex -12.1 48.4 62.1
vertex -16.5 50.4 57.3
vertex -5.4 50.5 57.1
endloop
endfacet
facet normal -0.0021 -0.92 -0.38
outer loop
vertex -7.2 42.1 77.2
vertex -9.7 44.4 71.7
vertex -5.5 45.6 68.8
endloop
endfacet
facet normal -0.00022 -0.92 -0.39
outer loop
vertex -12.1 48.4 62.1
vertex -5.4 50.5 57.1
vertex -6.2 47.6 64
endloop
endfacet
facet normal 0.013 -0.92 -0.39
outer loop
vertex -6.2 47.6 64
vertex -5.4 50.5 57.1
vertex -5.5 45.6 68.8
endloop
endfacet
facet normal 0.011 -0.92 -0.39
outer loop
vertex -5.5 45.6 68.8
vertex -5.4 50.5 57.1
vertex -0.6 43.9 73
endloop
endfacet
facet normal 0.008 -0.92 -0.38
outer loop
vertex -7.2 42.1 77.2
vertex -5.5 45.6 68.8
vertex -0.6 43.9 73
endloop
endfacet
facet normal -0.004 -0.92 -0.38
outer loop
vertex -0.6 43.9 73
vertex -5.4 50.5 57.1
vertex 1 47.7 63.8
endloop
endfacet
facet normal 0.75 0.16 -0.65
outer loop
vertex -5.1 52.3 57.9
vertex 1 47.7 63.8
vertex -5.4 50.5 57.1
endloop
endfacet
facet normal 0.77 0.33 -0.54
outer loop
vertex -5.1 52.3 57.9
vertex 0.8 49.5 64.6
vertex 1 47.7 63.8
endloop
endfacet
facet normal 0.99 0.11 0.0038
outer loop
vertex 0.8 49.5 64.6
vertex 1 47.5 69.5
vertex 1 47.7 63.8
endloop
endfacet
facet normal 0.91 -0.42 -0.015
outer loop
vertex 1 47.5 69.5
vertex -0.6 43.9 73
vertex 1 47.7 63.8
endloop
endfacet
facet normal 0.95 -0.19 0.24
outer loop
vertex 1 47.5 69.5
vertex 0.2 46.5 71.9
vertex -0.6 43.9 73
endloop
endfacet
facet normal 0.72 0.069 0.69
outer loop
vertex 0.2 46.5 71.9
vertex -5.1 44.1 77.7
vertex -0.6 43.9 73
endloop
endfacet
facet normal 0.52 -0.68 0.52
outer loop
vertex -5.1 44.1 77.7
vertex -7.2 42.1 77.2
vertex -0.6 43.9 73
endloop
endfacet
facet normal -0.097 -0.14 0.98
outer loop
vertex -5.1 44.1 77.7
vertex -16.9 42.5 76.3
vertex -7.2 42.1 77.2
endloop
endfacet
facet normal -0.08 -0.25 0.96
outer loop
vertex -5.1 44.1 77.7
vertex -16.9 44.4 76.8
vertex -16.9 42.5 76.3
endloop
endfacet
facet normal -0.86 -0.13 0.49
outer loop
vertex -16.9 44.4 76.8
vertex -22.2 47.9 68.5
vertex -16.9 42.5 76.3
endloop
endfacet
facet normal -0.86 -0.4 0.31
outer loop
vertex -22.2 47.9 68.5
vertex -22.2 46.5 66.7
vertex -16.9 42.5 76.3
endloop
endfacet
facet normal -0.94 0.27 -0.21
outer loop
vertex -22.2 47.9 68.5
vertex -19.8 50.8 61.4
vertex -22.2 46.5 66.7
endloop
endfacet
facet normal -0.76 -0.29 -0.58
outer loop
vertex -19.8 50.8 61.4
vertex -16.5 50.4 57.3
vertex -22.2 46.5 66.7
endloop
endfacet
facet normal -0.66 0.49 -0.58
outer loop
vertex -19.8 50.8 61.4
vertex -16.7 51.9 58.8
vertex -16.5 50.4 57.3
endloop
endfacet
facet normal -0.43 0.61 -0.67
outer loop
vertex -16.7 51.9 58.8
vertex -14.3 52.4 57.7
vertex -16.5 50.4 57.3
endloop
endfacet
facet normal -0.23 0.43 -0.87
outer loop
vertex -14.3 52.4 57.7
vertex -11.7 52.6 57.1
vertex -16.5 50.4 57.3
endloop
endfacet
facet normal 0.1 -0.31 -0.95
outer loop
vertex -11.7 52.6 57.1
vertex -5.1 52.3 57.9
vertex -16.5 50.4 57.3
endloop
endfacet
facet normal -0.02 0.41 -0.91
outer loop
vertex -5.1 52.3 57.9
vertex -5.4 50.5 57.1
vertex -16.5 50.4 57.3
endloop
endfacet
facet normal 0.076 0.19 -0.98
outer loop
vertex -7.7 105.9 79.5
vertex -11.8 106 79.2
vertex -11.7 108 79.6
endloop
endfacet
facet normal -0.32 0.2 -0.93
outer loop
vertex -11.8 106 79.2
vertex -15.5 105.6 80.4
vertex -11.7 108 79.6
endloop
endfacet
facet normal -0.55 0.76 -0.35
outer loop
vertex -15.5 105.6 80.4
vertex -21.5 103.5 85.3
vertex -11.7 108 79.6
endloop
endfacet
facet normal -0.53 0.09 -0.84
outer loop
vertex -21.5 103.5 85.3
vertex -20.3 105.9 84.8
vertex -11.7 108 79.6
endloop
endfacet
facet normal -0.89 0.45 -0.0066
outer loop
vertex -21.5 103.5 85.3
vertex -21.9 102.8 92.2
vertex -20.3 105.9 84.8
endloop
endfacet
facet normal -0.83 -0.55 -0.1
outer loop
vertex -21.5 103.5 85.3
vertex -19.8 98.8 96.5
vertex -21.9 102.8 92.2
endloop
endfacet
facet normal -0.83 0.15 0.54
outer loop
vertex -19.8 98.8 96.5
vertex -18 100 98.9
vertex -21.9 102.8 92.2
endloop
endfacet
facet normal -0.45 -0.61 0.65
outer loop
vertex -19.8 98.8 96.5
vertex -11.8 97.2 100.6
vertex -18 100 98.9
endloop
endfacet
facet normal -0.33 -0.16 0.93
outer loop
vertex -11.8 97.2 100.6
vertex -10.4 99 101.4
vertex -18 100 98.9
endloop
endfacet
facet normal 0.25 -0.55 0.79
outer loop
vertex -11.8 97.2 100.6
vertex -3 98.1 98.4
vertex -10.4 99 101.4
endloop
endfacet
facet normal 0.37 -0.025 0.93
outer loop
vertex -3 98.1 98.4
vertex -1.1 100.5 97.7
vertex -10.4 99 101.4
endloop
endfacet
facet normal 0.79 -0.53 0.31
outer loop
vertex -3 98.1 98.4
vertex 0.7 100.4 92.9
vertex -1.1 100.5 97.7
endloop
endfacet
facet normal 0.86 0.4 0.32
outer loop
vertex 0.7 100.4 92.9
vertex 1.2 102.5 88.9
vertex -1.1 100.5 97.7
endloop
endfacet
facet normal 0.8 0.59 -0.082
outer loop
vertex 0.2 103.4 85.6
vertex -2.8 107 82.2
vertex 1.2 102.5 88.9
endloop
endfacet
facet normal 0.85 0.36 -0.38
outer loop
vertex 0.2 103.4 85.6
vertex -1.1 104.3 83.5
vertex -2.8 107 82.2
endloop
endfacet
facet normal 0.68 0.077 -0.73
outer loop
vertex -1.1 104.3 83.5
vertex -4 105.3 80.9
vertex -2.8 107 82.2
endloop
endfacet
facet normal 0.38 0.38 -0.84
outer loop
vertex -4 105.3 80.9
vertex -7.7 105.9 79.5
vertex -2.8 107 82.2
endloop
endfacet
facet normal 0.29 0.58 -0.76
outer loop
vertex -7.7 105.9 79.5
vertex -11.7 108 79.6
vertex -2.8 107 82.2
endloop
endfacet
facet normal -0.0012 0.92 0.39
outer loop
vertex -21.9 102.8 92.2
vertex -18 100 98.9
vertex -20.3 105.9 84.8
endloop
endfacet
facet normal 0.0095 0.92 0.38
outer loop
vertex -18 100 98.9
vertex -15.5 102.6 92.6
vertex -20.3 105.9 84.8
endloop
endfacet
facet normal 0.0078 0.92 0.39
outer loop
vertex -15.5 102.6 92.6
vertex -11.7 108 79.6
vertex -20.3 105.9 84.8
endloop
endfacet
facet normal -0.05 0.93 0.37
outer loop
vertex -15.5 102.6 92.6
vertex -12.1 105.5 85.8
vertex -11.7 108 79.6
endloop
endfacet
facet normal -0.0034 0.92 0.38
outer loop
vertex -18 100 98.9
vertex -10.4 99 101.4
vertex -15.5 102.6 92.6
endloop
endfacet
facet normal -0.01 0.92 0.38
outer loop
vertex -10.4 99 101.4
vertex -9.7 101.5 95.4
vertex -15.5 102.6 92.6
endloop
endfacet
facet normal 0.002 0.92 0.38
outer loop
vertex -10.4 99 101.4
vertex -5.5 102.7 92.5
vertex -9.7 101.5 95.4
endloop
endfacet
facet normal 0.0052 0.93 0.37
outer loop
vertex -12.1 105.5 85.8
vertex -6.2 104.7 87.7
vertex -11.7 108 79.6
endloop
endfacet
facet normal 0.0049 0.92 0.39
outer loop
vertex -10.4 99 101.4
vertex -1.1 100.5 97.7
vertex -5.5 102.7 92.5
endloop
endfacet
facet normal -0.0077 0.92 0.38
outer loop
vertex -6.2 104.7 87.7
vertex -2.8 107 82.2
vertex -11.7 108 79.6
endloop
endfacet
facet normal -0.0018 0.92 0.38
outer loop
vertex -6.2 104.7 87.7
vertex -5.5 102.7 92.5
vertex -2.8 107 82.2
endloop
endfacet
facet normal 0.0047 0.92 0.39
outer loop
vertex -5.5 102.7 92.5
vertex -1.1 100.5 97.7
vertex -2.8 107 82.2
endloop
endfacet
facet normal 0.44 0.85 0.31
outer loop
vertex -1.1 100.5 97.7
vertex 1.2 102.5 88.9
vertex -2.8 107 82.2
endloop
endfacet
facet normal -0.83 -0.12 -0.55
outer loop
vertex -16.7 -125.4 24.7
vertex -15.4 -126.2 22.9
vertex -15.5 -129.1 23.7
endloop
endfacet
facet normal -0.54 -0.21 -0.82
outer loop
vertex -15.4 -126.2 22.9
vertex -13.4 -126.7 21.7
vertex -15.5 -129.1 23.7
endloop
endfacet
facet normal -0.17 -0.54 -0.82
outer loop
vertex -13.4 -126.7 21.7
vertex -11.1 -126.8 21.3
vertex -15.5 -129.1 23.7
endloop
endfacet
facet normal -0.3 -0.35 -0.89
outer loop
vertex -11.1 -129.6 22.4
vertex -15.5 -129.1 23.7
vertex -11.1 -126.8 21.3
endloop
endfacet
facet normal -0.93 0.0025 -0.38
outer loop
vertex -31.5 -59.1 41.6
vertex -15.4 -75.7 1.7
vertex -16.7 -77.6 4.9
endloop
endfacet
facet normal -0.84 -0.24 -0.49
outer loop
vertex -15.4 -78.3 3
vertex -16.7 -77.6 4.9
vertex -15.4 -75.7 1.7
endloop
endfacet
facet normal -0.54 -0.38 -0.75
outer loop
vertex -13.4 -78.8 1.8
vertex -15.4 -78.3 3
vertex -15.4 -75.7 1.7
endloop
endfacet
facet normal -0.28 -0.21 -0.94
outer loop
vertex -15.4 -75.7 1.7
vertex -9.3 -76.3 0
vertex -13.4 -78.8 1.8
endloop
endfacet
facet normal -0.19 -0.35 -0.92
outer loop
vertex -11.1 -79 1.4
vertex -13.4 -78.8 1.8
vertex -9.3 -76.3 0
endloop
endfacet
facet normal -0.84 0.21 -0.5
outer loop
vertex -16.7 77.6 4.9
vertex -15.4 78.3 3
vertex -16.7 74.8 3.7
endloop
endfacet
facet normal -0.83 0.21 -0.51
outer loop
vertex -15.4 75.6 1.9
vertex -16.7 74.8 3.7
vertex -15.4 78.3 3
endloop
endfacet
facet normal -0.54 0.32 -0.78
outer loop
vertex -15.4 78.3 3
vertex -13.4 78.8 1.8
vertex -15.4 75.6 1.9
endloop
endfacet
facet normal -0.54 0.32 -0.78
outer loop
vertex -13.4 76.1 0.7
vertex -15.4 75.6 1.9
vertex -13.4 78.8 1.8
endloop
endfacet
facet normal -0.19 0.37 -0.91
outer loop
vertex -13.4 78.8 1.8
vertex -11.1 79 1.4
vertex -13.4 76.1 0.7
endloop
endfacet
facet normal -0.18 0.36 -0.92
outer loop
vertex -11.1 76.2 0.3
vertex -13.4 76.1 0.7
vertex -11.1 79 1.4
endloop
endfacet
facet normal -0.94 0.2 -0.29
outer loop
vertex -31.5 112.5 63.7
vertex -16 128.7 24.7
vertex -16.7 125.4 24.7
endloop
endfacet
facet normal -0.83 0.18 -0.52
outer loop
vertex -15.4 126.2 22.9
vertex -16.7 125.4 24.7
vertex -16 128.7 24.7
endloop
endfacet
facet normal -0.59 0.37 -0.71
outer loop
vertex -16 128.7 24.7
vertex -13.4 129.4 22.9
vertex -15.4 126.2 22.9
endloop
endfacet
facet normal -0.54 0.34 -0.77
outer loop
vertex -13.4 126.7 21.7
vertex -15.4 126.2 22.9
vertex -13.4 129.4 22.9
endloop
endfacet
facet normal -0.23 0.4 -0.89
outer loop
vertex -13.4 129.4 22.9
vertex -11.1 129.6 22.4
vertex -13.4 126.7 21.7
endloop
endfacet
facet normal -0.18 0.36 -0.92
outer loop
vertex -11.1 126.8 21.3
vertex -13.4 126.7 21.7
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal 0.18 0.29 0.94
outer loop
vertex -12.1 -105.5 85.8
vertex -10.4 -100.8 84
vertex -12.1 -100.7 84.3
endloop
endfacet
facet normal 0.51 0.26 0.82
outer loop
vertex -12.1 -105.5 85.8
vertex -12.1 -100.7 84.3
vertex -13.6 -100.3 85.1
endloop
endfacet
facet normal 0.78 0.3 0.55
outer loop
vertex -12.1 -105.5 85.8
vertex -13.6 -100.3 85.1
vertex -14.7 -99.8 86.4
endloop
endfacet
facet normal 0.88 0.37 0.28
outer loop
vertex -12.1 -105.5 85.8
vertex -14.7 -99.8 86.4
vertex -15.5 -102.6 92.6
endloop
endfacet
facet normal 0.92 0.29 0.25
outer loop
vertex -15.5 -102.6 92.6
vertex -14.7 -99.8 86.4
vertex -15.3 -99.2 87.9
endloop
endfacet
facet normal 1 -0.037 0.016
outer loop
vertex -15.5 -102.6 92.6
vertex -15.3 -99.2 87.9
vertex -15.3 -98.5 89.5
endloop
endfacet
facet normal 0.86 -0.33 -0.39
outer loop
vertex -15.5 -102.6 92.6
vertex -15.3 -98.5 89.5
vertex -13.1 -97 93.1
endloop
endfacet
facet normal 0.45 -0.11 -0.89
outer loop
vertex -15.5 -102.6 92.6
vertex -13.1 -97 93.1
vertex -9.7 -101.5 95.4
endloop
endfacet
facet normal -0.068 -0.49 -0.87
outer loop
vertex -9.7 -101.5 95.4
vertex -13.1 -97 93.1
vertex -7.8 -97.2 92.8
endloop
endfacet
facet normal -0.6 -0.21 -0.78
outer loop
vertex -9.7 -101.5 95.4
vertex -7.8 -97.2 92.8
vertex -5.5 -102.7 92.5
endloop
endfacet
facet normal -0.73 -0.27 -0.63
outer loop
vertex -5.5 -102.7 92.5
vertex -7.8 -97.2 92.8
vertex -6 -97.9 91
endloop
endfacet
facet normal -0.94 -0.19 -0.3
outer loop
vertex -5.5 -102.7 92.5
vertex -6 -97.9 91
vertex -5.4 -98.5 89.5
endloop
endfacet
facet normal -0.99 0.087 0.089
outer loop
vertex -5.5 -102.7 92.5
vertex -5.4 -98.5 89.5
vertex -5.8 -99.8 86.3
endloop
endfacet
facet normal -0.99 0.11 0.099
outer loop
vertex -5.5 -102.7 92.5
vertex -5.8 -99.8 86.3
vertex -6.2 -104.7 87.7
endloop
endfacet
facet normal -0.62 0.26 0.74
outer loop
vertex -6.2 -104.7 87.7
vertex -5.8 -99.8 86.3
vertex -8.6 -100.7 84.3
endloop
endfacet
facet normal -0.33 0.49 0.81
outer loop
vertex -6.2 -104.7 87.7
vertex -8.6 -100.7 84.3
vertex -12.1 -105.5 85.8
endloop
endfacet
facet normal -0.17 0.41 0.9
outer loop
vertex -12.1 -105.5 85.8
vertex -8.6 -100.7 84.3
vertex -10.4 -100.8 84
endloop
endfacet
facet normal -0.059 0.48 0.88
outer loop
vertex -6.8 -52.7 64.8
vertex -12.1 -48.4 62.1
vertex -12.1 -52.8 64.5
endloop
endfacet
facet normal 0.49 0.42 0.76
outer loop
vertex -12.1 -52.8 64.5
vertex -12.1 -48.4 62.1
vertex -13.6 -52.5 65.3
endloop
endfacet
facet normal 0.83 0.12 0.54
outer loop
vertex -13.6 -52.5 65.3
vertex -12.1 -48.4 62.1
vertex -15.5 -51.4 68
endloop
endfacet
facet normal 0.88 -0.073 0.47
outer loop
vertex -15.5 -51.4 68
vertex -12.1 -48.4 62.1
vertex -15.5 -45.6 68.9
endloop
endfacet
facet normal 0.89 0.069 -0.44
outer loop
vertex -15.5 -51.4 68
vertex -15.5 -45.6 68.9
vertex -13.1 -49.2 73.2
endloop
endfacet
facet normal 0.45 -0.54 -0.71
outer loop
vertex -13.1 -49.2 73.2
vertex -15.5 -45.6 68.9
vertex -9.7 -44.4 71.7
endloop
endfacet
facet normal -0.059 -0.26 -0.96
outer loop
vertex -13.1 -49.2 73.2
vertex -9.7 -44.4 71.7
vertex -7.8 -49.3 72.9
endloop
endfacet
facet normal -0.6 -0.4 -0.7
outer loop
vertex -7.8 -49.3 72.9
vertex -9.7 -44.4 71.7
vertex -5.5 -45.6 68.8
endloop
endfacet
facet normal -0.71 -0.27 -0.65
outer loop
vertex -7.8 -49.3 72.9
vertex -5.5 -45.6 68.8
vertex -6 -50 71.2
endloop
endfacet
facet normal -0.94 -0.078 -0.34
outer loop
vertex -6 -50 71.2
vertex -5.5 -45.6 68.8
vertex -5.4 -50.7 69.7
endloop
endfacet
facet normal -0.96 0.028 0.26
outer loop
vertex -5.4 -50.7 69.7
vertex -5.5 -45.6 68.8
vertex -6.8 -52.7 64.8
endloop
endfacet
facet normal -0.99 0.13 0.09
outer loop
vertex -6.8 -52.7 64.8
vertex -5.5 -45.6 68.8
vertex -6.2 -47.6 64
endloop
endfacet
facet normal -0.32 0.18 0.93
outer loop
vertex -6.8 -52.7 64.8
vertex -6.2 -47.6 64
vertex -12.1 -48.4 62.1
endloop
endfacet
facet normal -0.059 -0.48 0.88
outer loop
vertex -12.1 48.4 62.1
vertex -6.8 52.7 64.8
vertex -12.1 52.8 64.5
endloop
endfacet
facet normal 0.49 -0.42 0.76
outer loop
vertex -12.1 48.4 62.1
vertex -12.1 52.8 64.5
vertex -13.6 52.5 65.3
endloop
endfacet
facet normal 0.83 -0.12 0.54
outer loop
vertex -12.1 48.4 62.1
vertex -13.6 52.5 65.3
vertex -15.5 51.4 68
endloop
endfacet
facet normal 0.88 0.073 0.47
outer loop
vertex -12.1 48.4 62.1
vertex -15.5 51.4 68
vertex -15.5 45.6 68.9
endloop
endfacet
facet normal 0.89 -0.069 -0.44
outer loop
vertex -15.5 45.6 68.9
vertex -15.5 51.4 68
vertex -13.1 49.2 73.2
endloop
endfacet
facet normal 0.45 0.54 -0.71
outer loop
vertex -15.5 45.6 68.9
vertex -13.1 49.2 73.2
vertex -9.7 44.4 71.7
endloop
endfacet
facet normal -0.059 0.26 -0.96
outer loop
vertex -9.7 44.4 71.7
vertex -13.1 49.2 73.2
vertex -7.8 49.3 72.9
endloop
endfacet
facet normal -0.6 0.4 -0.7
outer loop
vertex -9.7 44.4 71.7
vertex -7.8 49.3 72.9
vertex -5.5 45.6 68.8
endloop
endfacet
facet normal -0.71 0.27 -0.65
outer loop
vertex -5.5 45.6 68.8
vertex -7.8 49.3 72.9
vertex -6 50 71.2
endloop
endfacet
facet normal -0.94 0.078 -0.34
outer loop
vertex -5.5 45.6 68.8
vertex -6 50 71.2
vertex -5.4 50.7 69.7
endloop
endfacet
facet normal -0.96 -0.028 0.26
outer loop
vertex -5.5 45.6 68.8
vertex -5.4 50.7 69.7
vertex -6.8 52.7 64.8
endloop
endfacet
facet normal -0.99 -0.13 0.09
outer loop
vertex -5.5 45.6 68.8
vertex -6.8 52.7 64.8
vertex -6.2 47.6 64
endloop
endfacet
facet normal -0.32 -0.18 0.93
outer loop
vertex -6.2 47.6 64
vertex -6.8 52.7 64.8
vertex -12.1 48.4 62.1
endloop
endfacet
facet normal 0.18 -0.29 0.94
outer loop
vertex -10.4 100.8 84
vertex -12.1 105.5 85.8
vertex -12.1 100.7 84.3
endloop
endfacet
facet normal 0.51 -0.26 0.82
outer loop
vertex -12.1 100.7 84.3
vertex -12.1 105.5 85.8
vertex -13.6 100.3 85.1
endloop
endfacet
facet normal 0.78 -0.3 0.55
outer loop
vertex -13.6 100.3 85.1
vertex -12.1 105.5 85.8
vertex -14.7 99.8 86.4
endloop
endfacet
facet normal 0.88 -0.37 0.28
outer loop
vertex -14.7 99.8 86.4
vertex -12.1 105.5 85.8
vertex -15.5 102.6 92.6
endloop
endfacet
facet normal 0.92 -0.29 0.25
outer loop
vertex -14.7 99.8 86.4
vertex -15.5 102.6 92.6
vertex -15.3 99.2 87.9
endloop
endfacet
facet normal 1 0.037 0.016
outer loop
vertex -15.3 99.2 87.9
vertex -15.5 102.6 92.6
vertex -15.3 98.5 89.5
endloop
endfacet
facet normal 0.86 0.33 -0.39
outer loop
vertex -15.3 98.5 89.5
vertex -15.5 102.6 92.6
vertex -13.1 97 93.1
endloop
endfacet
facet normal 0.45 0.11 -0.89
outer loop
vertex -13.1 97 93.1
vertex -15.5 102.6 92.6
vertex -9.7 101.5 95.4
endloop
endfacet
facet normal -0.068 0.49 -0.87
outer loop
vertex -13.1 97 93.1
vertex -9.7 101.5 95.4
vertex -7.8 97.2 92.8
endloop
endfacet
facet normal -0.6 0.21 -0.78
outer loop
vertex -7.8 97.2 92.8
vertex -9.7 101.5 95.4
vertex -5.5 102.7 92.5
endloop
endfacet
facet normal -0.73 0.27 -0.63
outer loop
vertex -7.8 97.2 92.8
vertex -5.5 102.7 92.5
vertex -6 97.9 91
endloop
endfacet
facet normal -0.94 0.19 -0.3
outer loop
vertex -6 97.9 91
vertex -5.5 102.7 92.5
vertex -5.4 98.5 89.5
endloop
endfacet
facet normal -0.99 -0.087 0.089
outer loop
vertex -5.4 98.5 89.5
vertex -5.5 102.7 92.5
vertex -5.8 99.8 86.3
endloop
endfacet
facet normal -0.99 -0.11 0.099
outer loop
vertex -5.8 99.8 86.3
vertex -5.5 102.7 92.5
vertex -6.2 104.7 87.7
endloop
endfacet
facet normal -0.62 -0.26 0.74
outer loop
vertex -5.8 99.8 86.3
vertex -6.2 104.7 87.7
vertex -8.6 100.7 84.3
endloop
endfacet
facet normal -0.33 -0.49 0.81
outer loop
vertex -8.6 100.7 84.3
vertex -6.2 104.7 87.7
vertex -12.1 105.5 85.8
endloop
endfacet
facet normal -0.17 -0.41 0.9
outer loop
vertex -8.6 100.7 84.3
vertex -12.1 105.5 85.8
vertex -10.4 100.8 84
endloop
endfacet
facet normal -0.78 0.013 0.63
outer loop
vertex -10.9 -119.9 37.9
vertex -12.7 -120.9 35.7
vertex -11.2 -123.3 37.6
endloop
endfacet
facet normal -0.045 0.6 0.8
outer loop
vertex -14.3 -123.4 37.5
vertex -11.2 -123.3 37.6
vertex -12.7 -120.9 35.7
endloop
endfacet
facet normal 0.69 0.076 0.72
outer loop
vertex -12.7 -120.9 35.7
vertex -15.1 -119.9 37.9
vertex -14.3 -123.4 37.5
endloop
endfacet
facet normal 0.96 0.2 0.21
outer loop
vertex -15 -122.4 39.8
vertex -14.3 -123.4 37.5
vertex -15.1 -119.9 37.9
endloop
endfacet
facet normal 0.94 -0.17 -0.28
outer loop
vertex -15.1 -119.9 37.9
vertex -14.7 -119.5 39
vertex -15 -122.4 39.8
endloop
endfacet
facet normal 0.57 -0.27 -0.78
outer loop
vertex -14.7 -119.5 39
vertex -13.6 -119.2 39.7
vertex -15 -122.4 39.8
endloop
endfacet
facet normal 0.39 -0.2 -0.9
outer loop
vertex -12 -121.9 41
vertex -15 -122.4 39.8
vertex -13.6 -119.2 39.7
endloop
endfacet
facet normal 0 -0.43 -0.9
outer loop
vertex -13.6 -119.2 39.7
vertex -12.3 -119.2 39.7
vertex -12 -121.9 41
endloop
endfacet
facet normal -0.6 -0.4 -0.69
outer loop
vertex -12.3 -119.2 39.7
vertex -11.3 -119.5 39
vertex -12 -121.9 41
endloop
endfacet
facet normal -0.94 -0.0082 -0.34
outer loop
vertex -11.3 -119.5 39
vertex -10.9 -119.9 37.9
vertex -12 -121.9 41
endloop
endfacet
facet normal -0.96 0.11 -0.27
outer loop
vertex -11.2 -123.3 37.6
vertex -12 -121.9 41
vertex -10.9 -119.9 37.9
endloop
endfacet
facet normal -0.94 0.18 -0.28
outer loop
vertex -10.9 119.9 37.9
vertex -11.3 119.5 39
vertex -11.2 122.1 40.4
endloop
endfacet
facet normal -0.6 0.4 -0.69
outer loop
vertex -11.3 119.5 39
vertex -12.3 119.2 39.7
vertex -11.2 122.1 40.4
endloop
endfacet
facet normal 0 0.23 -0.97
outer loop
vertex -12.3 119.2 39.7
vertex -13.6 119.2 39.7
vertex -11.2 122.1 40.4
endloop
endfacet
facet normal 0.089 0.16 -0.98
outer loop
vertex -14.9 122.3 40.1
vertex -11.2 122.1 40.4
vertex -13.6 119.2 39.7
endloop
endfacet
facet normal 0.57 0.34 -0.75
outer loop
vertex -13.6 119.2 39.7
vertex -14.7 119.5 39
vertex -14.9 122.3 40.1
endloop
endfacet
facet normal 0.94 0.18 -0.28
outer loop
vertex -14.7 119.5 39
vertex -15.1 119.9 37.9
vertex -14.9 122.3 40.1
endloop
endfacet
facet normal 0.76 -0.47 0.44
outer loop
vertex -15.1 119.9 37.9
vertex -13.2 120.9 35.7
vertex -14.9 122.3 40.1
endloop
endfacet
facet normal 0.84 -0.33 0.43
outer loop
vertex -12.7 123.6 36.8
vertex -14.9 122.3 40.1
vertex -13.2 120.9 35.7
endloop
endfacet
facet normal -0.72 -0.15 0.68
outer loop
vertex -13.2 120.9 35.7
vertex -10.9 119.9 37.9
vertex -12.7 123.6 36.8
endloop
endfacet
facet normal -0.9 -0.37 0.22
outer loop
vertex -11.2 122.1 40.4
vertex -12.7 123.6 36.8
vertex -10.9 119.9 37.9
endloop
endfacet
facet normal 0.003 -0.37 -0.93
outer loop
vertex -11.1 -129.6 22.4
vertex -11.1 -126.8 21.3
vertex 20.4 -126.8 21.4
endloop
endfacet
facet normal 0.0031 -0.37 -0.93
outer loop
vertex -11.1 -129.6 22.4
vertex 20.4 -126.8 21.4
vertex 19 -129.6 22.5
endloop
endfacet
facet normal 0 -0.46 -0.89
outer loop
vertex -11.1 -79 1.4
vertex -9.3 -76.3 0
vertex 18.3 -79 1.4
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex 18.3 76.2 0.3
vertex -11.1 76.2 0.3
vertex -11.1 79 1.4
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex 18.3 76.2 0.3
vertex -11.1 79 1.4
vertex 18.3 79 1.4
endloop
endfacet
facet normal 0.0095 0.37 -0.93
outer loop
vertex 22.1 126.7 21.6
vertex -11.1 126.8 21.3
vertex -11.1 129.6 22.4
endloop
endfacet
facet normal 0 0.27 -0.96
outer loop
vertex 22.1 126.7 21.6
vertex -11.1 129.6 22.4
vertex 18.3 129.6 22.4
endloop
endfacet
facet normal 0.21 0.019 0.98
outer loop
vertex 3.9 -124.8 34
vertex 6.9 -121.8 33.3
vertex 0.3 -121.3 34.7
endloop
endfacet
facet normal 0.66 0.58 0.49
outer loop
vertex 3.9 -124.8 34
vertex 0.3 -121.3 34.7
vertex -0.8 -123 38.2
endloop
endfacet
facet normal 0.96 -0.068 0.27
outer loop
vertex -0.8 -123 38.2
vertex 0.3 -121.3 34.7
vertex -0.6 -119.8 38.3
endloop
endfacet
facet normal 0.95 -0.05 -0.31
outer loop
vertex -0.8 -123 38.2
vertex -0.6 -119.8 38.3
vertex 0.2 -118.8 40.6
endloop
endfacet
facet normal 0.97 -0.098 -0.23
outer loop
vertex -0.8 -123 38.2
vertex 0.2 -118.8 40.6
vertex 0.1 -121.7 41.4
endloop
endfacet
facet normal 0.8 -0.18 -0.56
outer loop
vertex 0.1 -121.7 41.4
vertex 0.2 -118.8 40.6
vertex 0.8 -121.4 42.3
endloop
endfacet
facet normal 0.58 -0.35 -0.74
outer loop
vertex 0.8 -121.4 42.3
vertex 0.2 -118.8 40.6
vertex 2.7 -120.8 43.5
endloop
endfacet
facet normal 0.47 -0.48 -0.74
outer loop
vertex 2.7 -120.8 43.5
vertex 0.2 -118.8 40.6
vertex 4.8 -117.8 42.9
endloop
endfacet
facet normal 0.072 -0.24 -0.97
outer loop
vertex 2.7 -120.8 43.5
vertex 4.8 -117.8 42.9
vertex 5.4 -120.8 43.7
endloop
endfacet
facet normal -0.4 -0.31 -0.86
outer loop
vertex 5.4 -120.8 43.7
vertex 4.8 -117.8 42.9
vertex 8.4 -121.3 42.5
endloop
endfacet
facet normal -0.62 -0.57 -0.54
outer loop
vertex 8.4 -121.3 42.5
vertex 4.8 -117.8 42.9
vertex 9.9 -119.5 38.9
endloop
endfacet
facet normal -0.94 0.18 -0.3
outer loop
vertex 8.4 -121.3 42.5
vertex 9.9 -119.5 38.9
vertex 9.7 -123.5 37.2
endloop
endfacet
facet normal -0.83 -0.18 0.52
outer loop
vertex 9.7 -123.5 37.2
vertex 9.9 -119.5 38.9
vertex 6.9 -121.8 33.3
endloop
endfacet
facet normal -0.48 0.62 0.62
outer loop
vertex 9.7 -123.5 37.2
vertex 6.9 -121.8 33.3
vertex 3.9 -124.8 34
endloop
endfacet
facet normal -0.62 0.05 0.79
outer loop
vertex 7.8 124.4 35
vertex 4.8 122 32.8
vertex 9.9 120.4 36.9
endloop
endfacet
facet normal -0.9 -0.41 0.12
outer loop
vertex 7.8 124.4 35
vertex 9.9 120.4 36.9
vertex 9.7 122 40.8
endloop
endfacet
facet normal -0.84 0.49 -0.24
outer loop
vertex 9.7 122 40.8
vertex 9.9 120.4 36.9
vertex 6.9 118.1 42.5
endloop
endfacet
facet normal -0.49 -0.029 -0.87
outer loop
vertex 9.7 122 40.8
vertex 6.9 118.1 42.5
vertex 3.9 120.6 44.1
endloop
endfacet
facet normal 0.2 0.69 -0.7
outer loop
vertex 3.9 120.6 44.1
vertex 6.9 118.1 42.5
vertex 0.3 118.6 41.1
endloop
endfacet
facet normal 0.58 0.15 -0.8
outer loop
vertex 3.9 120.6 44.1
vertex 0.3 118.6 41.1
vertex 0.2 121.6 41.6
endloop
endfacet
facet normal 0.93 0.091 -0.36
outer loop
vertex 0.2 121.6 41.6
vertex 0.3 118.6 41.1
vertex -0.4 122.2 40.2
endloop
endfacet
facet normal 0.98 0.18 -0.047
outer loop
vertex -0.4 122.2 40.2
vertex 0.3 118.6 41.1
vertex -0.6 122.9 38.7
endloop
endfacet
facet normal 0.97 0.089 -0.21
outer loop
vertex -0.6 122.9 38.7
vertex 0.3 118.6 41.1
vertex -0.6 120.1 37.5
endloop
endfacet
facet normal 0.93 -0.15 0.34
outer loop
vertex -0.6 122.9 38.7
vertex -0.6 120.1 37.5
vertex 0.9 124.3 35.2
endloop
endfacet
facet normal 0.95 -0.21 0.24
outer loop
vertex 0.9 124.3 35.2
vertex -0.6 120.1 37.5
vertex 0.2 121.1 35.2
endloop
endfacet
facet normal 0.48 -0.1 0.87
outer loop
vertex 0.9 124.3 35.2
vertex 0.2 121.1 35.2
vertex 4.8 122 32.8
endloop
endfacet
facet normal 0.031 -0.7 0.72
outer loop
vertex 0.9 124.3 35.2
vertex 4.8 122 32.8
vertex 7.8 124.4 35
endloop
endfacet
facet normal -0.38 -0.067 0.92
outer loop
vertex 15.3 -30 125.8
vertex 8.7 -30 123.1
vertex 14.9 -36 125.2
endloop
endfacet
facet normal -0.29 0.04 0.96
outer loop
vertex 8.2 -36 123.2
vertex 14.9 -36 125.2
vertex 8.7 -30 123.1
endloop
endfacet
facet normal 0.63 -0.04 0.77
outer loop
vertex 8.7 -30 123.1
vertex 3.3 -30 127.5
vertex 8.2 -36 123.2
endloop
endfacet
facet normal 0.7 0.06 0.71
outer loop
vertex 3.1 -36 128.2
vertex 8.2 -36 123.2
vertex 3.3 -30 127.5
endloop
endfacet
facet normal 0.86 -0.088 -0.5
outer loop
vertex 3.3 -30 127.5
vertex 8 -30 135.5
vertex 3.1 -36 128.2
endloop
endfacet
facet normal 0.79 0.083 -0.6
outer loop
vertex 8.7 -36 135.6
vertex 3.1 -36 128.2
vertex 8 -30 135.5
endloop
endfacet
facet normal -0.39 -0.061 -0.92
outer loop
vertex 8 -30 135.5
vertex 14.6 -30 132.7
vertex 8.7 -36 135.6
endloop
endfacet
facet normal -0.46 0.021 -0.89
outer loop
vertex 14.9 -36 132.4
vertex 8.7 -36 135.6
vertex 14.6 -30 132.7
endloop
endfacet
facet normal -0.99 -0.045 -0.1
outer loop
vertex 14.6 -30 132.7
vertex 15.3 -30 125.8
vertex 14.9 -36 132.4
endloop
endfacet
facet normal -1 0.067 0
outer loop
vertex 14.9 -36 125.2
vertex 14.9 -36 132.4
vertex 15.3 -30 125.8
endloop
endfacet
facet normal -0.38 -0.067 0.92
outer loop
vertex 15.3 36 125.8
vertex 8.7 36 123.1
vertex 14.9 30 125.2
endloop
endfacet
facet normal -0.29 0.04 0.96
outer loop
vertex 8.2 30 123.2
vertex 14.9 30 125.2
vertex 8.7 36 123.1
endloop
endfacet
facet normal 0.63 -0.04 0.77
outer loop
vertex 8.7 36 123.1
vertex 3.3 36 127.5
vertex 8.2 30 123.2
endloop
endfacet
facet normal 0.7 0.06 0.71
outer loop
vertex 3.1 30 128.2
vertex 8.2 30 123.2
vertex 3.3 36 127.5
endloop
endfacet
facet normal 0.86 -0.088 -0.5
outer loop
vertex 3.3 36 127.5
vertex 8 36 135.5
vertex 3.1 30 128.2
endloop
endfacet
facet normal 0.79 0.083 -0.6
outer loop
vertex 8.7 30 135.6
vertex 3.1 30 128.2
vertex 8 36 135.5
endloop
endfacet
facet normal -0.39 -0.061 -0.92
outer loop
vertex 8 36 135.5
vertex 14.6 36 132.7
vertex 8.7 30 135.6
endloop
endfacet
facet normal -0.46 0.021 -0.89
outer loop
vertex 14.9 30 132.4
vertex 8.7 30 135.6
vertex 14.6 36 132.7
endloop
endfacet
facet normal -0.99 -0.045 -0.1
outer loop
vertex 14.6 36 132.7
vertex 15.3 36 125.8
vertex 14.9 30 132.4
endloop
endfacet
facet normal -1 0.067 0
outer loop
vertex 14.9 30 125.2
vertex 14.9 30 132.4
vertex 15.3 36 125.8
endloop
endfacet
facet normal 0.32 -0.48 -0.81
outer loop
vertex 24.7 -128.8 24.3
vertex 19 -129.6 22.5
vertex 20.4 -126.8 21.4
endloop
endfacet
facet normal 0.49 -0.19 -0.85
outer loop
vertex 20.4 -126.8 21.4
vertex 25.8 -125.6 24.2
vertex 24.7 -128.8 24.3
endloop
endfacet
facet normal 0.81 -0.3 -0.5
outer loop
vertex 27.3 -127.4 27.7
vertex 24.7 -128.8 24.3
vertex 25.8 -125.6 24.2
endloop
endfacet
facet normal 0.035 -0.15 -0.99
outer loop
vertex -9.3 -76.3 0
vertex 23.3 -75.9 1.1
vertex 18.3 -79 1.4
endloop
endfacet
facet normal 0 -0.096 -1
outer loop
vertex 19 -79 1.4
vertex 18.3 -79 1.4
vertex 23.3 -75.9 1.1
endloop
endfacet
facet normal 0.25 -0.44 -0.86
outer loop
vertex 21.9 -78.7 2.1
vertex 19 -79 1.4
vertex 23.3 -75.9 1.1
endloop
endfacet
facet normal 0.54 -0.51 -0.67
outer loop
vertex 26.1 -77.7 4.7
vertex 21.9 -78.7 2.1
vertex 23.3 -75.9 1.1
endloop
endfacet
facet normal 0.76 -0.092 -0.64
outer loop
vertex 23.3 -75.9 1.1
vertex 27.3 -74 5.6
vertex 26.1 -77.7 4.7
endloop
endfacet
facet normal 0 0.37 -0.93
outer loop
vertex 18.3 79 1.4
vertex 19 79 1.4
vertex 18.3 76.2 0.3
endloop
endfacet
facet normal 0.11 0.34 -0.93
outer loop
vertex 21.2 76.1 0.6
vertex 18.3 76.2 0.3
vertex 19 79 1.4
endloop
endfacet
facet normal 0.25 0.43 -0.87
outer loop
vertex 19 79 1.4
vertex 21.9 78.7 2.1
vertex 21.2 76.1 0.6
endloop
endfacet
facet normal 0.53 0.31 -0.79
outer loop
vertex 21.9 78.7 2.1
vertex 25.9 77.8 4.4
vertex 21.2 76.1 0.6
endloop
endfacet
facet normal 0.49 0.4 -0.78
outer loop
vertex 24.5 75.4 2.3
vertex 21.2 76.1 0.6
vertex 25.9 77.8 4.4
endloop
endfacet
facet normal 0.73 0.16 -0.67
outer loop
vertex 26.5 74.6 4.3
vertex 24.5 75.4 2.3
vertex 25.9 77.8 4.4
endloop
endfacet
facet normal 0.87 0.18 -0.45
outer loop
vertex 27.3 74 5.6
vertex 26.5 74.6 4.3
vertex 25.9 77.8 4.4
endloop
endfacet
facet normal 0.17 0.46 -0.87
outer loop
vertex 18.3 129.6 22.4
vertex 23.3 129.3 23.2
vertex 22.1 126.7 21.6
endloop
endfacet
facet normal 0.67 0.14 -0.73
outer loop
vertex 26.7 125.1 25.5
vertex 22.1 126.7 21.6
vertex 23.3 129.3 23.2
endloop
endfacet
facet normal 0.77 0.32 -0.55
outer loop
vertex 23.3 129.3 23.2
vertex 27.3 127.4 27.7
vertex 26.7 125.1 25.5
endloop
endfacet
facet normal -0.2 0.27 0.94
outer loop
vertex 24 -120.4 36.8
vertex 20.9 -120.6 36.2
vertex 23.8 -123.3 37.6
endloop
endfacet
facet normal -0.043 0.42 0.91
outer loop
vertex 20.7 -123.4 37.5
vertex 23.8 -123.3 37.6
vertex 20.9 -120.6 36.2
endloop
endfacet
facet normal 0.88 0.15 0.46
outer loop
vertex 20.9 -120.6 36.2
vertex 19.9 -119.9 37.9
vertex 20.7 -123.4 37.5
endloop
endfacet
facet normal 0.9 0.16 0.41
outer loop
vertex 19.9 -122.7 39
vertex 20.7 -123.4 37.5
vertex 19.9 -119.9 37.9
endloop
endfacet
facet normal 0.78 -0.23 -0.58
outer loop
vertex 19.9 -119.9 37.9
vertex 21.8 -119 40.1
vertex 19.9 -122.7 39
endloop
endfacet
facet normal 0.71 -0.16 -0.68
outer loop
vertex 22.3 -121.8 41.3
vertex 19.9 -122.7 39
vertex 21.8 -119 40.1
endloop
endfacet
facet normal -0.84 -0.33 -0.42
outer loop
vertex 21.8 -119 40.1
vertex 24 -120.4 36.8
vertex 22.3 -121.8 41.3
endloop
endfacet
facet normal -0.93 -0.036 -0.36
outer loop
vertex 23.8 -123.3 37.6
vertex 22.3 -121.8 41.3
vertex 24 -120.4 36.8
endloop
endfacet
facet normal -0.69 -0.0036 -0.72
outer loop
vertex 21.9 121.9 41
vertex 24.4 122.9 38.6
vertex 24 119.5 39
endloop
endfacet
facet normal -0.21 0.51 -0.83
outer loop
vertex 24 119.5 39
vertex 20.9 119.2 39.6
vertex 21.9 121.9 41
endloop
endfacet
facet normal 0.81 0.0034 -0.59
outer loop
vertex 19.8 123.1 38.1
vertex 21.9 121.9 41
vertex 20.9 119.2 39.6
endloop
endfacet
facet normal 0.87 0.058 -0.49
outer loop
vertex 20.9 119.2 39.6
vertex 19.9 119.9 37.9
vertex 19.8 123.1 38.1
endloop
endfacet
facet normal 0.76 -0.017 0.65
outer loop
vertex 19.9 119.9 37.9
vertex 21.8 120.9 35.7
vertex 19.8 123.1 38.1
endloop
endfacet
facet normal -0.1 -0.77 0.62
outer loop
vertex 24.4 122.9 38.6
vertex 19.8 123.1 38.1
vertex 21.8 120.9 35.7
endloop
endfacet
facet normal -0.79 0.16 0.59
outer loop
vertex 21.8 120.9 35.7
vertex 24 119.5 39
vertex 24.4 122.9 38.6
endloop
endfacet
facet normal -0.96 -0.071 -0.25
outer loop
vertex 30 -118.5 41.4
vertex 27.6 -114.8 49.5
vertex 27.8 -113.6 48.4
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 27.6 -114.8 49.5
vertex 30 -118.5 41.4
vertex 22.7 -108.1 66.4
endloop
endfacet
facet normal -0.97 -0.098 -0.24
outer loop
vertex 30 -118.5 41.4
vertex 27.8 -113.6 48.4
vertex 30 -70.6 21.5
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 30 -70.6 21.5
vertex 27.8 -113.6 48.4
vertex 27.8 -70.3 30.3
endloop
endfacet
facet normal -0.96 -0.11 -0.24
outer loop
vertex 30 -70.6 21.5
vertex 27.8 -70.3 30.3
vertex 27.7 -68.4 29.8
endloop
endfacet
facet normal -0.97 -0.11 -0.24
outer loop
vertex 30 -70.6 21.5
vertex 27.7 -68.4 29.8
vertex 27.6 -67.5 29.8
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 27.6 -114.8 49.5
vertex 22.7 -108.1 66.4
vertex 27.6 -67.5 29.8
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 27.6 -67.5 29.8
vertex 22.7 -108.1 66.4
vertex 22.7 -60.3 46.5
endloop
endfacet
facet normal -0.96 -0.071 -0.25
outer loop
vertex 30 -70.6 21.5
vertex 27.6 -67.5 29.8
vertex 22.7 -60.3 46.5
endloop
endfacet
facet normal -0.26 0.37 0.89
outer loop
vertex 22.7 -108.1 66.4
vertex 27.5 -59.8 47.7
vertex 22.7 -60.3 46.5
endloop
endfacet
facet normal -0.26 0.37 0.89
outer loop
vertex 22.7 -108.1 66.4
vertex 27.5 -107.6 67.6
vertex 27.5 -59.8 47.7
endloop
endfacet
facet normal -0.26 -0.37 0.89
outer loop
vertex 27.5 59.8 47.7
vertex 22.7 108.1 66.4
vertex 22.7 60.3 46.5
endloop
endfacet
facet normal -0.26 -0.37 0.89
outer loop
vertex 27.5 59.8 47.7
vertex 27.5 107.6 67.6
vertex 22.7 108.1 66.4
endloop
endfacet
facet normal -0.97 0.098 -0.24
outer loop
vertex 27.7 68.1 29.8
vertex 27.8 70.3 30.3
vertex 30 70.6 21.5
endloop
endfacet
facet normal -0.96 0.13 -0.23
outer loop
vertex 22.7 60.3 46.5
vertex 27.7 68.1 29.8
vertex 30 70.6 21.5
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 27.7 68.1 29.8
vertex 22.7 60.3 46.5
vertex 22.7 108.1 66.4
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 30 70.6 21.5
vertex 27.8 70.3 30.3
vertex 27.8 113.6 48.4
endloop
endfacet
facet normal -0.97 0.099 -0.24
outer loop
vertex 27.7 68.1 29.8
vertex 22.7 108.1 66.4
vertex 27.6 114.8 49.5
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 27.6 114.8 49.5
vertex 22.7 108.1 66.4
vertex 30 118.5 41.4
endloop
endfacet
facet normal -0.96 0.071 -0.25
outer loop
vertex 27.8 113.6 48.4
vertex 27.6 114.8 49.5
vertex 30 118.5 41.4
endloop
endfacet
facet normal -0.97 0.098 -0.24
outer loop
vertex 30 70.6 21.5
vertex 27.8 113.6 48.4
vertex 30 118.5 41.4
endloop
endfacet
facet normal 0.9 -0.09 -0.43
outer loop
vertex 32.1 -122.1 36.6
vertex 27.3 -127.4 27.7
vertex 25.8 -125.6 24.2
endloop
endfacet
facet normal 0.9 -0.2 -0.38
outer loop
vertex 32.1 -71.5 15.6
vertex 26.1 -77.7 4.7
vertex 27.3 -74 5.6
endloop
endfacet
facet normal 0.9 0.21 -0.38
outer loop
vertex 25.9 77.8 4.4
vertex 32.1 71.5 15.6
vertex 27.3 74 5.6
endloop
endfacet
facet normal 0.9 0.15 -0.4
outer loop
vertex 27.3 127.4 27.7
vertex 32.1 122.1 36.6
vertex 26.7 125.1 25.5
endloop
endfacet
facet normal 0.95 0.12 0.28
outer loop
vertex 27.5 -107.6 67.6
vertex 27.6 -59.9 47.4
vertex 27.5 -59.8 47.7
endloop
endfacet
facet normal 0.98 0.084 0.2
outer loop
vertex 27.5 -107.6 67.6
vertex 27.6 -107.8 67.2
vertex 27.6 -59.9 47.4
endloop
endfacet
facet normal 0.95 -0.12 0.28
outer loop
vertex 27.6 59.9 47.4
vertex 27.5 107.6 67.6
vertex 27.5 59.8 47.7
endloop
endfacet
facet normal 0.98 -0.084 0.2
outer loop
vertex 27.6 59.9 47.4
vertex 27.6 107.8 67.2
vertex 27.5 107.6 67.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.8 49.5
vertex 27.6 -67.5 29.8
vertex 27.6 -68 29.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.8 49.5
vertex 27.6 -68 29.8
vertex 27.6 -114.5 49.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.5 49.1
vertex 27.6 -68 29.8
vertex 27.6 -70.3 30.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.5 49.1
vertex 27.6 -70.3 30.3
vertex 27.6 -112.6 47.8
endloop
endfacet
facet normal 0.83 -0.44 -0.33
outer loop
vertex 27.6 -114.5 49.1
vertex 27.8 -113.6 48.4
vertex 27.6 -114.8 49.5
endloop
endfacet
facet normal -0.33 -0.53 -0.78
outer loop
vertex 27.6 -114.5 49.1
vertex 27.6 -112.6 47.8
vertex 27.8 -113.6 48.4
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex 27.6 -112.6 47.8
vertex 27.6 -70.3 30.3
vertex 27.8 -70.3 30.3
endloop
endfacet
facet normal 0.64 -0.3 -0.71
outer loop
vertex 27.6 -112.6 47.8
vertex 27.8 -70.3 30.3
vertex 27.8 -113.6 48.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -85.4 121
vertex 27.6 -37.6 101.2
vertex 27.6 -59.9 47.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -85.4 121
vertex 27.6 -59.9 47.4
vertex 27.6 -107.8 67.2
endloop
endfacet
facet normal -0.044 0.048 1
outer loop
vertex 27.6 -82.1 123.9
vertex 27.6 -84.2 124
vertex 31.6 -82.6 124.1
endloop
endfacet
facet normal -0.31 0.75 0.58
outer loop
vertex 27.6 -84.2 124
vertex 28.1 -84.3 124.4
vertex 31.6 -82.6 124.1
endloop
endfacet
facet normal 0.2 -0.24 0.95
outer loop
vertex 28.1 -84.3 124.4
vertex 31.6 -87 123
vertex 31.6 -82.6 124.1
endloop
endfacet
facet normal -0.2 -0.64 0.74
outer loop
vertex 28.1 -84.3 124.4
vertex 28.1 -89 120.3
vertex 31.6 -87 123
endloop
endfacet
facet normal 0 -0.8 0.6
outer loop
vertex 28.1 -89 120.3
vertex 31.6 -89 120.3
vertex 31.6 -87 123
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -84.3 123.8
vertex 27.6 -84.2 124
vertex 27.6 -82.1 123.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -84.3 123.8
vertex 27.6 -82.1 123.9
vertex 27.6 -68.5 118.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -84.3 123.8
vertex 27.6 -68.5 118.3
vertex 27.6 -36.4 103.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.4 103.9
vertex 27.6 -68.5 118.3
vertex 27.6 -36.1 104.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.9
vertex 27.6 -68.5 118.3
vertex 27.6 -36 120
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36 120
vertex 27.6 -68.5 118.3
vertex 27.6 -36 138.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.9
vertex 27.6 -36 120
vertex 27.6 -35.9 119.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36 138.2
vertex 27.6 -68.5 118.3
vertex 27.6 -35.9 139.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.9
vertex 27.6 -35.9 119.2
vertex 27.6 -35 117.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -35.9 139.1
vertex 27.6 -68.5 118.3
vertex 27.6 -35 140.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.9
vertex 27.6 -35 117.8
vertex 27.6 -33.5 117.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.9
vertex 27.6 -33.5 117.2
vertex 27.6 -33.3 103.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -33.5 117.2
vertex 27.6 -33.1 117.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -33.1 117.1
vertex 27.6 -32.9 117.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -32.9 117.1
vertex 27.6 -31.7 117.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -31.7 117.4
vertex 27.6 -30.5 118.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -30.5 118.5
vertex 27.6 -30 120
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -30 138.2
vertex 27.6 -30.5 139.8
vertex 27.6 -20.7 111
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -30 120
vertex 27.6 -30 138.2
vertex 27.6 -20.7 111
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103.7
vertex 27.6 -30 120
vertex 27.6 -20.7 111
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -34.7 100.2
vertex 27.6 -33.3 103.7
vertex 27.6 -20.7 111
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -20.7 111
vertex 27.6 -30.5 139.8
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -30.5 139.8
vertex 27.6 -31.7 140.9
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -31.7 140.9
vertex 27.6 -32.9 141.1
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -32.9 141.1
vertex 27.6 -33.1 141.1
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.1 141.1
vertex 27.6 -33.5 141.1
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.5 141.1
vertex 27.6 -35 140.4
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -35 140.4
vertex 27.6 -68.5 118.3
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 -34.7 100.2
vertex 27.6 -20.7 111
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -20.7 111
vertex 27.6 -20.7 164.1
vertex 27.6 -15.4 115.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 -20.7 164.1
vertex 27.6 -11.1 173.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 -11.1 173.4
vertex 27.6 14.8 178.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 14.8 178.3
vertex 27.6 -11.1 173.4
vertex 27.6 17.8 194.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 17.8 194.5
vertex 27.6 -11.1 173.4
vertex 27.6 24.8 207.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 14.8 178.3
vertex 27.6 21.7 168.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 21.7 168.3
vertex 27.6 26.7 165.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 17.8 194.5
vertex 27.6 24.8 207.3
vertex 27.6 32.1 202.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 26.7 165.4
vertex 27.6 30 120
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30 120
vertex 27.6 26.7 165.4
vertex 27.6 30 138.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 30 120
vertex 27.6 30.1 119.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30 138.2
vertex 27.6 26.7 165.4
vertex 27.6 30.1 139.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30.1 139.1
vertex 27.6 26.7 165.4
vertex 27.6 30.7 164.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 30.1 119.2
vertex 27.6 31 117.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30.1 139.1
vertex 27.6 30.7 164.3
vertex 27.6 31 140.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 31 117.8
vertex 27.6 32.5 117.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 31 140.4
vertex 27.6 30.7 164.3
vertex 27.6 32.5 141.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 32.5 117.2
vertex 27.6 32.9 117.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 32.5 141.1
vertex 27.6 30.7 164.3
vertex 27.6 32.9 141.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 32.9 117.1
vertex 27.6 33.1 117.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 32.9 141.1
vertex 27.6 30.7 164.3
vertex 27.6 33.1 141.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 33.1 141.1
vertex 27.6 30.7 164.3
vertex 27.6 34.3 140.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 34.3 140.9
vertex 27.6 30.7 164.3
vertex 27.6 34.8 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 33.1 117.1
vertex 27.6 34.3 117.4
vertex 27.6 35 115.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 33.1 117.1
vertex 27.6 35 115.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35 115.1
vertex 27.6 34.3 117.4
vertex 27.6 35.5 118.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 34.3 140.9
vertex 27.6 34.8 164.1
vertex 27.6 35.5 139.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35 115.1
vertex 27.6 35.5 118.5
vertex 27.6 35.8 116
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.8 116
vertex 27.6 35.5 118.5
vertex 27.6 36 120
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.5 139.8
vertex 27.6 34.8 164.1
vertex 27.6 36 138.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36.4 103.9
vertex 27.6 36.4 104.1
vertex 27.6 37.6 105.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36 138.2
vertex 27.6 34.8 164.1
vertex 27.6 38.9 164.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36 120
vertex 27.6 36 138.2
vertex 27.6 38.9 164.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.8 116
vertex 27.6 36 120
vertex 27.6 38.9 164.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36.4 103.9
vertex 27.6 37.6 105.3
vertex 27.6 39.8 106.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.8 116
vertex 27.6 38.9 164.8
vertex 27.6 39.8 106.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 32.1 202.6
vertex 27.6 24.8 207.3
vertex 27.6 45.8 205.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 39.8 106.4
vertex 27.6 38.9 164.8
vertex 27.6 48.4 170.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 32.1 202.6
vertex 27.6 45.8 205.7
vertex 27.6 47.6 197
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 39.8 106.4
vertex 27.6 48.4 170.1
vertex 27.6 53.1 183.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 47.6 197
vertex 27.6 45.8 205.7
vertex 27.6 53.1 183.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 53.1 183.7
vertex 27.6 45.8 205.7
vertex 27.6 57.1 192.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 39.8 106.4
vertex 27.6 53.1 183.7
vertex 27.6 57.1 192.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 39.8 106.4
vertex 27.6 57.1 192.6
vertex 27.6 80.9 123.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36.4 103.9
vertex 27.6 39.8 106.4
vertex 27.6 80.9 123.5
endloop
endfacet
facet normal -0.86 0.21 -0.47
outer loop
vertex 27.6 36.4 103.9
vertex 27.6 80.9 123.5
vertex 27.9 84.4 124.5
endloop
endfacet
facet normal -0.79 -0.24 0.57
outer loop
vertex 27.6 36.4 103.9
vertex 27.9 84.4 124.5
vertex 27.6 84.2 124
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36.4 103.9
vertex 27.6 84.2 124
vertex 27.6 84.3 123.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -68.5 118.3
vertex 27.6 -11.1 173.4
vertex 27.6 -20.7 164.1
endloop
endfacet
facet normal -0.011 0.38 0.92
outer loop
vertex 27.6 -82.1 123.9
vertex 31.6 -67.9 118.1
vertex 27.6 -68.5 118.3
endloop
endfacet
facet normal 0.00094 0.38 0.93
outer loop
vertex 27.6 -82.1 123.9
vertex 31.6 -82.6 124.1
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 0 -0.25 -0.97
outer loop
vertex 27.6 -70.3 30.3
vertex 27.7 -68.4 29.8
vertex 27.8 -70.3 30.3
endloop
endfacet
facet normal -0.65 -0.16 -0.74
outer loop
vertex 27.6 -70.3 30.3
vertex 27.6 -68 29.8
vertex 27.7 -68.4 29.8
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.6 -68 29.8
vertex 27.6 -67.5 29.8
vertex 27.7 -68.4 29.8
endloop
endfacet
facet normal 0.14 -0.69 0.71
outer loop
vertex 27.6 -68.5 118.3
vertex 31.6 -67.9 118.1
vertex 27.6 -11.1 173.4
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex 27.6 -34.7 100.2
vertex 27.6 -15.4 115.1
vertex 28.1 -34.7 100.2
endloop
endfacet
facet normal 0.0072 0.61 -0.79
outer loop
vertex 28.1 -34.7 100.2
vertex 27.6 -15.4 115.1
vertex 31.6 -35 100
endloop
endfacet
facet normal 0.0057 0.6 -0.8
outer loop
vertex 28.1 -35.1 99.9
vertex 28.1 -34.7 100.2
vertex 31.6 -35 100
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex 31.6 -35 100
vertex 27.6 -15.4 115.1
vertex 31.6 -15.4 115.1
endloop
endfacet
facet normal 0.1 0 -1
outer loop
vertex 27.6 -15.4 115.1
vertex 27.6 35 115.1
vertex 31.6 35.7 115.5
endloop
endfacet
facet normal 0 0.0078 -1
outer loop
vertex 27.6 -15.4 115.1
vertex 31.6 35.7 115.5
vertex 31.6 -15.4 115.1
endloop
endfacet
facet normal -0.26 -0.66 0.7
outer loop
vertex 27.6 -11.1 173.4
vertex 31.6 19.3 203.6
vertex 27.6 24.8 207.3
endloop
endfacet
facet normal -0.07 -0.7 0.71
outer loop
vertex 27.6 -11.1 173.4
vertex 31.6 -67.9 118.1
vertex 31.6 19.3 203.6
endloop
endfacet
facet normal 0.28 -0.91 0.31
outer loop
vertex 27.6 53.1 183.7
vertex 27.6 48.4 170.1
vertex 31.6 53.2 180.4
endloop
endfacet
facet normal -0.17 -0.87 0.47
outer loop
vertex 31.6 47.4 169.7
vertex 31.6 53.2 180.4
vertex 27.6 48.4 170.1
endloop
endfacet
facet normal -0.041 -0.51 0.86
outer loop
vertex 31.6 38.4 164.4
vertex 31.6 47.4 169.7
vertex 27.6 48.4 170.1
endloop
endfacet
facet normal 0.026 -0.49 0.87
outer loop
vertex 27.6 48.4 170.1
vertex 27.6 38.9 164.8
vertex 31.6 38.4 164.4
endloop
endfacet
facet normal 0.077 -0.17 0.98
outer loop
vertex 27.6 38.9 164.8
vertex 27.6 34.8 164.1
vertex 31.6 38.4 164.4
endloop
endfacet
facet normal -0.12 0.048 0.99
outer loop
vertex 27.6 34.8 164.1
vertex 27.6 30.7 164.3
vertex 31.6 38.4 164.4
endloop
endfacet
facet normal -0.24 0.11 0.96
outer loop
vertex 31.6 24.1 166.1
vertex 31.6 38.4 164.4
vertex 27.6 30.7 164.3
endloop
endfacet
facet normal 0.0036 0.27 0.96
outer loop
vertex 27.6 30.7 164.3
vertex 27.6 26.7 165.4
vertex 31.6 24.1 166.1
endloop
endfacet
facet normal 0.17 0.49 0.85
outer loop
vertex 27.6 26.7 165.4
vertex 27.6 21.7 168.3
vertex 31.6 24.1 166.1
endloop
endfacet
facet normal -0.18 0.81 0.56
outer loop
vertex 27.6 21.7 168.3
vertex 27.6 14.8 178.3
vertex 31.6 24.1 166.1
endloop
endfacet
facet normal -0.11 0.81 0.58
outer loop
vertex 31.6 14.5 179.5
vertex 31.6 24.1 166.1
vertex 27.6 14.8 178.3
endloop
endfacet
facet normal 0.13 0.98 -0.18
outer loop
vertex 27.6 14.8 178.3
vertex 27.6 17.8 194.5
vertex 31.6 14.5 179.5
endloop
endfacet
facet normal -0.13 0.96 -0.25
outer loop
vertex 31.6 18.6 195.5
vertex 31.6 14.5 179.5
vertex 27.6 17.8 194.5
endloop
endfacet
facet normal 0.12 0.49 -0.86
outer loop
vertex 27.6 17.8 194.5
vertex 27.6 32.1 202.6
vertex 31.6 18.6 195.5
endloop
endfacet
facet normal -0.11 0.44 -0.89
outer loop
vertex 31.6 33.3 202.7
vertex 31.6 18.6 195.5
vertex 27.6 32.1 202.6
endloop
endfacet
facet normal 0.12 -0.34 -0.93
outer loop
vertex 27.6 32.1 202.6
vertex 27.6 47.6 197
vertex 31.6 33.3 202.7
endloop
endfacet
facet normal -0.1 -0.39 -0.91
outer loop
vertex 31.6 48.4 196.2
vertex 31.6 33.3 202.7
vertex 27.6 47.6 197
endloop
endfacet
facet normal 0.11 -0.92 -0.38
outer loop
vertex 27.6 47.6 197
vertex 27.6 53.1 183.7
vertex 31.6 48.4 196.2
endloop
endfacet
facet normal -0.21 -0.94 -0.28
outer loop
vertex 31.6 53.2 180.4
vertex 31.6 48.4 196.2
vertex 27.6 53.1 183.7
endloop
endfacet
facet normal 0.32 -0.36 0.88
outer loop
vertex 27.6 24.8 207.3
vertex 31.6 19.3 203.6
vertex 31.6 30.5 208.2
endloop
endfacet
facet normal -0.32 0.072 0.95
outer loop
vertex 31.6 30.5 208.2
vertex 27.6 45.8 205.7
vertex 27.6 24.8 207.3
endloop
endfacet
facet normal 0.14 0.2 0.97
outer loop
vertex 31.6 30.5 208.2
vertex 31.6 47.3 204.8
vertex 27.6 45.8 205.7
endloop
endfacet
facet normal -0.064 0.75 -0.66
outer loop
vertex 31.6 35.7 115.5
vertex 27.6 35 115.1
vertex 27.6 35.8 116
endloop
endfacet
facet normal -0.035 -0.71 0.71
outer loop
vertex 27.6 37.6 105.3
vertex 27.6 36.4 104.1
vertex 31.6 37.3 105.2
endloop
endfacet
facet normal 0.04 -0.84 0.54
outer loop
vertex 27.6 36.4 104.1
vertex 28.1 35.2 102.2
vertex 31.6 37.3 105.2
endloop
endfacet
facet normal 0.14 -0.88 0.45
outer loop
vertex 28.1 35.2 102.2
vertex 31.6 34.9 100.5
vertex 31.6 37.3 105.2
endloop
endfacet
facet normal -0.13 -0.99 -0.099
outer loop
vertex 28.1 35.2 102.2
vertex 28.1 35.6 98.2
vertex 31.6 34.9 100.5
endloop
endfacet
facet normal -0.071 -0.92 -0.38
outer loop
vertex 31.6 35.7 115.5
vertex 27.6 35.8 116
vertex 27.6 39.8 106.4
endloop
endfacet
facet normal 0 -0.91 -0.41
outer loop
vertex 31.6 35.7 115.5
vertex 27.6 39.8 106.4
vertex 31.6 39.8 106.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 59.9 47.4
vertex 27.6 37.6 101.2
vertex 27.6 85.4 121
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 59.9 47.4
vertex 27.6 85.4 121
vertex 27.6 107.8 67.2
endloop
endfacet
facet normal -0.011 -0.45 0.89
outer loop
vertex 31.6 37.3 105.2
vertex 27.6 39.8 106.4
vertex 27.6 37.6 105.3
endloop
endfacet
facet normal 0 -0.43 0.9
outer loop
vertex 31.6 37.3 105.2
vertex 31.6 39.8 106.4
vertex 27.6 39.8 106.4
endloop
endfacet
facet normal -0.14 0.75 0.65
outer loop
vertex 31.6 47.3 204.8
vertex 27.6 57.1 192.6
vertex 27.6 45.8 205.7
endloop
endfacet
facet normal 0.13 0.79 0.59
outer loop
vertex 31.6 47.3 204.8
vertex 31.6 57.2 191.6
vertex 27.6 57.1 192.6
endloop
endfacet
facet normal 0.058 0.94 0.33
outer loop
vertex 31.6 57.2 191.6
vertex 27.6 80.9 123.5
vertex 27.6 57.1 192.6
endloop
endfacet
facet normal 0 0.94 0.33
outer loop
vertex 31.6 57.2 191.6
vertex 31.6 80.9 123.5
vertex 27.6 80.9 123.5
endloop
endfacet
facet normal -0.97 -0.093 0.22
outer loop
vertex 27.7 68.1 29.8
vertex 27.6 114.8 49.5
vertex 27.6 70.3 30.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 70.3 30.3
vertex 27.6 114.8 49.5
vertex 27.6 114.5 49.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 70.3 30.3
vertex 27.6 114.5 49.1
vertex 27.6 112.6 47.8
endloop
endfacet
facet normal 0 0.22 -0.98
outer loop
vertex 27.7 68.1 29.8
vertex 27.6 70.3 30.3
vertex 27.8 70.3 30.3
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 27.8 70.3 30.3
vertex 27.6 70.3 30.3
vertex 27.6 112.6 47.8
endloop
endfacet
facet normal 0.64 0.3 -0.71
outer loop
vertex 27.8 70.3 30.3
vertex 27.6 112.6 47.8
vertex 27.8 113.6 48.4
endloop
endfacet
facet normal 0 -0.27 0.96
outer loop
vertex 31.6 80.9 123.5
vertex 27.9 84.4 124.5
vertex 27.6 80.9 123.5
endloop
endfacet
facet normal -0.24 0.66 0.71
outer loop
vertex 28.1 89 120.3
vertex 27.9 84.4 124.5
vertex 31.6 86.6 123.7
endloop
endfacet
facet normal 0.23 -0.034 0.97
outer loop
vertex 27.9 84.4 124.5
vertex 31.6 80.9 123.5
vertex 31.6 86.6 123.7
endloop
endfacet
facet normal -0.33 0.53 -0.78
outer loop
vertex 27.6 112.6 47.8
vertex 27.6 114.5 49.1
vertex 27.8 113.6 48.4
endloop
endfacet
facet normal 0.83 0.44 -0.33
outer loop
vertex 27.6 114.5 49.1
vertex 27.6 114.8 49.5
vertex 27.8 113.6 48.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.1 -84.3 124.4
vertex 28.1 -86.7 125.9
vertex 28.1 -89 120.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.1 -35.6 98.2
vertex 28.1 -34.7 100.2
vertex 28.1 -35.1 99.9
endloop
endfacet
facet normal -0.019 0.96 -0.28
outer loop
vertex 28.1 -35.6 98.2
vertex 28.1 -35.1 99.9
vertex 31.6 -35 100
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.1 33.3 103.7
vertex 28.1 35.6 98.2
vertex 28.1 35.2 102.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.1 35.2 102.2
vertex 28.1 36.1 104.9
vertex 28.1 33.3 103.7
endloop
endfacet
facet normal 1 -0.069 -0.028
outer loop
vertex 27.9 84.4 124.5
vertex 28.1 89 120.3
vertex 28.1 86.7 125.9
endloop
endfacet
facet normal 0.3 -0.37 -0.88
outer loop
vertex 30 -118.5 41.4
vertex 30 -70.6 21.5
vertex 31 -118.4 41.7
endloop
endfacet
facet normal 0.3 -0.37 -0.88
outer loop
vertex 31 -118.4 41.7
vertex 30 -70.6 21.5
vertex 31 -70.5 21.8
endloop
endfacet
facet normal 0.25 -0.37 -0.89
outer loop
vertex 31 -70.5 21.8
vertex 34.9 -120.8 43.8
vertex 31 -118.4 41.7
endloop
endfacet
facet normal -0.083 -0.4 -0.91
outer loop
vertex 31 -70.5 21.8
vertex 31 -67.8 20.6
vertex 34.9 -120.8 43.8
endloop
endfacet
facet normal 0.27 -0.35 -0.9
outer loop
vertex 34.9 -120.8 43.8
vertex 31 -121.2 42.8
vertex 31 -118.4 41.7
endloop
endfacet
facet normal 0.27 -0.37 -0.89
outer loop
vertex 34.9 -120.8 43.8
vertex 31 -67.8 20.6
vertex 34.9 -67.4 21.6
endloop
endfacet
facet normal 0.3 0.37 -0.88
outer loop
vertex 30 70.6 21.5
vertex 30 118.5 41.4
vertex 31 70.5 21.8
endloop
endfacet
facet normal 0.3 0.37 -0.88
outer loop
vertex 31 70.5 21.8
vertex 30 118.5 41.4
vertex 31 118.4 41.7
endloop
endfacet
facet normal 0.25 0.37 -0.89
outer loop
vertex 31 118.4 41.7
vertex 34.9 67.4 21.6
vertex 31 70.5 21.8
endloop
endfacet
facet normal -0.015 0.37 -0.93
outer loop
vertex 31 118.4 41.7
vertex 31 121.2 42.8
vertex 34.9 67.4 21.6
endloop
endfacet
facet normal 0.27 0.39 -0.88
outer loop
vertex 34.9 67.4 21.6
vertex 31 67.8 20.6
vertex 31 70.5 21.8
endloop
endfacet
facet normal 0.27 0.37 -0.89
outer loop
vertex 34.9 67.4 21.6
vertex 31 121.2 42.8
vertex 34.9 120.8 43.8
endloop
endfacet
facet normal 0.98 0.065 0.17
outer loop
vertex 31 -121.2 42.8
vertex 32.1 -122.1 36.6
vertex 31 -118.4 41.7
endloop
endfacet
facet normal 0.98 0.072 0.16
outer loop
vertex 31 -70.5 21.8
vertex 32.1 -71.5 15.6
vertex 31 -67.8 20.6
endloop
endfacet
facet normal 0.98 -0.072 0.16
outer loop
vertex 32.1 71.5 15.6
vertex 31 70.5 21.8
vertex 31 67.8 20.6
endloop
endfacet
facet normal 0.98 -0.065 0.17
outer loop
vertex 32.1 122.1 36.6
vertex 31 121.2 42.8
vertex 31 118.4 41.7
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 31.6 -116.1 54.7
vertex 31.6 -116.1 54.9
vertex 34.9 -120.8 43.8
endloop
endfacet
facet normal 0.96 0.1 0.25
outer loop
vertex 34.9 -120.8 43.8
vertex 34.9 -67.4 21.6
vertex 31.6 -116.1 54.7
endloop
endfacet
facet normal 0.96 0.1 0.24
outer loop
vertex 34.9 -67.4 21.6
vertex 31.6 -62.8 32.7
vertex 31.6 -116.1 54.7
endloop
endfacet
facet normal 0.96 -0.1 0.24
outer loop
vertex 34.9 67.4 21.6
vertex 31.6 116.1 54.8
vertex 31.6 62.8 32.7
endloop
endfacet
facet normal 0.96 -0.1 0.25
outer loop
vertex 34.9 67.4 21.6
vertex 34.9 120.8 43.8
vertex 31.6 116.1 54.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54.7
vertex 31.6 -89 120.3
vertex 31.6 -116.1 54.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54.7
vertex 31.6 -87 123
vertex 31.6 -89 120.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54.7
vertex 31.6 -82.6 124.1
vertex 31.6 -87 123
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54.7
vertex 31.6 -67.9 118.1
vertex 31.6 -82.6 124.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54.7
vertex 31.6 -62.8 32.7
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -62.8 32.7
vertex 31.6 -35 100
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -35 100
vertex 31.6 -15.4 115.1
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -15.4 115.1
vertex 31.6 14.5 179.5
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 14.5 179.5
vertex 31.6 18.6 195.5
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 18.6 195.5
vertex 31.6 19.3 203.6
vertex 31.6 -67.9 118.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -15.4 115.1
vertex 31.6 24.1 166.1
vertex 31.6 14.5 179.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 18.6 195.5
vertex 31.6 33.3 202.7
vertex 31.6 19.3 203.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 33.3 202.7
vertex 31.6 30.5 208.2
vertex 31.6 19.3 203.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -15.4 115.1
vertex 31.6 38.4 164.4
vertex 31.6 24.1 166.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -15.4 115.1
vertex 31.6 35.7 115.5
vertex 31.6 38.4 164.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 34.9 100.5
vertex 31.6 39.8 106.4
vertex 31.6 37.3 105.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 35.7 115.5
vertex 31.6 39.8 106.4
vertex 31.6 38.4 164.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 33.3 202.7
vertex 31.6 47.3 204.8
vertex 31.6 30.5 208.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 33.3 202.7
vertex 31.6 48.4 196.2
vertex 31.6 47.3 204.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 39.8 106.4
vertex 31.6 47.4 169.7
vertex 31.6 38.4 164.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 39.8 106.4
vertex 31.6 53.2 180.4
vertex 31.6 47.4 169.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 48.4 196.2
vertex 31.6 53.2 180.4
vertex 31.6 47.3 204.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 53.2 180.4
vertex 31.6 57.2 191.6
vertex 31.6 47.3 204.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 39.8 106.4
vertex 31.6 57.2 191.6
vertex 31.6 53.2 180.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 39.8 106.4
vertex 31.6 62.8 32.7
vertex 31.6 57.2 191.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 34.9 100.5
vertex 31.6 62.8 32.7
vertex 31.6 39.8 106.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 62.8 32.7
vertex 31.6 80.9 123.5
vertex 31.6 57.2 191.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 62.8 32.7
vertex 31.6 86.6 123.7
vertex 31.6 80.9 123.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 62.8 32.7
vertex 31.6 116.1 54.8
vertex 31.6 86.6 123.7
endloop
endfacet
endsolid hub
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
