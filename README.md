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

### What it could look like once it's made

| Set up | Folded |
|:---:|:---:|
| <img alt="AI-generated picture of the finished station, set up" src="images/readme/concept-open-ai.jpg" height="300"> | <img alt="AI-generated picture of the finished station, folded" src="images/readme/concept-folded-ai.jpg" width="420"> |

> [!NOTE]
> **These two pictures were generated with AI.** They aren't photos, and nothing has been built. They're only here to show what the design could look like once it's manufactured. Some details are wrong: the set-up picture has round legs and solid bars on the floor, but the design has square legs and a strap. For the real shapes, use the 3D model and the [drawings](#drawings).

### Spin a part right here

This is the *hub*, the part that joins the bar to two legs. Every load passes through it. Drag to turn it, scroll to zoom. To turn and fold the whole station, open the [full 3D model](https://patrick948-stack.github.io/telescoping-design-pull-up-bar--dips/).

<!-- The numbers in the next block are the 3D model. Scroll past them to keep editing. -->

```stl
solid hub
facet normal -0.47 -0.88 -0.0026
outer loop
vertex 77.8 -80.8 70.3
vertex 85.2 -84.8 74.3
vertex 61.9 -72.4 127.9
endloop
endfacet
facet normal -0.47 -0.88 -0.0011
outer loop
vertex 27.6 -54.1 47.2
vertex 35.4 -58.3 50.3
vertex 16.5 -48.2 101.9
endloop
endfacet
facet normal -0.47 -0.88 -0.00064
outer loop
vertex -45.9 -15.1 85.2
vertex -60.5 -7.3 47.3
vertex -59 -8.1 49.3
endloop
endfacet
facet normal -0.47 -0.88 -0.00079
outer loop
vertex 58.9 -70.8 121.8
vertex 77.8 -80.8 70.3
vertex 61.9 -72.4 127.9
endloop
endfacet
facet normal -0.47 -0.89 0.0011
outer loop
vertex 8.7 -44.1 102
vertex 27.6 -54.1 47.2
vertex 16.5 -48.2 101.9
endloop
endfacet
facet normal -0.47 -0.88 -0.00079
outer loop
vertex -49.2 -13.3 101.9
vertex -68.1 -3.3 50.3
vertex -60.5 -7.3 47.3
endloop
endfacet
facet normal -0.47 -0.89 0.0026
outer loop
vertex 61.9 -72.4 127.9
vertex 85.2 -84.8 74.3
vertex 65.9 -74.5 128.6
endloop
endfacet
facet normal -0.47 -0.88 -0.00018
outer loop
vertex 58.9 -70.8 121.8
vertex 61.9 -72.4 127.9
vertex 16.5 -48.2 101.9
endloop
endfacet
facet normal -0.47 -0.88 -0.00078
outer loop
vertex 16.5 -48.2 101.9
vertex 61.9 -72.4 127.9
vertex 13.2 -46.5 166.6
endloop
endfacet
facet normal -0.47 -0.89 -0.00047
outer loop
vertex 16.5 -48.2 101.9
vertex 13.2 -46.5 166.6
vertex 8.7 -44.1 102
endloop
endfacet
facet normal -0.48 -0.88 0.00041
outer loop
vertex 8.7 -44.1 102
vertex 13.2 -46.5 166.6
vertex 5 -42.1 106.7
endloop
endfacet
facet normal -0.46 -0.89 -0.0015
outer loop
vertex 5 -42.1 106.7
vertex 13.2 -46.5 166.6
vertex -4.9 -36.9 101.1
endloop
endfacet
facet normal -0.47 -0.88 0.00085
outer loop
vertex -4.9 -36.9 101.1
vertex 13.2 -46.5 166.6
vertex -21.2 -28.2 98.9
endloop
endfacet
facet normal -0.47 -0.88 -0.00043
outer loop
vertex -21.2 -28.2 98.9
vertex 13.2 -46.5 166.6
vertex -24.7 -26.4 218.2
endloop
endfacet
facet normal -0.48 -0.88 -0.0008
outer loop
vertex -21.2 -28.2 98.9
vertex -24.7 -26.4 218.2
vertex -29.4 -23.8 178.3
endloop
endfacet
facet normal -0.47 -0.88 -0.0021
outer loop
vertex -29.4 -23.8 178.3
vertex -24.7 -26.4 218.2
vertex -32.1 -22.4 194.5
endloop
endfacet
facet normal -0.47 -0.88 0.00094
outer loop
vertex -21.2 -28.2 98.9
vertex -29.4 -23.8 178.3
vertex -35.5 -20.6 168.3
endloop
endfacet
facet normal -0.47 -0.88 0.00048
outer loop
vertex -21.2 -28.2 98.9
vertex -35.5 -20.6 168.3
vertex -41.8 -17.3 109.8
endloop
endfacet
facet normal -0.47 -0.88 -0.0017
outer loop
vertex -32.1 -22.4 194.5
vertex -24.7 -26.4 218.2
vertex -47 -14.5 225.7
endloop
endfacet
facet normal -0.47 -0.88 0.00097
outer loop
vertex -41.8 -17.3 109.8
vertex -35.5 -20.6 168.3
vertex -40 -18.2 165.4
endloop
endfacet
facet normal -0.47 -0.88 -0.00094
outer loop
vertex -32.1 -22.4 194.5
vertex -47 -14.5 225.7
vertex -44.7 -15.7 202.6
endloop
endfacet
facet normal -0.48 -0.88 0.0014
outer loop
vertex -41.8 -17.3 109.8
vertex -40 -18.2 165.4
vertex -44 -16.1 102.9
endloop
endfacet
facet normal -0.46 -0.89 -0.00062
outer loop
vertex -44 -16.1 102.9
vertex -40 -18.2 165.4
vertex -43.5 -16.4 164.3
endloop
endfacet
facet normal -0.46 -0.89 -0.00058
outer loop
vertex -44 -16.1 102.9
vertex -43.5 -16.4 164.3
vertex -45.9 -15.1 85.2
endloop
endfacet
facet normal -0.46 -0.89 -0.00012
outer loop
vertex -40 -18.2 101
vertex -44 -16.1 102.9
vertex -45.9 -15.1 85.2
endloop
endfacet
facet normal -0.47 -0.88 -0.00019
outer loop
vertex -45.9 -15.1 85.2
vertex -43.5 -16.4 164.3
vertex -49.3 -13.3 164.3
endloop
endfacet
facet normal -0.48 -0.88 -0.00077
outer loop
vertex -45.9 -15.1 85.2
vertex -49.3 -13.3 164.3
vertex -49.2 -13.3 101.9
endloop
endfacet
facet normal -0.47 -0.88 -0.00076
outer loop
vertex -49.2 -13.3 101.9
vertex -49.3 -13.3 164.3
vertex -56 -9.7 167.5
endloop
endfacet
facet normal -0.47 -0.88 -0.00094
outer loop
vertex -44.7 -15.7 202.6
vertex -47 -14.5 225.7
vertex -58.4 -8.4 197
endloop
endfacet
facet normal -0.47 -0.88 0.0013
outer loop
vertex -45.9 -15.1 85.2
vertex -49.2 -13.3 101.9
vertex -60.5 -7.3 47.3
endloop
endfacet
facet normal -0.46 -0.89 0.00043
outer loop
vertex -49.2 -13.3 101.9
vertex -56 -9.7 167.5
vertex -61.9 -6.6 175.5
endloop
endfacet
facet normal -0.47 -0.88 -0.0014
outer loop
vertex -58.4 -8.4 197
vertex -47 -14.5 225.7
vertex -62.8 -6.1 220.8
endloop
endfacet
facet normal -0.46 -0.89 0.00011
outer loop
vertex -58.4 -8.4 197
vertex -62.8 -6.1 220.8
vertex -63 -6 185.6
endloop
endfacet
facet normal -0.47 -0.88 0.00017
outer loop
vertex -63 -6 185.6
vertex -62.8 -6.1 220.8
vertex -76.1 1 209
endloop
endfacet
facet normal -0.47 -0.88 0.0013
outer loop
vertex -61.9 -6.6 175.5
vertex -63 -6 185.6
vertex -76.1 1 209
endloop
endfacet
facet normal -0.48 -0.88 -0.002
outer loop
vertex -49.2 -13.3 101.9
vertex -61.9 -6.6 175.5
vertex -76.1 1 209
endloop
endfacet
facet normal -0.47 -0.88 0.00055
outer loop
vertex -49.2 -13.3 101.9
vertex -76.1 1 209
vertex -78.8 2.4 163
endloop
endfacet
facet normal -0.47 -0.88 0.0011
outer loop
vertex -78.8 2.4 163
vertex -76.1 1 209
vertex -82.3 4.3 173.2
endloop
endfacet
facet normal -0.47 -0.88 0.0009
outer loop
vertex -82.3 4.3 173.2
vertex -76.1 1 209
vertex -83.2 4.8 188.6
endloop
endfacet
facet normal -0.47 -0.88 -0.00014
outer loop
vertex -49.2 -13.3 101.9
vertex -78.8 2.4 163
vertex -91.6 9.2 121.8
endloop
endfacet
facet normal -0.47 -0.88 0.00038
outer loop
vertex -91.6 9.2 121.8
vertex -78.8 2.4 163
vertex -94.6 10.8 126.7
endloop
endfacet
facet normal -0.46 -0.89 0.0064
outer loop
vertex -91.6 9.2 121.8
vertex -94.6 10.8 126.7
vertex -98.6 12.9 128.6
endloop
endfacet
facet normal -0.47 -0.88 -0.0012
outer loop
vertex -91.6 9.2 121.8
vertex -98.6 12.9 128.6
vertex -117.9 23.2 74.1
endloop
endfacet
facet normal -0.14 -0.98 -0.14
outer loop
vertex -59 -8.1 49.3
vertex -40 -18.2 101
vertex -45.9 -15.1 85.2
endloop
endfacet
facet normal -0.47 -0.88 -0.002
outer loop
vertex -110.5 19.3 70.3
vertex -91.6 9.2 121.8
vertex -117.9 23.2 74.1
endloop
endfacet
facet normal 0.82 -0.42 0.37
outer loop
vertex 67.7 -71 128.6
vertex 65.9 -74.5 128.6
vertex 85.2 -84.8 74.3
endloop
endfacet
facet normal 0.83 -0.41 0.37
outer loop
vertex 67.7 -71 128.6
vertex 85.2 -84.8 74.3
vertex 87 -81.2 74.2
endloop
endfacet
facet normal 0.33 -0.29 -0.9
outer loop
vertex 85.2 -84.8 74.3
vertex 77.8 -80.8 70.3
vertex 80.8 -80.8 71.4
endloop
endfacet
facet normal 0.34 -0.18 -0.92
outer loop
vertex 80.8 -80.8 71.4
vertex 77.8 -80.8 70.3
vertex 78.5 -79.5 70.3
endloop
endfacet
facet normal 0.39 -0.22 -0.89
outer loop
vertex 85.2 -84.8 74.3
vertex 80.8 -80.8 71.4
vertex 87 -81.2 74.2
endloop
endfacet
facet normal 0.39 -0.21 -0.9
outer loop
vertex 87 -81.2 74.2
vertex 80.8 -80.8 71.4
vertex 82 -78.6 71.4
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 59.6 -69.5 121.8
vertex 77.8 -80.8 70.3
vertex 58.9 -70.8 121.8
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 59.6 -69.5 121.8
vertex 78.5 -79.5 70.3
vertex 77.8 -80.8 70.3
endloop
endfacet
facet normal 0.057 0.41 0.91
outer loop
vertex 65.9 -74.5 128.6
vertex 62.1 -68 125.9
vertex 61.9 -72.4 127.9
endloop
endfacet
facet normal -0.35 0.18 0.92
outer loop
vertex 65.9 -74.5 128.6
vertex 67.7 -71 128.6
vertex 62.1 -68 125.9
endloop
endfacet
facet normal 1 -0.067 -0.047
outer loop
vertex 62.3 -68.1 130.3
vertex 61.9 -72.4 127.9
vertex 62.1 -68 125.9
endloop
endfacet
facet normal 0.51 -0.26 0.82
outer loop
vertex 61.9 -72.4 127.9
vertex 15 -42.9 166.6
vertex 13.2 -46.5 166.6
endloop
endfacet
facet normal 0.36 -0.48 0.8
outer loop
vertex 61.9 -72.4 127.9
vertex 62.3 -68.1 130.3
vertex 15 -42.9 166.6
endloop
endfacet
facet normal 0.34 -0.18 -0.92
outer loop
vertex 58.9 -70.8 121.8
vertex 16.5 -48.2 101.9
vertex 17.2 -46.9 101.9
endloop
endfacet
facet normal 0.34 -0.18 -0.92
outer loop
vertex 58.9 -70.8 121.8
vertex 17.2 -46.9 101.9
vertex 59.6 -69.5 121.8
endloop
endfacet
facet normal 0.29 -0.16 -0.94
outer loop
vertex 35.4 -58.3 50.3
vertex 27.6 -54.1 47.2
vertex 36.1 -57 50.3
endloop
endfacet
facet normal 0.14 -0.5 -0.85
outer loop
vertex 36.1 -57 50.3
vertex 27.6 -54.1 47.2
vertex 33.7 -55.8 49.2
endloop
endfacet
facet normal 0.27 -0.14 -0.95
outer loop
vertex 33.7 -55.8 49.2
vertex 27.6 -54.1 47.2
vertex 34.9 -53.5 49.2
endloop
endfacet
facet normal 0.27 -0.095 -0.96
outer loop
vertex 34.9 -53.5 49.2
vertex 27.6 -54.1 47.2
vertex 29.5 -50.7 47.4
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 17.2 -46.9 101.9
vertex 16.5 -48.2 101.9
vertex 35.4 -58.3 50.3
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 17.2 -46.9 101.9
vertex 35.4 -58.3 50.3
vertex 36.1 -57 50.3
endloop
endfacet
facet normal -0.65 0.4 -0.65
outer loop
vertex 28.1 -49.9 49.3
vertex 29.5 -50.7 47.4
vertex 27.6 -54.1 47.2
endloop
endfacet
facet normal -0.94 0.033 -0.33
outer loop
vertex 9.2 -39.8 101
vertex 27.6 -54.1 47.2
vertex 8.7 -44.1 102
endloop
endfacet
facet normal -0.88 0.29 -0.38
outer loop
vertex 9.2 -39.8 101
vertex 28.1 -49.9 49.3
vertex 27.6 -54.1 47.2
endloop
endfacet
facet normal 0.73 -0.36 0.58
outer loop
vertex 14.7 -42.8 167
vertex 14.4 -42.6 167.5
vertex 13.2 -46.5 166.6
endloop
endfacet
facet normal 0.7 -0.35 0.62
outer loop
vertex 15 -42.9 166.6
vertex 14.7 -42.8 167
vertex 13.2 -46.5 166.6
endloop
endfacet
facet normal 0.61 -0.48 0.63
outer loop
vertex 13.2 -46.5 166.6
vertex -20.1 -24.3 215.4
vertex -24.7 -26.4 218.2
endloop
endfacet
facet normal 0.69 -0.36 0.63
outer loop
vertex 13.2 -46.5 166.6
vertex 14.4 -42.6 167.5
vertex -20.1 -24.3 215.4
endloop
endfacet
facet normal -0.32 0.25 0.91
outer loop
vertex 8.7 -44.1 102
vertex 11.8 -41.2 102.3
vertex 9.2 -39.8 101
endloop
endfacet
facet normal -0.65 0.36 -0.67
outer loop
vertex 8.7 -44.1 102
vertex 5 -42.1 106.7
vertex 6.8 -38.6 106.8
endloop
endfacet
facet normal -0.41 0.52 -0.75
outer loop
vertex 8.7 -44.1 102
vertex 6.8 -38.6 106.8
vertex 11.8 -41.2 102.3
endloop
endfacet
facet normal 0.42 -0.19 -0.89
outer loop
vertex -4.5 -32.6 100.1
vertex 6.8 -38.6 106.8
vertex 5 -42.1 106.7
endloop
endfacet
facet normal 0.38 -0.24 -0.89
outer loop
vertex 5 -42.1 106.7
vertex -4.9 -36.9 101.1
vertex -4.5 -32.6 100.1
endloop
endfacet
facet normal 0.01 -0.23 -0.97
outer loop
vertex -4.9 -36.9 101.1
vertex -21.2 -28.2 98.9
vertex -4.5 -32.6 100.1
endloop
endfacet
facet normal 0.14 0.26 -0.96
outer loop
vertex -23.5 -22.5 100.1
vertex -4.5 -32.6 100.1
vertex -21.2 -28.2 98.9
endloop
endfacet
facet normal -0.47 -0.0033 -0.88
outer loop
vertex -21.2 -28.2 98.9
vertex -41.8 -17.3 109.8
vertex -23.5 -22.5 100.1
endloop
endfacet
facet normal -0.4 0.25 -0.88
outer loop
vertex -39.8 -13.8 109.9
vertex -23.5 -22.5 100.1
vertex -41.8 -17.3 109.8
endloop
endfacet
facet normal -0.82 0.44 -0.36
outer loop
vertex -78.8 2.4 163
vertex -82.3 4.3 173.2
vertex -76.9 5.9 162.9
endloop
endfacet
facet normal -0.77 0.55 -0.32
outer loop
vertex -81.3 8.3 177.6
vertex -76.9 5.9 162.9
vertex -82.3 4.3 173.2
endloop
endfacet
facet normal -0.95 0.31 -0.065
outer loop
vertex -82.3 4.3 173.2
vertex -83.2 4.8 188.6
vertex -81.3 8.3 177.6
endloop
endfacet
facet normal -0.73 0.67 0.087
outer loop
vertex -79.8 7.5 196.4
vertex -81.3 8.3 177.6
vertex -83.2 4.8 188.6
endloop
endfacet
facet normal -0.92 0.15 0.35
outer loop
vertex -83.2 4.8 188.6
vertex -76.1 1 209
vertex -79.8 7.5 196.4
endloop
endfacet
facet normal -0.6 0.63 0.5
outer loop
vertex -71.2 2.9 212.5
vertex -79.8 7.5 196.4
vertex -76.1 1 209
endloop
endfacet
facet normal -0.61 0.15 0.78
outer loop
vertex -76.1 1 209
vertex -62.8 -6.1 220.8
vertex -71.2 2.9 212.5
endloop
endfacet
facet normal -0.48 0.31 0.82
outer loop
vertex -60 -3.1 221.3
vertex -71.2 2.9 212.5
vertex -62.8 -6.1 220.8
endloop
endfacet
facet normal -0.26 0.079 0.96
outer loop
vertex -62.8 -6.1 220.8
vertex -47 -14.5 225.7
vertex -60 -3.1 221.3
endloop
endfacet
facet normal -0.24 0.1 0.97
outer loop
vertex -46.4 -10.3 225.4
vertex -60 -3.1 221.3
vertex -47 -14.5 225.7
endloop
endfacet
facet normal 0.18 0.044 0.98
outer loop
vertex -32.9 -17.5 223.2
vertex -46.4 -10.3 225.4
vertex -47 -14.5 225.7
endloop
endfacet
facet normal 0.064 -0.44 0.89
outer loop
vertex -47 -14.5 225.7
vertex -24.7 -26.4 218.2
vertex -32.9 -17.5 223.2
endloop
endfacet
facet normal 0.52 -0.00059 0.85
outer loop
vertex -20.1 -24.3 215.4
vertex -32.9 -17.5 223.2
vertex -24.7 -26.4 218.2
endloop
endfacet
facet normal 0.85 -0.51 0.12
outer loop
vertex -63 -6 185.6
vertex -61.9 -6.6 175.5
vertex -61.1 -2.5 186.8
endloop
endfacet
facet normal 0.77 -0.62 0.17
outer loop
vertex -58.9 -3.7 172.5
vertex -61.1 -2.5 186.8
vertex -61.9 -6.6 175.5
endloop
endfacet
facet normal 0.77 -0.15 0.62
outer loop
vertex -61.9 -6.6 175.5
vertex -56 -9.7 167.5
vertex -58.9 -3.7 172.5
endloop
endfacet
facet normal 0.43 -0.44 0.78
outer loop
vertex -50.3 -8.2 165.2
vertex -58.9 -3.7 172.5
vertex -56 -9.7 167.5
endloop
endfacet
facet normal 0.39 -0.085 0.92
outer loop
vertex -56 -9.7 167.5
vertex -49.3 -13.3 164.3
vertex -50.3 -8.2 165.2
endloop
endfacet
facet normal 0.13 -0.15 0.98
outer loop
vertex -45.2 -10.9 164.1
vertex -50.3 -8.2 165.2
vertex -49.3 -13.3 164.3
endloop
endfacet
facet normal 0.023 0.044 1
outer loop
vertex -49.3 -13.3 164.3
vertex -43.5 -16.4 164.3
vertex -45.2 -10.9 164.1
endloop
endfacet
facet normal -0.043 0.023 1
outer loop
vertex -41.6 -12.8 164.3
vertex -45.2 -10.9 164.1
vertex -43.5 -16.4 164.3
endloop
endfacet
facet normal -0.24 0.13 0.96
outer loop
vertex -43.5 -16.4 164.3
vertex -40 -18.2 165.4
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal -0.23 0.13 0.96
outer loop
vertex -38.1 -14.7 165.4
vertex -41.6 -12.8 164.3
vertex -40 -18.2 165.4
endloop
endfacet
facet normal -0.43 0.24 0.87
outer loop
vertex -40 -18.2 165.4
vertex -35.5 -20.6 168.3
vertex -38.1 -14.7 165.4
endloop
endfacet
facet normal -0.47 0.21 0.86
outer loop
vertex -33.1 -17.3 168.8
vertex -38.1 -14.7 165.4
vertex -35.5 -20.6 168.3
endloop
endfacet
facet normal -0.7 0.43 0.57
outer loop
vertex -35.5 -20.6 168.3
vertex -29.4 -23.8 178.3
vertex -33.1 -17.3 168.8
endloop
endfacet
facet normal -0.8 0.31 0.52
outer loop
vertex -27.3 -20.4 179.5
vertex -33.1 -17.3 168.8
vertex -29.4 -23.8 178.3
endloop
endfacet
facet normal -0.81 0.56 -0.18
outer loop
vertex -29.4 -23.8 178.3
vertex -32.1 -22.4 194.5
vertex -27.3 -20.4 179.5
endloop
endfacet
facet normal -0.85 0.49 -0.2
outer loop
vertex -29.9 -19 193.6
vertex -27.3 -20.4 179.5
vertex -32.1 -22.4 194.5
endloop
endfacet
facet normal -0.58 0.16 -0.8
outer loop
vertex -40.2 -13.6 202.2
vertex -29.9 -19 193.6
vertex -32.1 -22.4 194.5
endloop
endfacet
facet normal -0.29 0.46 -0.84
outer loop
vertex -32.1 -22.4 194.5
vertex -44.7 -15.7 202.6
vertex -40.2 -13.6 202.2
endloop
endfacet
facet normal 0.055 -0.3 -0.95
outer loop
vertex -54.5 -6 199
vertex -40.2 -13.6 202.2
vertex -44.7 -15.7 202.6
endloop
endfacet
facet normal 0.41 0.082 -0.91
outer loop
vertex -44.7 -15.7 202.6
vertex -58.4 -8.4 197
vertex -54.5 -6 199
endloop
endfacet
facet normal 0.63 -0.59 -0.51
outer loop
vertex -61.1 -2.5 186.8
vertex -54.5 -6 199
vertex -58.4 -8.4 197
endloop
endfacet
facet normal 0.85 -0.32 -0.41
outer loop
vertex -58.4 -8.4 197
vertex -63 -6 185.6
vertex -61.1 -2.5 186.8
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -40 -18.2 101
vertex -59 -8.1 49.3
vertex -57.1 -4.6 49.3
endloop
endfacet
facet normal 0.82 -0.42 -0.38
outer loop
vertex -40 -18.2 101
vertex -57.1 -4.6 49.3
vertex -38.2 -14.7 101
endloop
endfacet
facet normal 0.35 -0.17 0.92
outer loop
vertex -40 -18.2 101
vertex -42.2 -12.5 102.9
vertex -44 -16.1 102.9
endloop
endfacet
facet normal 0.34 -0.18 0.92
outer loop
vertex -40 -18.2 101
vertex -38.2 -14.7 101
vertex -42.2 -12.5 102.9
endloop
endfacet
facet normal 0.83 -0.45 -0.34
outer loop
vertex -41.8 -17.3 109.8
vertex -44 -16.1 102.9
vertex -40.9 -13.2 106.6
endloop
endfacet
facet normal 0.82 -0.46 -0.35
outer loop
vertex -41.8 -17.3 109.8
vertex -40.9 -13.2 106.6
vertex -39.8 -13.8 109.9
endloop
endfacet
facet normal 0.83 -0.42 -0.37
outer loop
vertex -44 -16.1 102.9
vertex -42.2 -12.5 102.9
vertex -40.9 -13.2 106.6
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -48.5 -12 101.9
vertex -68.1 -3.3 50.3
vertex -49.2 -13.3 101.9
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -48.5 -12 101.9
vertex -67.4 -2 50.3
vertex -68.1 -3.3 50.3
endloop
endfacet
facet normal -0.34 0.18 -0.92
outer loop
vertex -48.5 -12 101.9
vertex -49.2 -13.3 101.9
vertex -91.6 9.2 121.8
endloop
endfacet
facet normal -0.34 0.18 -0.92
outer loop
vertex -48.5 -12 101.9
vertex -91.6 9.2 121.8
vertex -90.9 10.5 121.8
endloop
endfacet
facet normal 0.67 -0.36 -0.65
outer loop
vertex -59 -8.1 49.3
vertex -60.5 -7.3 47.3
vertex -57.1 -4.6 49.3
endloop
endfacet
facet normal 0.66 -0.33 -0.68
outer loop
vertex -58.7 -3.7 47.3
vertex -57.1 -4.6 49.3
vertex -60.5 -7.3 47.3
endloop
endfacet
facet normal -0.34 0.05 -0.94
outer loop
vertex -60.5 -7.3 47.3
vertex -68.1 -3.3 50.3
vertex -65.1 -3.3 49.2
endloop
endfacet
facet normal -0.34 0.18 -0.92
outer loop
vertex -65.1 -3.3 49.2
vertex -68.1 -3.3 50.3
vertex -67.4 -2 50.3
endloop
endfacet
facet normal -0.27 0.14 -0.95
outer loop
vertex -60.5 -7.3 47.3
vertex -65.1 -3.3 49.2
vertex -58.7 -3.7 47.3
endloop
endfacet
facet normal -0.28 -0.39 -0.88
outer loop
vertex -58.7 -3.7 47.3
vertex -65.1 -3.3 49.2
vertex -64.7 -2 48.5
endloop
endfacet
facet normal -0.78 0.44 0.44
outer loop
vertex -76.9 5.9 162.9
vertex -94.6 10.8 126.7
vertex -78.8 2.4 163
endloop
endfacet
facet normal -0.79 0.43 0.44
outer loop
vertex -76.9 5.9 162.9
vertex -92.7 14.3 126.7
vertex -94.6 10.8 126.7
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -90.9 10.5 121.8
vertex -91.6 9.2 121.8
vertex -110.5 19.3 70.3
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -90.9 10.5 121.8
vertex -110.5 19.3 70.3
vertex -109.8 20.6 70.3
endloop
endfacet
facet normal 0.34 -0.18 0.92
outer loop
vertex -92.7 14.3 126.7
vertex -98.6 12.9 128.6
vertex -94.6 10.8 126.7
endloop
endfacet
facet normal 0.34 -0.18 0.92
outer loop
vertex -92.7 14.3 126.7
vertex -96.7 16.5 128.6
vertex -98.6 12.9 128.6
endloop
endfacet
facet normal -0.82 0.43 0.37
outer loop
vertex -96.7 16.5 128.6
vertex -117.9 23.2 74.1
vertex -98.6 12.9 128.6
endloop
endfacet
facet normal -0.81 0.45 0.37
outer loop
vertex -96.7 16.5 128.6
vertex -115.9 26.7 74.2
vertex -117.9 23.2 74.1
endloop
endfacet
facet normal -0.36 0.2 -0.91
outer loop
vertex -110.5 19.3 70.3
vertex -117.9 23.2 74.1
vertex -109.8 20.6 70.3
endloop
endfacet
facet normal -0.44 -0.054 -0.9
outer loop
vertex -109.8 20.6 70.3
vertex -117.9 23.2 74.1
vertex -112.2 21.8 71.4
endloop
endfacet
facet normal -0.38 0.2 -0.9
outer loop
vertex -112.2 21.8 71.4
vertex -117.9 23.2 74.1
vertex -111 24.1 71.4
endloop
endfacet
facet normal -0.38 0.24 -0.89
outer loop
vertex -111 24.1 71.4
vertex -117.9 23.2 74.1
vertex -115.9 26.7 74.2
endloop
endfacet
facet normal 0.81 -0.44 0.37
outer loop
vertex 80.8 -80.8 71.4
vertex 82.3 -80.9 68
vertex 82 -78.6 71.4
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 62.1 -68 125.9
vertex 82 -78.6 71.4
vertex 78.8 -66.7 91.6
endloop
endfacet
facet normal 0.81 -0.43 0.38
outer loop
vertex 78.8 -66.7 91.6
vertex 82 -78.6 71.4
vertex 80.8 -67.2 86.8
endloop
endfacet
facet normal 0.97 -0.16 0.19
outer loop
vertex 82 -78.6 71.4
vertex 82.3 -80.9 68
vertex 80.8 -67.2 86.8
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 80.8 -67.2 86.8
vertex 82.3 -80.9 68
vertex 82.7 -66.4 83.6
endloop
endfacet
facet normal 0.82 -0.44 0.38
outer loop
vertex 62.1 -68 125.9
vertex 78.8 -66.7 91.6
vertex 78.5 -60.8 99
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 82.7 -66.4 83.6
vertex 82.3 -80.9 68
vertex 106.7 -74.3 23.7
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 82.7 -66.4 83.6
vertex 106.7 -74.3 23.7
vertex 85.1 -64.2 81
endloop
endfacet
facet normal 0.83 -0.4 0.38
outer loop
vertex 85.1 -64.2 81
vertex 106.7 -74.3 23.7
vertex 101 -70.7 39.8
endloop
endfacet
facet normal 0.78 -0.49 0.39
outer loop
vertex 101 -70.7 39.8
vertex 106.7 -74.3 23.7
vertex 102.2 -70.6 37.5
endloop
endfacet
facet normal 0.58 -0.74 0.34
outer loop
vertex 85.1 -64.2 81
vertex 101 -70.7 39.8
vertex 88.2 -62.2 80.1
endloop
endfacet
facet normal 0.82 -0.45 0.36
outer loop
vertex 88.2 -62.2 80.1
vertex 101 -70.7 39.8
vertex 102 -67.9 41
endloop
endfacet
facet normal 0.82 -0.42 0.38
outer loop
vertex 102.2 -70.6 37.5
vertex 106.7 -74.3 23.7
vertex 103.6 -67.8 37.6
endloop
endfacet
facet normal 0.94 0.16 0.31
outer loop
vertex 88.2 -62.2 80.1
vertex 102 -67.9 41
vertex 88.1 -60.1 79.3
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 103.6 -67.8 37.6
vertex 106.7 -74.3 23.7
vertex 109.2 -70.7 22.4
endloop
endfacet
facet normal 0.84 -0.39 0.38
outer loop
vertex 88.1 -60.1 79.3
vertex 102 -67.9 41
vertex 103.6 -67.8 37.6
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 62.1 -68 125.9
vertex 78.5 -60.8 99
vertex 83.7 -50.2 99.9
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 103.6 -67.8 37.6
vertex 109.2 -70.7 22.4
vertex 89.4 -57.7 79.3
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 88.1 -60.1 79.3
vertex 103.6 -67.8 37.6
vertex 89.4 -57.7 79.3
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 89.4 -57.7 79.3
vertex 109.2 -70.7 22.4
vertex 91.2 -53.2 80.6
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 91.2 -53.2 80.6
vertex 109.2 -70.7 22.4
vertex 108.3 -58.5 38.2
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 91.2 -53.2 80.6
vertex 108.3 -58.5 38.2
vertex 91.5 -49.1 84.5
endloop
endfacet
facet normal 0.83 -0.4 0.38
outer loop
vertex 91.5 -49.1 84.5
vertex 108.3 -58.5 38.2
vertex 107.5 -57.1 41.4
endloop
endfacet
facet normal 0.84 -0.39 0.38
outer loop
vertex 91.5 -49.1 84.5
vertex 107.5 -57.1 41.4
vertex 91.1 -47.7 86.8
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 91.1 -47.7 86.8
vertex 107.5 -57.1 41.4
vertex 107.5 -56.3 42.3
endloop
endfacet
facet normal 0.77 -0.5 0.38
outer loop
vertex 91.1 -47.7 86.8
vertex 107.5 -56.3 42.3
vertex 90.5 -46.8 89.2
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 108.3 -58.5 38.2
vertex 109.2 -70.7 22.4
vertex 112 -55.1 34
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 90.5 -46.8 89.2
vertex 107.5 -56.3 42.3
vertex 108 -54.3 43.5
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 90.5 -46.8 89.2
vertex 108 -54.3 43.5
vertex 109.2 -51.9 43.7
endloop
endfacet
facet normal 0.55 -0.77 0.31
outer loop
vertex 89.5 -46.5 91.7
vertex 90.5 -46.8 89.2
vertex 109.2 -51.9 43.7
endloop
endfacet
facet normal 0.82 -0.42 0.38
outer loop
vertex 89.5 -46.5 91.7
vertex 109.2 -51.9 43.7
vertex 111 -49.5 42.5
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 112 -55.1 34
vertex 109.2 -70.7 22.4
vertex 113.5 -49.4 37.2
endloop
endfacet
facet normal 0.84 -0.37 0.39
outer loop
vertex 89.5 -46.5 91.7
vertex 111 -49.5 42.5
vertex 113.5 -49.4 37.2
endloop
endfacet
facet normal 0.81 -0.43 0.39
outer loop
vertex 113.5 -49.4 37.2
vertex 109.2 -70.7 22.4
vertex 123.3 -44.1 22.5
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 89.5 -46.5 91.7
vertex 113.5 -49.4 37.2
vertex 123.3 -44.1 22.5
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 89.5 -46.5 91.7
vertex 123.3 -44.1 22.5
vertex 117.7 -40 39
endloop
endfacet
facet normal 0.72 -0.63 0.31
outer loop
vertex 88.3 -46.7 94.1
vertex 89.5 -46.5 91.7
vertex 117.7 -40 39
endloop
endfacet
facet normal 0.81 -0.45 0.38
outer loop
vertex 88.3 -46.7 94.1
vertex 117.7 -40 39
vertex 118 -37.5 41.3
endloop
endfacet
facet normal 0.8 -0.46 0.39
outer loop
vertex 117.7 -40 39
vertex 123.3 -44.1 22.5
vertex 118.6 -39.7 37.5
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 118.6 -39.7 37.5
vertex 123.3 -44.1 22.5
vertex 125.4 -38.6 24.3
endloop
endfacet
facet normal 0.82 -0.42 0.39
outer loop
vertex 118.6 -39.7 37.5
vertex 125.4 -38.6 24.3
vertex 120 -36.9 37.6
endloop
endfacet
facet normal 0.82 -0.43 0.39
outer loop
vertex 120 -36.9 37.6
vertex 125.4 -38.6 24.3
vertex 125.3 -35.7 27.7
endloop
endfacet
facet normal 0.81 -0.43 0.38
outer loop
vertex 120 -36.9 37.6
vertex 125.3 -35.7 27.7
vertex 89.7 -15.8 125.9
endloop
endfacet
facet normal 0.83 -0.41 0.38
outer loop
vertex 118 -37.5 41.3
vertex 120 -36.9 37.6
vertex 89.7 -15.8 125.9
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 88.3 -46.7 94.1
vertex 118 -37.5 41.3
vertex 89.7 -15.8 125.9
endloop
endfacet
facet normal 0.81 -0.43 0.38
outer loop
vertex 83.7 -50.2 99.9
vertex 88.3 -46.7 94.1
vertex 89.7 -15.8 125.9
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 62.1 -68 125.9
vertex 83.7 -50.2 99.9
vertex 89.7 -15.8 125.9
endloop
endfacet
facet normal 0.42 -0.85 0.32
outer loop
vertex 89.7 -15.8 125.9
vertex 125.3 -35.7 27.7
vertex 91.8 -16.9 120.3
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 91.8 -16.9 120.3
vertex 125.3 -35.7 27.7
vertex 121.5 -29.5 42.8
endloop
endfacet
facet normal 0.8 -0.46 0.38
outer loop
vertex 91.8 -16.9 120.3
vertex 121.5 -29.5 42.8
vertex 117.4 -26.6 54.9
endloop
endfacet
facet normal 0.82 -0.42 0.38
outer loop
vertex 91.8 -16.9 120.3
vertex 117.4 -26.6 54.9
vertex 93.4 -13.8 120.3
endloop
endfacet
facet normal 0.97 0.05 0.22
outer loop
vertex 121.5 -29.5 42.8
vertex 125.3 -35.7 27.7
vertex 122.9 -28.9 36.6
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 117.4 -26.6 54.9
vertex 121.5 -29.5 42.8
vertex 123 -25.9 43.8
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 59.8 -69.6 121
vertex 102.9 -73.6 24.7
vertex 79 -79.7 68.6
endloop
endfacet
facet normal -0.81 0.46 -0.38
outer loop
vertex 59.8 -69.6 121
vertex 104.2 -72.8 22.9
vertex 102.9 -73.6 24.7
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 59.8 -69.6 121
vertex 79.8 -59.8 89.5
vertex 104.2 -72.8 22.9
endloop
endfacet
facet normal -0.62 0.7 -0.36
outer loop
vertex 79.8 -59.8 89.5
vertex 80.4 -60.1 87.9
vertex 104.2 -72.8 22.9
endloop
endfacet
facet normal -0.88 0.3 -0.38
outer loop
vertex 80.4 -60.1 87.9
vertex 98.8 -69.6 37.9
vertex 104.2 -72.8 22.9
endloop
endfacet
facet normal -0.82 0.43 -0.39
outer loop
vertex 59.8 -69.6 121
vertex 79.5 -57.1 93.1
vertex 79.8 -59.8 89.5
endloop
endfacet
facet normal -0.82 0.42 -0.38
outer loop
vertex 80.4 -60.1 87.9
vertex 81.2 -59.9 86.4
vertex 98.8 -69.6 37.9
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 81.2 -59.9 86.4
vertex 98.6 -69 39
vertex 98.8 -69.6 37.9
endloop
endfacet
facet normal -0.8 0.47 -0.39
outer loop
vertex 98.8 -69.6 37.9
vertex 100.8 -68 35.7
vertex 104.2 -72.8 22.9
endloop
endfacet
facet normal -0.83 0.41 -0.38
outer loop
vertex 81.2 -59.9 86.4
vertex 82.2 -59.1 85.1
vertex 98.6 -69 39
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 82.2 -59.1 85.1
vertex 98.8 -68 39.7
vertex 98.6 -69 39
endloop
endfacet
facet normal -0.83 0.42 -0.38
outer loop
vertex 100.8 -68 35.7
vertex 105.5 -71.3 21.7
vertex 104.2 -72.8 22.9
endloop
endfacet
facet normal -0.8 0.47 -0.38
outer loop
vertex 82.2 -59.1 85.1
vertex 99.5 -66.8 39.7
vertex 98.8 -68 39.7
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 82.2 -59.1 85.1
vertex 83.2 -57.9 84.3
vertex 99.5 -66.8 39.7
endloop
endfacet
facet normal -0.83 0.39 -0.38
outer loop
vertex 83.2 -57.9 84.3
vertex 100.2 -66 39
vertex 99.5 -66.8 39.7
endloop
endfacet
facet normal -0.8 0.47 -0.38
outer loop
vertex 100.8 -68 35.7
vertex 106.8 -69.4 21.3
vertex 105.5 -71.3 21.7
endloop
endfacet
facet normal -0.78 0.49 -0.38
outer loop
vertex 83.2 -57.9 84.3
vertex 100.8 -65.9 37.9
vertex 100.2 -66 39
endloop
endfacet
facet normal -0.83 0.4 -0.39
outer loop
vertex 100.8 -68 35.7
vertex 100.8 -65.9 37.9
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 83.2 -57.9 84.3
vertex 84.1 -56.5 84
vertex 100.8 -65.9 37.9
endloop
endfacet
facet normal -0.82 0.44 -0.38
outer loop
vertex 59.8 -69.6 121
vertex 82.1 -52.5 92.8
vertex 79.5 -57.1 93.1
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 84.1 -56.5 84
vertex 84.8 -54.9 84.3
vertex 100.8 -65.9 37.9
endloop
endfacet
facet normal -0.78 0.49 -0.39
outer loop
vertex 100.8 -65.9 37.9
vertex 84.8 -54.9 84.3
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.81 0.43 -0.38
outer loop
vertex 84.8 -54.9 84.3
vertex 85.4 -52 86.3
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.81 0.43 -0.38
outer loop
vertex 85.4 -52 86.3
vertex 105.5 -56.8 38.3
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.78 0.5 -0.38
outer loop
vertex 84.5 -51 89.5
vertex 105.5 -56.8 38.3
vertex 85.4 -52 86.3
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 105.5 -56.8 38.3
vertex 107.3 -56.6 34.7
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.83 0.39 -0.39
outer loop
vertex 84.5 -51 89.5
vertex 105 -55.6 40.6
vertex 105.5 -56.8 38.3
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 84.5 -51 89.5
vertex 106.3 -51.1 42.9
vertex 105 -55.6 40.6
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 107.3 -56.6 34.7
vertex 110.8 -51.1 33.3
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 84.5 -51 89.5
vertex 110.2 -47.4 38.9
vertex 106.3 -51.1 42.9
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 110.2 -47.4 38.9
vertex 121.5 -41.5 21.4
vertex 110.8 -51.1 33.3
endloop
endfacet
facet normal -0.82 0.43 -0.39
outer loop
vertex 110.8 -51.1 33.3
vertex 121.5 -41.5 21.4
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.82 0.42 -0.39
outer loop
vertex 84.5 -51 89.5
vertex 121.5 -41.5 21.4
vertex 110.2 -47.4 38.9
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 84.5 -51 89.5
vertex 115.3 -38.7 37.9
vertex 121.5 -41.5 21.4
endloop
endfacet
facet normal -0.86 -0.025 -0.52
outer loop
vertex 83.6 -51.2 91
vertex 115.3 -38.7 37.9
vertex 84.5 -51 89.5
endloop
endfacet
facet normal -0.82 0.41 -0.39
outer loop
vertex 83.6 -51.2 91
vertex 115.3 -36.6 40.1
vertex 115.3 -38.7 37.9
endloop
endfacet
facet normal -0.84 0.39 -0.38
outer loop
vertex 115.3 -38.7 37.9
vertex 116.3 -38.2 36.2
vertex 121.5 -41.5 21.4
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 116.3 -38.2 36.2
vertex 117.6 -35.3 36.8
vertex 121.5 -41.5 21.4
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 83.6 -51.2 91
vertex 106.1 -30.7 66.4
vertex 115.3 -36.6 40.1
endloop
endfacet
facet normal -0.78 0.57 -0.24
outer loop
vertex 82.1 -52.5 92.8
vertex 106.1 -30.7 66.4
vertex 83.6 -51.2 91
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 59.8 -69.6 121
vertex 106.1 -30.7 66.4
vertex 82.1 -52.5 92.8
endloop
endfacet
facet normal -0.81 0.45 -0.38
outer loop
vertex 106.1 -30.7 66.4
vertex 117.6 -35.3 36.8
vertex 115.3 -36.6 40.1
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 117.6 -35.3 36.8
vertex 123 -36.2 24.2
vertex 121.5 -41.5 21.4
endloop
endfacet
facet normal -0.83 0.4 -0.39
outer loop
vertex 106.1 -30.7 66.4
vertex 123 -36.2 24.2
vertex 117.6 -35.3 36.8
endloop
endfacet
facet normal -0.81 0.44 -0.37
outer loop
vertex 59.8 -69.6 121
vertex 108 -26.2 67.6
vertex 106.1 -30.7 66.4
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 59.8 -69.6 121
vertex 88.4 -15.7 121
vertex 108 -26.2 67.6
endloop
endfacet
facet normal -0.84 -0.5 -0.21
outer loop
vertex 88.4 -15.7 121
vertex 108.1 -26.2 67.2
vertex 108 -26.2 67.6
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 106.1 -30.7 66.4
vertex 118.7 -29.1 41.4
vertex 123 -36.2 24.2
endloop
endfacet
facet normal -0.78 0.48 -0.39
outer loop
vertex 118.7 -29.1 41.4
vertex 119.1 -28.2 41.7
vertex 123 -36.2 24.2
endloop
endfacet
facet normal -0.47 0.76 -0.45
outer loop
vertex 119.1 -28.2 41.7
vertex 122.9 -28.9 36.6
vertex 123 -36.2 24.2
endloop
endfacet
facet normal -0.36 -0.92 -0.13
outer loop
vertex 82.3 -80.9 68
vertex 80.8 -80.8 71.4
vertex 79 -79.7 68.6
endloop
endfacet
facet normal -0.48 -0.88 -0.037
outer loop
vertex 79 -79.7 68.6
vertex 80.8 -80.8 71.4
vertex 78.5 -79.5 70.3
endloop
endfacet
facet normal -0.71 -0.69 -0.13
outer loop
vertex 79 -79.7 68.6
vertex 78.5 -79.5 70.3
vertex 59.8 -69.6 121
endloop
endfacet
facet normal -0.51 -0.86 -0.02
outer loop
vertex 59.8 -69.6 121
vertex 78.5 -79.5 70.3
vertex 59.6 -69.5 121.8
endloop
endfacet
facet normal -0.44 -0.9 -0.022
outer loop
vertex 36.8 -57.3 48.6
vertex 36.1 -57 50.3
vertex 33.7 -55.8 49.2
endloop
endfacet
facet normal 0.35 -0.89 0.3
outer loop
vertex 36.1 -57 50.3
vertex 36.8 -57.3 48.6
vertex 17.5 -47.1 101.2
endloop
endfacet
facet normal -0.47 -0.88 -0.0063
outer loop
vertex 59.8 -69.6 121
vertex 59.6 -69.5 121.8
vertex 17.5 -47.1 101.2
endloop
endfacet
facet normal -0.49 -0.87 0.042
outer loop
vertex 17.5 -47.1 101.2
vertex 59.6 -69.5 121.8
vertex 17.2 -46.9 101.9
endloop
endfacet
facet normal -0.81 -0.56 -0.19
outer loop
vertex 36.1 -57 50.3
vertex 17.5 -47.1 101.2
vertex 17.2 -46.9 101.9
endloop
endfacet
facet normal 0.34 -0.18 -0.92
outer loop
vertex 59.8 -69.6 121
vertex 17.5 -47.1 101.2
vertex 46.2 6.8 101.2
endloop
endfacet
facet normal 0.34 -0.18 -0.92
outer loop
vertex 59.8 -69.6 121
vertex 46.2 6.8 101.2
vertex 88.4 -15.7 121
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 17.5 -47.1 101.2
vertex 36.8 -57.3 48.6
vertex 60.7 -51.1 4.9
endloop
endfacet
facet normal 0.85 -0.34 0.4
outer loop
vertex 17.5 -47.1 101.2
vertex 60.7 -51.1 4.9
vertex 61.9 -50.3 3
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 17.5 -47.1 101.2
vertex 61.9 -50.3 3
vertex 38.1 -37.8 68
endloop
endfacet
facet normal 0.81 -0.43 0.38
outer loop
vertex 17.5 -47.1 101.2
vertex 38.1 -37.8 68
vertex 37.3 -34.7 73.2
endloop
endfacet
facet normal 0.81 -0.45 0.38
outer loop
vertex 38.1 -37.8 68
vertex 61.9 -50.3 3
vertex 40 -36.7 65.3
endloop
endfacet
facet normal 0.8 -0.47 0.38
outer loop
vertex 40 -36.7 65.3
vertex 61.9 -50.3 3
vertex 63.3 -48.9 1.8
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 40 -36.7 65.3
vertex 63.3 -48.9 1.8
vertex 41 -35.5 64.5
endloop
endfacet
facet normal 0.82 -0.42 0.38
outer loop
vertex 41 -35.5 64.5
vertex 63.3 -48.9 1.8
vertex 64.5 -46.9 1.4
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 41 -35.5 64.5
vertex 64.5 -46.9 1.4
vertex 43.3 -30.8 64.8
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 17.5 -47.1 101.2
vertex 37.3 -34.7 73.2
vertex 39.9 -30.1 72.9
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 43.3 -30.8 64.8
vertex 64.5 -46.9 1.4
vertex 78.3 -20.9 1.4
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 42.2 -28.5 69.7
vertex 43.3 -30.8 64.8
vertex 78.3 -20.9 1.4
endloop
endfacet
facet normal 0.78 -0.52 0.35
outer loop
vertex 42.2 -28.5 69.7
vertex 78.3 -20.9 1.4
vertex 78.7 -20.3 1.4
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 42.2 -28.5 69.7
vertex 78.7 -20.3 1.4
vertex 79.8 -17.6 2.1
endloop
endfacet
facet normal -0.75 -0.44 -0.49
outer loop
vertex 41.4 -28.8 71.2
vertex 42.2 -28.5 69.7
vertex 79.8 -17.6 2.1
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 41.4 -28.8 71.2
vertex 79.8 -17.6 2.1
vertex 63.9 -8.2 46.5
endloop
endfacet
facet normal 0.82 -0.34 0.46
outer loop
vertex 39.9 -30.1 72.9
vertex 41.4 -28.8 71.2
vertex 63.9 -8.2 46.5
endloop
endfacet
facet normal 0.82 -0.42 0.39
outer loop
vertex 17.5 -47.1 101.2
vertex 39.9 -30.1 72.9
vertex 63.9 -8.2 46.5
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 63.9 -8.2 46.5
vertex 79.8 -17.6 2.1
vertex 80.8 -13.4 4.7
endloop
endfacet
facet normal 0.82 -0.43 0.39
outer loop
vertex 17.5 -47.1 101.2
vertex 63.9 -8.2 46.5
vertex 65.7 -3.7 47.7
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 17.5 -47.1 101.2
vertex 65.7 -3.7 47.7
vertex 46.2 6.8 101.2
endloop
endfacet
facet normal 0.51 -0.79 0.34
outer loop
vertex 46.2 6.8 101.2
vertex 65.7 -3.7 47.7
vertex 65.9 -3.7 47.4
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 63.9 -8.2 46.5
vertex 80.8 -13.4 4.7
vertex 76.5 -6.6 21.5
endloop
endfacet
facet normal 0.78 -0.48 0.39
outer loop
vertex 76.5 -6.6 21.5
vertex 80.8 -13.4 4.7
vertex 76.9 -5.7 21.8
endloop
endfacet
facet normal 0.98 0.034 0.21
outer loop
vertex 76.9 -5.7 21.8
vertex 80.8 -13.4 4.7
vertex 78.2 -5.2 15.6
endloop
endfacet
facet normal -0.82 0.43 -0.39
outer loop
vertex 33.7 -55.8 49.2
vertex 34.9 -53.5 49.2
vertex 37.4 -55.6 41.6
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 14.9 -42.9 103.7
vertex 32.9 -42.4 65.9
vertex 34.9 -53.5 49.2
endloop
endfacet
facet normal -0.81 0.45 -0.38
outer loop
vertex 14.9 -42.9 103.7
vertex 30.9 -38.8 74.4
vertex 32.9 -42.4 65.9
endloop
endfacet
facet normal -0.81 0.44 -0.39
outer loop
vertex 34.9 -53.5 49.2
vertex 32.9 -42.4 65.9
vertex 37.4 -55.6 41.6
endloop
endfacet
facet normal -0.81 0.44 -0.39
outer loop
vertex 32.9 -42.4 65.9
vertex 37.2 -40.1 59.5
vertex 37.4 -55.6 41.6
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 37.2 -40.1 59.5
vertex 59.6 -49.1 1.7
vertex 37.4 -55.6 41.6
endloop
endfacet
facet normal -0.82 0.43 -0.39
outer loop
vertex 14.9 -42.9 103.7
vertex 33.1 -31 78.4
vertex 30.9 -38.8 74.4
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 37.2 -40.1 59.5
vertex 41.8 -33.7 56.8
vertex 59.6 -49.1 1.7
endloop
endfacet
facet normal -0.82 0.42 -0.38
outer loop
vertex 41.8 -33.7 56.8
vertex 63 -44 0
vertex 59.6 -49.1 1.7
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 14.9 -42.9 103.7
vertex 38.1 -23.6 76.3
vertex 33.1 -31 78.4
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 41.8 -33.7 56.8
vertex 44.3 -26.8 59.5
vertex 63 -44 0
endloop
endfacet
facet normal -0.82 0.42 -0.38
outer loop
vertex 44.3 -26.8 59.5
vertex 43.5 -21.3 67.3
vertex 63 -44 0
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 43.5 -21.3 67.3
vertex 78 -15 1.1
vertex 63 -44 0
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 43.5 -21.3 67.3
vertex 78.2 -10.6 5.6
vertex 78 -15 1.1
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 43.5 -21.3 67.3
vertex 42.4 8.8 103.7
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 38.1 -23.6 76.3
vertex 42.4 8.8 103.7
vertex 43.5 -21.3 67.3
endloop
endfacet
facet normal -0.81 0.43 -0.38
outer loop
vertex 14.9 -42.9 103.7
vertex 42.4 8.8 103.7
vertex 38.1 -23.6 76.3
endloop
endfacet
facet normal 0.098 -0.97 0.23
outer loop
vertex 42.4 8.8 103.7
vertex 43.6 8.1 100.2
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal -0.74 0.55 -0.38
outer loop
vertex 43.6 8.1 100.2
vertex 43.9 8.5 100.2
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal -0.15 -0.98 0.14
outer loop
vertex 43.9 8.5 100.2
vertex 44.6 8.1 98.2
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal -0.82 0.42 -0.38
outer loop
vertex 44.6 8.1 98.2
vertex 74.4 -4.4 20.6
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal -0.78 0.5 -0.38
outer loop
vertex 44.6 8.1 98.2
vertex 70.3 -1.6 32.7
vertex 74.4 -4.4 20.6
endloop
endfacet
facet normal -0.8 0.46 -0.38
outer loop
vertex 44.6 8.1 98.2
vertex 45.7 11.5 100
vertex 70.3 -1.6 32.7
endloop
endfacet
facet normal -0.4 0.81 -0.43
outer loop
vertex 74.4 -4.4 20.6
vertex 78.2 -5.2 15.6
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 70.3 -1.6 32.7
vertex 75.9 -0.8 21.6
vertex 74.4 -4.4 20.6
endloop
endfacet
facet normal -0.46 -0.85 -0.25
outer loop
vertex 33.7 -55.8 49.2
vertex 37.4 -55.6 41.6
vertex 36.8 -57.3 48.6
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -43.9 -11.6 103.7
vertex -64.7 -2 48.5
vertex -52.7 2.9 68.5
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -52.7 2.9 68.5
vertex -64.7 -2 48.5
vertex -54.2 6.4 61.4
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -43.9 -11.6 103.7
vertex -52.7 2.9 68.5
vertex -47.2 6 76.8
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -54.2 6.4 61.4
vertex -64.7 -2 48.5
vertex -73.9 20.4 3.7
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -54.2 6.4 61.4
vertex -73.9 20.4 3.7
vertex -53.7 9.6 58.8
endloop
endfacet
facet normal 0.8 -0.46 -0.38
outer loop
vertex -53.7 9.6 58.8
vertex -73.9 20.4 3.7
vertex -73.9 21.9 1.9
endloop
endfacet
facet normal 0.82 -0.42 -0.38
outer loop
vertex -53.7 9.6 58.8
vertex -73.9 21.9 1.9
vertex -53 12 57.7
endloop
endfacet
facet normal 0.83 -0.4 -0.38
outer loop
vertex -53 12 57.7
vertex -73.9 21.9 1.9
vertex -73.5 23.9 0.7
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -53 12 57.7
vertex -73.5 23.9 0.7
vertex -52 14.4 57.1
endloop
endfacet
facet normal 0.8 -0.46 -0.38
outer loop
vertex -52 14.4 57.1
vertex -73.5 23.9 0.7
vertex -72.5 26 0.3
endloop
endfacet
facet normal 0.81 -0.44 -0.39
outer loop
vertex -43.9 -11.6 103.7
vertex -47.2 6 76.8
vertex -41.3 16.2 77.7
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -52 14.4 57.1
vertex -72.5 26 0.3
vertex -48.6 20.1 57.9
endloop
endfacet
facet normal 0.81 -0.45 -0.38
outer loop
vertex -48.6 20.1 57.9
vertex -72.5 26 0.3
vertex -43.3 24 64.6
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -43.3 24 64.6
vertex -72.5 26 0.3
vertex -58.7 51.9 0.3
endloop
endfacet
facet normal 0.82 -0.42 -0.38
outer loop
vertex -41.5 23.1 69.5
vertex -43.3 24 64.6
vertex -58.7 51.9 0.3
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -41.5 23.1 69.5
vertex -58.7 51.9 0.3
vertex -57.2 54.5 0.6
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -41.5 23.1 69.5
vertex -57.2 54.5 0.6
vertex -55.1 57 2.3
endloop
endfacet
facet normal 0.96 -0.12 -0.26
outer loop
vertex -41 22 71.9
vertex -41.5 23.1 69.5
vertex -55.1 57 2.3
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -41 22 71.9
vertex -55.1 57 2.3
vertex -53.4 58.4 4.3
endloop
endfacet
facet normal 0.81 -0.45 -0.39
outer loop
vertex -41 22 71.9
vertex -53.4 58.4 4.3
vertex -52.5 58.9 5.6
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -41 22 71.9
vertex -52.5 58.9 5.6
vertex -16.2 40.5 103.7
endloop
endfacet
facet normal 0.82 -0.43 -0.39
outer loop
vertex -41.3 16.2 77.7
vertex -41 22 71.9
vertex -16.2 40.5 103.7
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -43.9 -11.6 103.7
vertex -41.3 16.2 77.7
vertex -16.2 40.5 103.7
endloop
endfacet
facet normal -0.66 -0.74 0.11
outer loop
vertex -16.2 40.5 103.7
vertex -52.5 58.9 5.6
vertex -18.2 41.5 98.2
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -18.2 41.5 98.2
vertex -52.5 58.9 5.6
vertex -45.3 59.2 20.6
endloop
endfacet
facet normal 0.83 -0.41 -0.38
outer loop
vertex -18.2 41.5 98.2
vertex -45.3 59.2 20.6
vertex -40.6 57.4 32.7
endloop
endfacet
facet normal 0.84 -0.38 -0.38
outer loop
vertex -18.2 41.5 98.2
vertex -40.6 57.4 32.7
vertex -15.9 44.3 100.5
endloop
endfacet
facet normal 0.9 0.096 -0.43
outer loop
vertex -45.3 59.2 20.6
vertex -52.5 58.9 5.6
vertex -48 61.9 15.6
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -40.6 57.4 32.7
vertex -45.3 59.2 20.6
vertex -43.1 62.4 21.6
endloop
endfacet
facet normal -0.41 -0.91 -0.027
outer loop
vertex -48.5 -12 101.9
vertex -48.9 -11.8 101.2
vertex -67.4 -2 50.3
endloop
endfacet
facet normal -0.88 -0.42 0.24
outer loop
vertex -67.4 -2 50.3
vertex -48.9 -11.8 101.2
vertex -68.1 -1.5 48.6
endloop
endfacet
facet normal -0.51 -0.86 -0.044
outer loop
vertex -65.1 -3.3 49.2
vertex -67.4 -2 50.3
vertex -68.1 -1.5 48.6
endloop
endfacet
facet normal -0.46 -0.89 0.012
outer loop
vertex -48.9 -11.8 101.2
vertex -48.5 -12 101.9
vertex -90.9 10.5 121.8
endloop
endfacet
facet normal -0.47 -0.88 0.0061
outer loop
vertex -48.9 -11.8 101.2
vertex -90.9 10.5 121.8
vertex -91.1 10.6 121
endloop
endfacet
facet normal -0.52 -0.85 0.023
outer loop
vertex -91.1 10.6 121
vertex -90.9 10.5 121.8
vertex -109.8 20.6 70.3
endloop
endfacet
facet normal -0.27 -0.96 -0.091
outer loop
vertex -91.1 10.6 121
vertex -109.8 20.6 70.3
vertex -110.3 20.9 68.6
endloop
endfacet
facet normal -0.46 -0.89 -0.023
outer loop
vertex -110.3 20.9 68.6
vertex -109.8 20.6 70.3
vertex -112.2 21.8 71.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -76.3 21.7 4.9
vertex -68.1 -1.5 48.6
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -76.4 23.2 3
vertex -76.3 21.7 4.9
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -52.6 10.4 68
vertex -76.4 23.2 3
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -49.6 11.5 73.2
vertex -52.6 10.4 68
endloop
endfacet
facet normal -0.81 0.43 0.38
outer loop
vertex -52.6 10.4 68
vertex -52.7 12.6 65.3
vertex -76.4 23.2 3
endloop
endfacet
facet normal -0.81 0.43 0.38
outer loop
vertex -52.7 12.6 65.3
vertex -75.9 25.2 1.8
vertex -76.4 23.2 3
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -52.7 12.6 65.3
vertex -52.3 14.1 64.5
vertex -75.9 25.2 1.8
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -52.3 14.1 64.5
vertex -75 27.3 1.4
vertex -75.9 25.2 1.8
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -52.3 14.1 64.5
vertex -49.7 18.7 64.8
vertex -75 27.3 1.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -47.2 16.3 72.9
vertex -49.6 11.5 73.2
endloop
endfacet
facet normal -0.81 0.43 0.38
outer loop
vertex -49.7 18.7 64.8
vertex -61.2 53.2 1.4
vertex -75 27.3 1.4
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -47.3 19 69.7
vertex -61.2 53.2 1.4
vertex -49.7 18.7 64.8
endloop
endfacet
facet normal -0.8 0.46 0.39
outer loop
vertex -47.3 19 69.7
vertex -60.8 53.9 1.4
vertex -61.2 53.2 1.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -47.3 19 69.7
vertex -59.2 56.3 2.1
vertex -60.8 53.9 1.4
endloop
endfacet
facet normal -0.54 0.7 0.48
outer loop
vertex -47 18.2 71.2
vertex -59.2 56.3 2.1
vertex -47.3 19 69.7
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -47 18.2 71.2
vertex -42.6 48.4 46.5
vertex -59.2 56.3 2.1
endloop
endfacet
facet normal -0.79 0.45 0.41
outer loop
vertex -47.2 16.3 72.9
vertex -42.6 48.4 46.5
vertex -47 18.2 71.2
endloop
endfacet
facet normal -0.83 0.42 0.37
outer loop
vertex -48.9 -11.8 101.2
vertex -42.6 48.4 46.5
vertex -47.2 16.3 72.9
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -42.6 48.4 46.5
vertex -56.5 59.4 4.4
vertex -59.2 56.3 2.1
endloop
endfacet
facet normal -0.81 0.43 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -39.9 52.4 47.7
vertex -42.6 48.4 46.5
endloop
endfacet
facet normal -0.81 0.43 0.38
outer loop
vertex -48.9 -11.8 101.2
vertex -20.2 42 101.2
vertex -39.9 52.4 47.7
endloop
endfacet
facet normal -0.34 0.89 0.3
outer loop
vertex -20.2 42 101.2
vertex -39.9 52.5 47.4
vertex -39.9 52.4 47.7
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -42.6 48.4 46.5
vertex -48.3 59.7 21.5
vertex -56.5 59.4 4.4
endloop
endfacet
facet normal -0.8 0.46 0.38
outer loop
vertex -48.3 59.7 21.5
vertex -47.7 60.5 21.8
vertex -56.5 59.4 4.4
endloop
endfacet
facet normal -0.52 0.83 0.21
outer loop
vertex -47.7 60.5 21.8
vertex -48 61.9 15.6
vertex -56.5 59.4 4.4
endloop
endfacet
facet normal -0.34 0.18 -0.92
outer loop
vertex -20.2 42 101.2
vertex -48.9 -11.8 101.2
vertex -91.1 10.6 121
endloop
endfacet
facet normal -0.34 0.18 -0.92
outer loop
vertex -20.2 42 101.2
vertex -91.1 10.6 121
vertex -62.5 64.5 121
endloop
endfacet
facet normal -0.092 -0.45 -0.89
outer loop
vertex -64.7 -2 48.5
vertex -65.1 -3.3 49.2
vertex -68.1 -1.5 48.6
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -91.1 10.6 121
vertex -110.3 20.9 68.6
vertex -118.6 44.2 24.7
endloop
endfacet
facet normal 0.79 -0.47 -0.39
outer loop
vertex -91.1 10.6 121
vertex -118.6 44.2 24.7
vertex -118.6 45.7 22.9
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -91.1 10.6 121
vertex -118.6 45.7 22.9
vertex -94.2 32.7 89.5
endloop
endfacet
facet normal -0.62 0.7 0.36
outer loop
vertex -94.2 32.7 89.5
vertex -118.6 45.7 22.9
vertex -94.8 33 87.9
endloop
endfacet
facet normal 0.84 -0.39 -0.38
outer loop
vertex -94.8 33 87.9
vertex -118.6 45.7 22.9
vertex -113 43 37.9
endloop
endfacet
facet normal 0.81 -0.44 -0.39
outer loop
vertex -91.1 10.6 121
vertex -94.2 32.7 89.5
vertex -91.8 34 93.1
endloop
endfacet
facet normal 0.83 -0.41 -0.38
outer loop
vertex -94.8 33 87.9
vertex -113 43 37.9
vertex -95.1 33.8 86.4
endloop
endfacet
facet normal 0.83 -0.4 -0.38
outer loop
vertex -95.1 33.8 86.4
vertex -113 43 37.9
vertex -112.4 43.2 39
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -113 43 37.9
vertex -118.6 45.7 22.9
vertex -112.9 45.1 35.7
endloop
endfacet
facet normal 0.81 -0.45 -0.38
outer loop
vertex -95.1 33.8 86.4
vertex -112.4 43.2 39
vertex -95 35.1 85.1
endloop
endfacet
facet normal 0.77 -0.5 -0.38
outer loop
vertex -95 35.1 85.1
vertex -112.4 43.2 39
vertex -111.6 43.9 39.7
endloop
endfacet
facet normal 0.81 -0.45 -0.38
outer loop
vertex -112.9 45.1 35.7
vertex -118.6 45.7 22.9
vertex -118.1 47.6 21.7
endloop
endfacet
facet normal 0.83 -0.41 -0.38
outer loop
vertex -95 35.1 85.1
vertex -111.6 43.9 39.7
vertex -111 45.1 39.7
endloop
endfacet
facet normal 0.82 -0.42 -0.38
outer loop
vertex -95 35.1 85.1
vertex -111 45.1 39.7
vertex -94.6 36.6 84.3
endloop
endfacet
facet normal 0.84 -0.4 -0.38
outer loop
vertex -94.6 36.6 84.3
vertex -111 45.1 39.7
vertex -110.8 46.2 39
endloop
endfacet
facet normal 0.82 -0.42 -0.38
outer loop
vertex -112.9 45.1 35.7
vertex -118.1 47.6 21.7
vertex -117.2 49.7 21.3
endloop
endfacet
facet normal 0.75 -0.54 -0.38
outer loop
vertex -94.6 36.6 84.3
vertex -110.8 46.2 39
vertex -111 46.7 37.9
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -112.9 45.1 35.7
vertex -117.2 49.7 21.3
vertex -111 46.7 37.9
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -94.6 36.6 84.3
vertex -111 46.7 37.9
vertex -93.9 38.2 84
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -91.1 10.6 121
vertex -91.8 34 93.1
vertex -89.5 38.7 92.8
endloop
endfacet
facet normal 0.79 -0.48 -0.38
outer loop
vertex -93.9 38.2 84
vertex -111 46.7 37.9
vertex -92.9 39.6 84.3
endloop
endfacet
facet normal 0.79 -0.47 -0.38
outer loop
vertex -111 46.7 37.9
vertex -117.2 49.7 21.3
vertex -92.9 39.6 84.3
endloop
endfacet
facet normal 0.82 -0.42 -0.38
outer loop
vertex -92.9 39.6 84.3
vertex -117.2 49.7 21.3
vertex -90.9 41.7 86.3
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -90.9 41.7 86.3
vertex -117.2 49.7 21.3
vertex -106.3 55.9 37.5
endloop
endfacet
facet normal 0.81 -0.43 -0.38
outer loop
vertex -89.5 41.5 89.5
vertex -90.9 41.7 86.3
vertex -106.3 55.9 37.5
endloop
endfacet
facet normal 0.83 -0.41 -0.38
outer loop
vertex -89.5 41.5 89.5
vertex -106.3 55.9 37.5
vertex -104.6 56 41.1
endloop
endfacet
facet normal 0.82 -0.41 -0.39
outer loop
vertex -106.3 55.9 37.5
vertex -117.2 49.7 21.3
vertex -106.8 57.1 35.2
endloop
endfacet
facet normal 0.81 -0.44 -0.37
outer loop
vertex -106.8 57.1 35.2
vertex -117.2 49.7 21.3
vertex -105.5 61.5 32.8
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -89.5 41.5 89.5
vertex -104.6 56 41.1
vertex -101 61.5 42.5
endloop
endfacet
facet normal 0.81 -0.44 -0.39
outer loop
vertex -89.5 41.5 89.5
vertex -101 61.5 42.5
vertex -101.6 65.3 36.9
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -101.6 65.3 36.9
vertex -105.5 61.5 32.8
vertex -101.5 79 21.6
endloop
endfacet
facet normal 0.82 -0.43 -0.39
outer loop
vertex -105.5 61.5 32.8
vertex -117.2 49.7 21.3
vertex -101.5 79 21.6
endloop
endfacet
facet normal 0.81 -0.43 -0.38
outer loop
vertex -89.5 41.5 89.5
vertex -101.6 65.3 36.9
vertex -101.5 79 21.6
endloop
endfacet
facet normal 0.81 -0.44 -0.39
outer loop
vertex -89.5 41.5 89.5
vertex -101.5 79 21.6
vertex -96.5 73.9 37.9
endloop
endfacet
facet normal 0.75 -0.51 -0.42
outer loop
vertex -89.2 40.7 91
vertex -89.5 41.5 89.5
vertex -96.5 73.9 37.9
endloop
endfacet
facet normal 0.83 -0.41 -0.37
outer loop
vertex -89.2 40.7 91
vertex -96.5 73.9 37.9
vertex -95.5 74.4 39.6
endloop
endfacet
facet normal 0.83 -0.4 -0.38
outer loop
vertex -96.5 73.9 37.9
vertex -101.5 79 21.6
vertex -96.5 76 35.7
endloop
endfacet
facet normal 0.81 -0.44 -0.39
outer loop
vertex -89.2 40.7 91
vertex -95.5 74.4 39.6
vertex -94.2 77.3 39
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -89.2 40.7 91
vertex -94.2 77.3 39
vertex -84.8 70.8 66.4
endloop
endfacet
facet normal 0.99 -0.11 0.046
outer loop
vertex -89.5 38.7 92.8
vertex -89.2 40.7 91
vertex -84.8 70.8 66.4
endloop
endfacet
facet normal 0.8 -0.44 -0.4
outer loop
vertex -91.1 10.6 121
vertex -89.5 38.7 92.8
vertex -84.8 70.8 66.4
endloop
endfacet
facet normal 0.8 -0.45 -0.38
outer loop
vertex -96.5 76 35.7
vertex -101.5 79 21.6
vertex -94.2 77.3 39
endloop
endfacet
facet normal 0.81 -0.43 -0.38
outer loop
vertex -94.2 77.3 39
vertex -101.5 79 21.6
vertex -97.9 82.3 25.5
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -84.8 70.8 66.4
vertex -94.2 77.3 39
vertex -97.9 82.3 25.5
endloop
endfacet
facet normal 0.81 -0.43 -0.38
outer loop
vertex -91.1 10.6 121
vertex -84.8 70.8 66.4
vertex -82.1 74.8 67.6
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -91.1 10.6 121
vertex -82.1 74.8 67.6
vertex -62.5 64.5 121
endloop
endfacet
facet normal 0.86 -0.33 -0.38
outer loop
vertex -62.5 64.5 121
vertex -82.1 74.8 67.6
vertex -82.2 75 67.2
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -84.8 70.8 66.4
vertex -97.9 82.3 25.5
vertex -90.5 82.1 41.4
endloop
endfacet
facet normal 0.85 -0.34 -0.4
outer loop
vertex -90.5 82.1 41.4
vertex -97.9 82.3 25.5
vertex -90 83 41.7
endloop
endfacet
facet normal 0.9 0.065 -0.44
outer loop
vertex -90 83 41.7
vertex -97.9 82.3 25.5
vertex -92.7 85.7 36.6
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -112.2 21.8 71.4
vertex -111 24.1 71.4
vertex -114.1 25 63.7
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -91 13.4 125.9
vertex -101.5 29.6 85.3
vertex -111 24.1 71.4
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -91 13.4 125.9
vertex -96.6 29 96.5
vertex -101.5 29.6 85.3
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -111 24.1 71.4
vertex -101.5 29.6 85.3
vertex -114.1 25 63.7
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -101.5 29.6 85.3
vertex -121.1 46.3 24.7
vertex -114.1 25 63.7
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -101.5 29.6 85.3
vertex -100.5 35.8 80.4
vertex -121.1 46.3 24.7
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -100.5 35.8 80.4
vertex -115 44.2 40.1
vertex -121.1 46.3 24.7
endloop
endfacet
facet normal -0.81 0.45 0.38
outer loop
vertex -115 44.2 40.1
vertex -115.1 46.8 36.8
vertex -121.1 46.3 24.7
endloop
endfacet
facet normal -0.81 0.44 0.39
outer loop
vertex -91 13.4 125.9
vertex -91.3 35.2 100.6
vertex -96.6 29 96.5
endloop
endfacet
facet normal -0.82 0.43 0.39
outer loop
vertex -115.1 46.8 36.8
vertex -120.6 48.9 22.9
vertex -121.1 46.3 24.7
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -100.5 35.8 80.4
vertex -99.2 39.4 79.2
vertex -115 44.2 40.1
endloop
endfacet
facet normal -0.81 0.45 0.38
outer loop
vertex -99.2 39.4 79.2
vertex -113.1 47.4 40.4
vertex -115 44.2 40.1
endloop
endfacet
facet normal -0.81 0.44 0.39
outer loop
vertex -115.1 46.8 36.8
vertex -119.7 51 22.4
vertex -120.6 48.9 22.9
endloop
endfacet
facet normal -0.82 0.42 0.39
outer loop
vertex -115.1 46.8 36.8
vertex -113.1 47.4 40.4
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.81 0.45 0.38
outer loop
vertex -99.2 39.4 79.2
vertex -97.1 42.9 79.5
vertex -113.1 47.4 40.4
endloop
endfacet
facet normal -0.83 0.41 0.39
outer loop
vertex -113.1 47.4 40.4
vertex -97.1 42.9 79.5
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -91 13.4 125.9
vertex -88 43.4 98.4
vertex -91.3 35.2 100.6
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -97.1 42.9 79.5
vertex -94.9 45.9 80.9
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -94.9 45.9 80.9
vertex -92.6 47.9 83.5
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -92.6 47.9 83.5
vertex -108.8 57.2 38.7
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.54 0.76 0.35
outer loop
vertex -92.6 47.9 83.5
vertex -108.1 57 40.2
vertex -108.8 57.2 38.7
endloop
endfacet
facet normal -0.81 0.45 0.37
outer loop
vertex -108.8 57.2 38.7
vertex -109.3 59.2 35.2
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -92.6 47.9 83.5
vertex -91.2 48.7 85.6
vertex -108.1 57 40.2
endloop
endfacet
facet normal -0.83 0.41 0.38
outer loop
vertex -91.2 48.7 85.6
vertex -107.3 57.3 41.6
vertex -108.1 57 40.2
endloop
endfacet
facet normal -0.93 0.075 0.36
outer loop
vertex -91.2 48.7 85.6
vertex -89.9 49.2 88.9
vertex -107.3 57.3 41.6
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -89.9 49.2 88.9
vertex -104.7 60.1 44.1
vertex -107.3 57.3 41.6
endloop
endfacet
facet normal -0.82 0.43 0.39
outer loop
vertex -109.3 59.2 35.2
vertex -106.2 65.3 35
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -89.9 49.2 88.9
vertex -103.2 65.8 40.8
vertex -104.7 60.1 44.1
endloop
endfacet
facet normal -0.81 0.43 0.38
outer loop
vertex -103.2 65.8 40.8
vertex -105.9 77 22.4
vertex -106.2 65.3 35
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -106.2 65.3 35
vertex -105.9 77 22.4
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.83 0.41 0.37
outer loop
vertex -89.9 49.2 88.9
vertex -105.9 77 22.4
vertex -103.2 65.8 40.8
endloop
endfacet
facet normal -0.24 0.87 0.42
outer loop
vertex -88.3 47.7 92.9
vertex -105.9 77 22.4
vertex -89.9 49.2 88.9
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -88.3 47.7 92.9
vertex -103.2 81.3 23.2
vertex -105.9 77 22.4
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -88.3 47.7 92.9
vertex -99.4 75.3 38.1
vertex -103.2 81.3 23.2
endloop
endfacet
facet normal -0.81 0.44 0.39
outer loop
vertex -88.3 47.7 92.9
vertex -97.3 76.6 41
vertex -99.4 75.3 38.1
endloop
endfacet
facet normal -0.82 0.42 0.38
outer loop
vertex -99.4 75.3 38.1
vertex -97.1 79.3 38.6
vertex -103.2 81.3 23.2
endloop
endfacet
facet normal -0.85 0.38 0.36
outer loop
vertex -88.3 47.7 92.9
vertex -97.1 79.3 38.6
vertex -97.3 76.6 41
endloop
endfacet
facet normal -0.81 0.44 0.38
outer loop
vertex -97.1 79.3 38.6
vertex -99.7 83.9 27.7
vertex -103.2 81.3 23.2
endloop
endfacet
facet normal -0.8 0.45 0.38
outer loop
vertex -97.1 79.3 38.6
vertex -63.3 65.5 125.9
vertex -99.7 83.9 27.7
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -88.3 47.7 92.9
vertex -63.3 65.5 125.9
vertex -97.1 79.3 38.6
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -88 43.4 98.4
vertex -63.3 65.5 125.9
vertex -88.3 47.7 92.9
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -91 13.4 125.9
vertex -63.3 65.5 125.9
vertex -88 43.4 98.4
endloop
endfacet
facet normal -0.52 0.78 0.34
outer loop
vertex -63.3 65.5 125.9
vertex -65.3 66.6 120.3
vertex -99.7 83.9 27.7
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -65.3 66.6 120.3
vertex -92.4 84.3 42.8
vertex -99.7 83.9 27.7
endloop
endfacet
facet normal -0.79 0.47 0.39
outer loop
vertex -65.3 66.6 120.3
vertex -87.7 82.4 54.8
vertex -92.4 84.3 42.8
endloop
endfacet
facet normal -0.7 0.6 0.38
outer loop
vertex -65.3 66.6 120.3
vertex -61.7 68.6 123.7
vertex -87.7 82.4 54.8
endloop
endfacet
facet normal -0.49 0.84 0.21
outer loop
vertex -92.4 84.3 42.8
vertex -92.7 85.7 36.6
vertex -99.7 83.9 27.7
endloop
endfacet
facet normal -0.82 0.42 0.39
outer loop
vertex -87.7 82.4 54.8
vertex -90.3 87.5 43.8
vertex -92.4 84.3 42.8
endloop
endfacet
facet normal -0.61 -0.77 -0.17
outer loop
vertex -112.2 21.8 71.4
vertex -114.1 25 63.7
vertex -110.3 20.9 68.6
endloop
endfacet
facet normal -0.37 -0.87 -0.32
outer loop
vertex 82.3 -80.9 68
vertex 79 -79.7 68.6
vertex 102.9 -73.6 24.7
endloop
endfacet
facet normal -0.24 -0.93 -0.27
outer loop
vertex 82.3 -80.9 68
vertex 102.9 -73.6 24.7
vertex 106.7 -74.3 23.7
endloop
endfacet
facet normal -0.21 -0.95 -0.25
outer loop
vertex 36.8 -57.3 48.6
vertex 37.4 -55.6 41.6
vertex 60.7 -51.1 4.9
endloop
endfacet
facet normal -0.14 -0.9 -0.42
outer loop
vertex -73.9 20.4 3.7
vertex -64.7 -2 48.5
vertex -68.1 -1.5 48.6
endloop
endfacet
facet normal -0.57 -0.77 -0.3
outer loop
vertex -73.9 20.4 3.7
vertex -68.1 -1.5 48.6
vertex -76.3 21.7 4.9
endloop
endfacet
facet normal -0.43 -0.83 -0.36
outer loop
vertex -118.6 44.2 24.7
vertex -110.3 20.9 68.6
vertex -114.1 25 63.7
endloop
endfacet
facet normal 0.46 0.89 -0.0034
outer loop
vertex 82 -78.6 71.4
vertex 62.1 -68 125.9
vertex 87 -81.2 74.2
endloop
endfacet
facet normal 0.47 0.88 -0.028
outer loop
vertex 29.5 -50.7 47.4
vertex 28.1 -49.9 49.3
vertex 34.9 -53.5 49.2
endloop
endfacet
facet normal 0.47 0.88 -0.0016
outer loop
vertex 28.1 -49.9 49.3
vertex 15 -42.9 85.2
vertex 34.9 -53.5 49.2
endloop
endfacet
facet normal 0.51 0.86 -0.016
outer loop
vertex -44 -11.6 85.2
vertex -57.1 -4.6 49.3
vertex -58.7 -3.7 47.3
endloop
endfacet
facet normal 0.49 0.87 -0.007
outer loop
vertex -38.2 -14.7 101
vertex -57.1 -4.6 49.3
vertex -44 -11.6 85.2
endloop
endfacet
facet normal 0.47 0.88 0.0019
outer loop
vertex 62.1 -68 125.9
vertex 67.7 -71 128.6
vertex 87 -81.2 74.2
endloop
endfacet
facet normal 0.49 0.87 -0.0024
outer loop
vertex 62.1 -68 125.9
vertex 59.6 -66.6 124.7
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.46 0.89 0.014
outer loop
vertex 59.6 -66.6 124.7
vertex 17.7 -44.4 103.9
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.48 0.88 -0.034
outer loop
vertex 59.9 -66.8 123.8
vertex 17.7 -44.4 103.9
vertex 59.6 -66.6 124.7
endloop
endfacet
facet normal 0.47 0.89 0.009
outer loop
vertex 17.7 -44.4 103.9
vertex 17.3 -44.2 104.9
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.47 0.88 0
outer loop
vertex 17.3 -44.2 104.9
vertex 17.3 -44.2 120
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.47 0.88 0
outer loop
vertex 17.3 -44.2 120
vertex 17.3 -44.2 138.2
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 17.3 -44.2 104.9
vertex 17.2 -44.1 119.2
vertex 17.3 -44.2 120
endloop
endfacet
facet normal 0.46 0.89 -0.047
outer loop
vertex 17.3 -44.2 138.2
vertex 17.2 -44.1 139.1
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.45 0.89 -0.0031
outer loop
vertex 17.3 -44.2 104.9
vertex 16.4 -43.7 117.8
vertex 17.2 -44.1 119.2
endloop
endfacet
facet normal 0.47 0.88 0.02
outer loop
vertex 17.2 -44.1 139.1
vertex 16.4 -43.7 140.4
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.47 0.88 -0.001
outer loop
vertex 17.3 -44.2 104.9
vertex 15.1 -43 117.2
vertex 16.4 -43.7 117.8
endloop
endfacet
facet normal 0.47 0.88 -0.019
outer loop
vertex 16.4 -43.7 140.4
vertex 15.1 -43 141.1
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.47 0.88 -0.0016
outer loop
vertex 15.1 -43 141.1
vertex 15 -42.9 166.6
vertex 62.3 -68.1 130.3
endloop
endfacet
facet normal 0.47 0.88 0.0026
outer loop
vertex 15 -42.9 85.2
vertex 14.9 -42.9 103.7
vertex 34.9 -53.5 49.2
endloop
endfacet
facet normal 0.48 0.88 -0.00055
outer loop
vertex 17.3 -44.2 104.9
vertex 14.9 -42.9 103.7
vertex 15.1 -43 117.2
endloop
endfacet
facet normal 0.45 0.89 3e-17
outer loop
vertex 14.9 -42.9 103.7
vertex 14.7 -42.8 117.1
vertex 15.1 -43 117.2
endloop
endfacet
facet normal 0.62 0.79 0.0033
outer loop
vertex 15 -42.9 85.2
vertex 14.7 -42.8 117.1
vertex 14.9 -42.9 103.7
endloop
endfacet
facet normal 0.45 0.89 -0.0018
outer loop
vertex 15.1 -43 141.1
vertex 14.7 -42.8 141.1
vertex 15 -42.9 166.6
endloop
endfacet
facet normal 0.32 0.95 0
outer loop
vertex 14.7 -42.8 141.1
vertex 14.7 -42.8 167
vertex 15 -42.9 166.6
endloop
endfacet
facet normal 0.71 0.71 0.0044
outer loop
vertex 15 -42.9 85.2
vertex 14.6 -42.7 117.1
vertex 14.7 -42.8 117.1
endloop
endfacet
facet normal 0.71 0.71 0
outer loop
vertex 14.7 -42.8 141.1
vertex 14.6 -42.7 141.1
vertex 14.7 -42.8 167
endloop
endfacet
facet normal 0.56 0.83 0.0011
outer loop
vertex 14.6 -42.7 141.1
vertex 14.4 -42.6 167.5
vertex 14.7 -42.8 167
endloop
endfacet
facet normal 0.48 0.88 0.0005
outer loop
vertex 15 -42.9 85.2
vertex 13.5 -42.1 117.4
vertex 14.6 -42.7 117.1
endloop
endfacet
facet normal 0.48 0.88 0.0003
outer loop
vertex 14.6 -42.7 141.1
vertex 13.5 -42.1 140.9
vertex 14.4 -42.6 167.5
endloop
endfacet
facet normal 0.41 0.91 -0.0035
outer loop
vertex 15 -42.9 85.2
vertex 12.4 -41.6 118.5
vertex 13.5 -42.1 117.4
endloop
endfacet
facet normal 0.41 0.91 0.0032
outer loop
vertex 13.5 -42.1 140.9
vertex 12.4 -41.6 139.8
vertex 14.4 -42.6 167.5
endloop
endfacet
facet normal 0.65 0.76 0.021
outer loop
vertex 15 -42.9 85.2
vertex 12 -41.3 120
vertex 12.4 -41.6 118.5
endloop
endfacet
facet normal 0.65 0.76 -0.019
outer loop
vertex 12.4 -41.6 139.8
vertex 12 -41.3 138.2
vertex 14.4 -42.6 167.5
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex 12 -41.3 120
vertex 11.8 -41.2 102.3
vertex 12 -41.3 138.2
endloop
endfacet
facet normal 0.47 0.88 -0.00029
outer loop
vertex 15 -42.9 85.2
vertex 11.8 -41.2 102.3
vertex 12 -41.3 120
endloop
endfacet
facet normal 0.47 0.88 0.0011
outer loop
vertex 15 -42.9 85.2
vertex 9.2 -39.8 101
vertex 11.8 -41.2 102.3
endloop
endfacet
facet normal 0.46 0.89 -9.8e-05
outer loop
vertex 11.8 -41.2 102.3
vertex 6.8 -38.6 106.8
vertex 12 -41.3 138.2
endloop
endfacet
facet normal 0.45 0.9 0.0033
outer loop
vertex 12 -41.3 138.2
vertex 6.8 -38.6 106.8
vertex 14.4 -42.6 167.5
endloop
endfacet
facet normal 0.47 0.88 -0.00056
outer loop
vertex 6.8 -38.6 106.8
vertex -4.5 -32.6 100.1
vertex 14.4 -42.6 167.5
endloop
endfacet
facet normal 0.47 0.88 -0.00024
outer loop
vertex -4.5 -32.6 100.1
vertex -20.1 -24.3 215.4
vertex 14.4 -42.6 167.5
endloop
endfacet
facet normal 0.49 0.87 0.007
outer loop
vertex 28.1 -49.9 49.3
vertex 9.2 -39.8 101
vertex 15 -42.9 85.2
endloop
endfacet
facet normal 0.47 0.88 -5.6e-05
outer loop
vertex -4.5 -32.6 100.1
vertex -23.5 -22.5 100.1
vertex -20.1 -24.3 215.4
endloop
endfacet
facet normal 0.48 0.88 -0.00037
outer loop
vertex -23.5 -22.5 100.1
vertex -27.3 -20.4 179.5
vertex -20.1 -24.3 215.4
endloop
endfacet
facet normal 0.48 0.88 0.00027
outer loop
vertex -27.3 -20.4 179.5
vertex -29.9 -19 193.6
vertex -20.1 -24.3 215.4
endloop
endfacet
facet normal 0.47 0.88 0.003
outer loop
vertex -29.9 -19 193.6
vertex -32.9 -17.5 223.2
vertex -20.1 -24.3 215.4
endloop
endfacet
facet normal 0.47 0.88 -0.0007
outer loop
vertex -23.5 -22.5 100.1
vertex -33.1 -17.3 168.8
vertex -27.3 -20.4 179.5
endloop
endfacet
facet normal 0.47 0.88 -0.0011
outer loop
vertex -23.5 -22.5 100.1
vertex -39.8 -13.8 109.9
vertex -33.1 -17.3 168.8
endloop
endfacet
facet normal 0.47 0.88 0.0024
outer loop
vertex -29.9 -19 193.6
vertex -40.2 -13.6 202.2
vertex -32.9 -17.5 223.2
endloop
endfacet
facet normal 0.46 0.89 0.00026
outer loop
vertex -39.8 -13.8 109.9
vertex -38.1 -14.7 165.4
vertex -33.1 -17.3 168.8
endloop
endfacet
facet normal 0.48 0.88 -0.00047
outer loop
vertex -39.8 -13.8 109.9
vertex -40.9 -13.2 106.6
vertex -38.1 -14.7 165.4
endloop
endfacet
facet normal 0.42 0.91 0.0031
outer loop
vertex -40.9 -13.2 106.6
vertex -41 -13.2 120
vertex -38.1 -14.7 165.4
endloop
endfacet
facet normal 0.46 0.89 0
outer loop
vertex -41 -13.2 120
vertex -41 -13.2 138.2
vertex -38.1 -14.7 165.4
endloop
endfacet
facet normal 0.69 0.73 0.0051
outer loop
vertex -40.9 -13.2 106.6
vertex -41.1 -13.1 119.2
vertex -41 -13.2 120
endloop
endfacet
facet normal 0.61 0.79 -0.021
outer loop
vertex -41 -13.2 138.2
vertex -41.1 -13.1 139.1
vertex -38.1 -14.7 165.4
endloop
endfacet
facet normal 0.47 0.88 0.00027
outer loop
vertex -40.2 -13.6 202.2
vertex -46.4 -10.3 225.4
vertex -32.9 -17.5 223.2
endloop
endfacet
facet normal 0.48 0.88 -0.00099
outer loop
vertex -41.1 -13.1 139.1
vertex -41.6 -12.8 164.3
vertex -38.1 -14.7 165.4
endloop
endfacet
facet normal 0.45 0.89 1.5e-16
outer loop
vertex -40.9 -13.2 106.6
vertex -41.9 -12.7 117.8
vertex -41.1 -13.1 119.2
endloop
endfacet
facet normal 0.44 0.9 -0.0018
outer loop
vertex -41.1 -13.1 139.1
vertex -41.9 -12.7 140.4
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal 0.47 0.88 0.0024
outer loop
vertex -40.9 -13.2 106.6
vertex -42.2 -12.5 102.9
vertex -41.9 -12.7 117.8
endloop
endfacet
facet normal 0.47 0.88 0.0023
outer loop
vertex -42.2 -12.5 102.9
vertex -43.2 -12 117.2
vertex -41.9 -12.7 117.8
endloop
endfacet
facet normal 0.47 0.88 -0.0023
outer loop
vertex -41.9 -12.7 140.4
vertex -43.2 -12 141.1
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal 0.55 0.83 0.0095
outer loop
vertex -42.2 -12.5 102.9
vertex -43.5 -11.8 117.1
vertex -43.2 -12 117.2
endloop
endfacet
facet normal 0.55 0.83 -0.0096
outer loop
vertex -43.2 -12 141.1
vertex -43.5 -11.8 141.1
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal 0.45 0.89 -0.0031
outer loop
vertex -42.2 -12.5 102.9
vertex -43.7 -11.7 117.1
vertex -43.5 -11.8 117.1
endloop
endfacet
facet normal 0.45 0.89 0.0019
outer loop
vertex -43.5 -11.8 141.1
vertex -43.7 -11.7 141.1
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal 0.47 0.88 -0.00039
outer loop
vertex -42.2 -12.5 102.9
vertex -43.9 -11.6 103.7
vertex -43.7 -11.7 117.1
endloop
endfacet
facet normal 0.47 0.88 -0.0025
outer loop
vertex -42.2 -12.5 102.9
vertex -44 -11.6 85.2
vertex -43.9 -11.6 103.7
endloop
endfacet
facet normal 0.48 0.88 -0.0043
outer loop
vertex -38.2 -14.7 101
vertex -44 -11.6 85.2
vertex -42.2 -12.5 102.9
endloop
endfacet
facet normal 0.48 0.88 -0.00059
outer loop
vertex -43.9 -11.6 103.7
vertex -44.8 -11.1 117.4
vertex -43.7 -11.7 117.1
endloop
endfacet
facet normal 0.48 0.88 -0.0017
outer loop
vertex -43.7 -11.7 141.1
vertex -44.8 -11.1 140.9
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal 0.47 0.88 0.00042
outer loop
vertex -44.8 -11.1 140.9
vertex -45.2 -10.9 164.1
vertex -41.6 -12.8 164.3
endloop
endfacet
facet normal 0.41 0.91 -0.0065
outer loop
vertex -43.9 -11.6 103.7
vertex -45.9 -10.6 118.5
vertex -44.8 -11.1 117.4
endloop
endfacet
facet normal 0.41 0.91 -0.0007
outer loop
vertex -44.8 -11.1 140.9
vertex -45.9 -10.6 139.8
vertex -45.2 -10.9 164.1
endloop
endfacet
facet normal 0.45 0.89 0
outer loop
vertex -43.9 -11.6 103.7
vertex -46.3 -10.4 120
vertex -45.9 -10.6 118.5
endloop
endfacet
facet normal 0.45 0.89 -0.0021
outer loop
vertex -45.9 -10.6 139.8
vertex -46.3 -10.4 138.2
vertex -45.2 -10.9 164.1
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -46.3 -10.4 120
vertex -46.3 -10.3 104.9
vertex -46.3 -10.4 138.2
endloop
endfacet
facet normal 0.48 0.88 0.0058
outer loop
vertex -43.9 -11.6 103.7
vertex -46.3 -10.3 104.9
vertex -46.3 -10.4 120
endloop
endfacet
facet normal 0.44 0.9 0.0027
outer loop
vertex -46.3 -10.3 104.9
vertex -46.7 -10.1 103.9
vertex -46.3 -10.4 138.2
endloop
endfacet
facet normal 0.47 0.88 0.0012
outer loop
vertex -92.7 14.3 126.7
vertex -111 24.1 71.4
vertex -115.9 26.7 74.2
endloop
endfacet
facet normal 0.47 0.88 0.0015
outer loop
vertex -91 13.4 125.9
vertex -111 24.1 71.4
vertex -92.7 14.3 126.7
endloop
endfacet
facet normal 0.49 0.87 0.0019
outer loop
vertex -46.7 -10.1 103.9
vertex -50.3 -8.2 165.2
vertex -46.3 -10.4 138.2
endloop
endfacet
facet normal 0.47 0.88 -0.0028
outer loop
vertex -46.3 -10.4 138.2
vertex -50.3 -8.2 165.2
vertex -45.2 -10.9 164.1
endloop
endfacet
facet normal 0.47 0.88 -0.00018
outer loop
vertex -40.2 -13.6 202.2
vertex -54.5 -6 199
vertex -46.4 -10.3 225.4
endloop
endfacet
facet normal 0.48 0.88 -0.0026
outer loop
vertex -44 -11.6 85.2
vertex -58.7 -3.7 47.3
vertex -43.9 -11.6 103.7
endloop
endfacet
facet normal 0.46 0.89 -0.00025
outer loop
vertex -46.7 -10.1 103.9
vertex -58.9 -3.7 172.5
vertex -50.3 -8.2 165.2
endloop
endfacet
facet normal 0.47 0.88 0.00043
outer loop
vertex -54.5 -6 199
vertex -60 -3.1 221.3
vertex -46.4 -10.3 225.4
endloop
endfacet
facet normal 0.47 0.88 0.00045
outer loop
vertex -54.5 -6 199
vertex -61.1 -2.5 186.8
vertex -60 -3.1 221.3
endloop
endfacet
facet normal 0.47 0.88 0.00028
outer loop
vertex -61.1 -2.5 186.8
vertex -71.2 2.9 212.5
vertex -60 -3.1 221.3
endloop
endfacet
facet normal 0.47 0.88 -0.0024
outer loop
vertex -58.9 -3.7 172.5
vertex -71.2 2.9 212.5
vertex -61.1 -2.5 186.8
endloop
endfacet
facet normal 0.48 0.88 0.0044
outer loop
vertex -46.7 -10.1 103.9
vertex -71.2 2.9 212.5
vertex -58.9 -3.7 172.5
endloop
endfacet
facet normal 0.47 0.88 -0.00029
outer loop
vertex -46.7 -10.1 103.9
vertex -76.9 5.9 162.9
vertex -71.2 2.9 212.5
endloop
endfacet
facet normal 0.47 0.88 -0.0011
outer loop
vertex -76.9 5.9 162.9
vertex -79.8 7.5 196.4
vertex -71.2 2.9 212.5
endloop
endfacet
facet normal 0.48 0.88 -0.00067
outer loop
vertex -76.9 5.9 162.9
vertex -81.3 8.3 177.6
vertex -79.8 7.5 196.4
endloop
endfacet
facet normal 0.47 0.88 1.9e-05
outer loop
vertex -46.7 -10.1 103.9
vertex -88.6 12.1 124.7
vertex -76.9 5.9 162.9
endloop
endfacet
facet normal 0.48 0.88 0.034
outer loop
vertex -46.7 -10.1 103.9
vertex -88.9 12.3 123.8
vertex -88.6 12.1 124.7
endloop
endfacet
facet normal 0.48 0.88 -0.0027
outer loop
vertex -88.6 12.1 124.7
vertex -91 13.4 125.9
vertex -76.9 5.9 162.9
endloop
endfacet
facet normal 0.47 0.88 0.00071
outer loop
vertex -91 13.4 125.9
vertex -92.7 14.3 126.7
vertex -76.9 5.9 162.9
endloop
endfacet
facet normal 0.48 0.88 -0.005
outer loop
vertex -92.7 14.3 126.7
vertex -115.9 26.7 74.2
vertex -96.7 16.5 128.6
endloop
endfacet
facet normal 0.28 0.96 0.06
outer loop
vertex -64.7 -2 48.5
vertex -43.9 -11.6 103.7
vertex -58.7 -3.7 47.3
endloop
endfacet
facet normal -0.34 0.19 0.92
outer loop
vertex 62.1 -68 125.9
vertex 87.7 -14.8 124.4
vertex 59.6 -66.6 124.7
endloop
endfacet
facet normal -0.49 0.26 0.83
outer loop
vertex 62.1 -68 125.9
vertex 89.7 -15.8 125.9
vertex 87.7 -14.8 124.4
endloop
endfacet
facet normal -0.34 0.18 0.92
outer loop
vertex 59.9 -66.8 123.8
vertex 45.1 7.3 103.9
vertex 17.7 -44.4 103.9
endloop
endfacet
facet normal -0.34 0.18 0.92
outer loop
vertex 59.9 -66.8 123.8
vertex 87.4 -15.2 123.8
vertex 45.1 7.3 103.9
endloop
endfacet
facet normal -0.82 0.44 -0.37
outer loop
vertex 59.6 -66.6 124.7
vertex 87.3 -15.1 124
vertex 59.9 -66.8 123.8
endloop
endfacet
facet normal -0.73 0.39 -0.56
outer loop
vertex 87.3 -15.1 124
vertex 87.4 -15.2 123.8
vertex 59.9 -66.8 123.8
endloop
endfacet
facet normal -0.78 0.43 0.46
outer loop
vertex 59.6 -66.6 124.7
vertex 87.7 -14.8 124.4
vertex 87.3 -15.1 124
endloop
endfacet
facet normal 0.81 -0.43 0.41
outer loop
vertex 44.8 7.5 104.9
vertex 17.3 -44.2 104.9
vertex 17.7 -44.4 103.9
endloop
endfacet
facet normal 0.83 -0.44 0.34
outer loop
vertex 44.8 7.5 104.9
vertex 17.7 -44.4 103.9
vertex 45.1 7.3 103.9
endloop
endfacet
facet normal -0.36 0.19 0.92
outer loop
vertex 17.3 -44.2 104.9
vertex 42.4 8.8 103.7
vertex 14.9 -42.9 103.7
endloop
endfacet
facet normal -0.36 0.19 0.92
outer loop
vertex 17.3 -44.2 104.9
vertex 44.8 7.5 104.9
vertex 42.4 8.8 103.7
endloop
endfacet
facet normal 0.87 -0.46 -0.17
outer loop
vertex 17.3 -44.2 120
vertex 17.2 -44.1 119.2
vertex 44.8 7.5 120
endloop
endfacet
facet normal 0.87 -0.46 -0.17
outer loop
vertex 44.7 7.6 119.2
vertex 44.8 7.5 120
vertex 17.2 -44.1 119.2
endloop
endfacet
facet normal 0.74 -0.4 -0.54
outer loop
vertex 17.2 -44.1 119.2
vertex 16.4 -43.7 117.8
vertex 44.7 7.6 119.2
endloop
endfacet
facet normal 0.74 -0.4 -0.54
outer loop
vertex 43.9 8 117.8
vertex 44.7 7.6 119.2
vertex 16.4 -43.7 117.8
endloop
endfacet
facet normal 0.33 -0.18 -0.93
outer loop
vertex 16.4 -43.7 117.8
vertex 15.1 -43 117.2
vertex 43.9 8 117.8
endloop
endfacet
facet normal 0.33 -0.18 -0.93
outer loop
vertex 42.6 8.7 117.2
vertex 43.9 8 117.8
vertex 15.1 -43 117.2
endloop
endfacet
facet normal 0.19 -0.1 -0.98
outer loop
vertex 15.1 -43 117.2
vertex 14.7 -42.8 117.1
vertex 42.6 8.7 117.2
endloop
endfacet
facet normal 0.19 -0.1 -0.98
outer loop
vertex 42.2 8.9 117.1
vertex 42.6 8.7 117.2
vertex 14.7 -42.8 117.1
endloop
endfacet
facet normal 0.88 -0.47 0
outer loop
vertex 17.3 -44.2 138.2
vertex 17.3 -44.2 120
vertex 33.3 -14.1 128.2
endloop
endfacet
facet normal 0.88 -0.47 0.00045
outer loop
vertex 17.3 -44.2 138.2
vertex 33.3 -14.1 128.2
vertex 35.9 -9.2 135.6
endloop
endfacet
facet normal 0.88 -0.47 -0.013
outer loop
vertex 33.3 -14.1 128.2
vertex 17.3 -44.2 120
vertex 35.6 -9.6 123.2
endloop
endfacet
facet normal 0.88 -0.47 0
outer loop
vertex 38.8 -3.8 132.4
vertex 38.8 -3.8 125.2
vertex 44.8 7.5 138.2
endloop
endfacet
facet normal 0.88 -0.47 0.0048
outer loop
vertex 35.9 -9.2 135.6
vertex 38.8 -3.8 132.4
vertex 44.8 7.5 138.2
endloop
endfacet
facet normal 0.88 -0.47 -0.0058
outer loop
vertex 17.3 -44.2 138.2
vertex 35.9 -9.2 135.6
vertex 44.8 7.5 138.2
endloop
endfacet
facet normal 0.88 -0.47 0
outer loop
vertex 44.8 7.5 138.2
vertex 38.8 -3.8 125.2
vertex 44.8 7.5 120
endloop
endfacet
facet normal 0.88 -0.48 -0.023
outer loop
vertex 38.8 -3.8 125.2
vertex 35.6 -9.6 123.2
vertex 44.8 7.5 120
endloop
endfacet
facet normal 0.88 -0.47 0.029
outer loop
vertex 35.6 -9.6 123.2
vertex 17.3 -44.2 120
vertex 44.8 7.5 120
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.7 -42.8 141.1
vertex 15.1 -43 141.1
vertex 42.2 8.9 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.6 8.7 141.1
vertex 42.2 8.9 141.1
vertex 15.1 -43 141.1
endloop
endfacet
facet normal 0.38 -0.2 0.9
outer loop
vertex 15.1 -43 141.1
vertex 16.4 -43.7 140.4
vertex 42.6 8.7 141.1
endloop
endfacet
facet normal 0.38 -0.2 0.9
outer loop
vertex 43.9 8 140.4
vertex 42.6 8.7 141.1
vertex 16.4 -43.7 140.4
endloop
endfacet
facet normal 0.73 -0.39 0.57
outer loop
vertex 16.4 -43.7 140.4
vertex 17.2 -44.1 139.1
vertex 43.9 8 140.4
endloop
endfacet
facet normal 0.73 -0.39 0.57
outer loop
vertex 44.7 7.6 139.1
vertex 43.9 8 140.4
vertex 17.2 -44.1 139.1
endloop
endfacet
facet normal 0.87 -0.46 0.15
outer loop
vertex 17.2 -44.1 139.1
vertex 17.3 -44.2 138.2
vertex 44.7 7.6 139.1
endloop
endfacet
facet normal 0.87 -0.46 0.15
outer loop
vertex 44.8 7.5 138.2
vertex 44.7 7.6 139.1
vertex 17.3 -44.2 138.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.7 -42.8 117.1
vertex 14.6 -42.7 117.1
vertex 42 9 117.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.7 -42.8 117.1
vertex 42 9 117.1
vertex 42.2 8.9 117.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.7 -42.8 141.1
vertex 42 9 141.1
vertex 14.6 -42.7 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.7 -42.8 141.1
vertex 42.2 8.9 141.1
vertex 42 9 141.1
endloop
endfacet
facet normal -0.21 0.11 -0.97
outer loop
vertex 14.6 -42.7 117.1
vertex 13.5 -42.1 117.4
vertex 42 9 117.1
endloop
endfacet
facet normal -0.23 0.12 -0.97
outer loop
vertex 41 9.5 117.4
vertex 42 9 117.1
vertex 13.5 -42.1 117.4
endloop
endfacet
facet normal -0.59 0.32 -0.74
outer loop
vertex 13.5 -42.1 117.4
vertex 12.4 -41.6 118.5
vertex 41 9.5 117.4
endloop
endfacet
facet normal -0.58 0.31 -0.75
outer loop
vertex 39.9 10.1 118.5
vertex 41 9.5 117.4
vertex 12.4 -41.6 118.5
endloop
endfacet
facet normal -0.84 0.45 -0.31
outer loop
vertex 12.4 -41.6 118.5
vertex 12 -41.3 120
vertex 39.9 10.1 118.5
endloop
endfacet
facet normal -0.85 0.45 -0.29
outer loop
vertex 39.5 10.3 120
vertex 39.9 10.1 118.5
vertex 12 -41.3 120
endloop
endfacet
facet normal -0.84 0.45 0.3
outer loop
vertex 12 -41.3 138.2
vertex 12.4 -41.6 139.8
vertex 39.5 10.3 138.2
endloop
endfacet
facet normal -0.85 0.45 0.27
outer loop
vertex 39.9 10.1 139.8
vertex 39.5 10.3 138.2
vertex 12.4 -41.6 139.8
endloop
endfacet
facet normal -0.59 0.32 0.74
outer loop
vertex 12.4 -41.6 139.8
vertex 13.5 -42.1 140.9
vertex 39.9 10.1 139.8
endloop
endfacet
facet normal -0.58 0.31 0.75
outer loop
vertex 41 9.5 140.9
vertex 39.9 10.1 139.8
vertex 13.5 -42.1 140.9
endloop
endfacet
facet normal -0.14 0.074 0.99
outer loop
vertex 13.5 -42.1 140.9
vertex 14.6 -42.7 141.1
vertex 41 9.5 140.9
endloop
endfacet
facet normal -0.16 0.082 0.98
outer loop
vertex 42 9 141.1
vertex 41 9.5 140.9
vertex 14.6 -42.7 141.1
endloop
endfacet
facet normal -0.88 0.47 0
outer loop
vertex 12 -41.3 138.2
vertex 28 -11.2 127.5
vertex 12 -41.3 120
endloop
endfacet
facet normal -0.88 0.47 -0.003
outer loop
vertex 12 -41.3 138.2
vertex 30.2 -7 135.5
vertex 28 -11.2 127.5
endloop
endfacet
facet normal -0.88 0.47 -0.0076
outer loop
vertex 28 -11.2 127.5
vertex 30.6 -6.4 123.1
vertex 12 -41.3 120
endloop
endfacet
facet normal -0.88 0.47 0.0022
outer loop
vertex 33.4 -1.2 132.7
vertex 39.5 10.3 138.2
vertex 33.7 -0.6 125.8
endloop
endfacet
facet normal -0.88 0.48 -0.019
outer loop
vertex 30.2 -7 135.5
vertex 39.5 10.3 138.2
vertex 33.4 -1.2 132.7
endloop
endfacet
facet normal -0.88 0.47 0.026
outer loop
vertex 12 -41.3 138.2
vertex 39.5 10.3 138.2
vertex 30.2 -7 135.5
endloop
endfacet
facet normal -0.88 0.47 0
outer loop
vertex 39.5 10.3 138.2
vertex 39.5 10.3 120
vertex 33.7 -0.6 125.8
endloop
endfacet
facet normal -0.88 0.47 0.0021
outer loop
vertex 33.7 -0.6 125.8
vertex 39.5 10.3 120
vertex 30.6 -6.4 123.1
endloop
endfacet
facet normal -0.88 0.47 5.5e-05
outer loop
vertex 30.6 -6.4 123.1
vertex 39.5 10.3 120
vertex 12 -41.3 120
endloop
endfacet
facet normal 0.87 -0.46 -0.17
outer loop
vertex -41 -13.2 120
vertex -41.1 -13.1 119.2
vertex -13.5 38.5 120
endloop
endfacet
facet normal 0.88 -0.47 -0.11
outer loop
vertex -13.6 38.5 119.2
vertex -13.5 38.5 120
vertex -41.1 -13.1 119.2
endloop
endfacet
facet normal 0.74 -0.4 -0.54
outer loop
vertex -41.1 -13.1 119.2
vertex -41.9 -12.7 117.8
vertex -13.6 38.5 119.2
endloop
endfacet
facet normal 0.73 -0.39 -0.56
outer loop
vertex -14.4 39 117.8
vertex -13.6 38.5 119.2
vertex -41.9 -12.7 117.8
endloop
endfacet
facet normal 0.33 -0.18 -0.93
outer loop
vertex -41.9 -12.7 117.8
vertex -43.2 -12 117.2
vertex -14.4 39 117.8
endloop
endfacet
facet normal 0.33 -0.18 -0.93
outer loop
vertex -15.7 39.7 117.2
vertex -14.4 39 117.8
vertex -43.2 -12 117.2
endloop
endfacet
facet normal 0.24 -0.13 -0.96
outer loop
vertex -43.2 -12 117.2
vertex -43.5 -11.8 117.1
vertex -15.7 39.7 117.2
endloop
endfacet
facet normal 0.21 -0.11 -0.97
outer loop
vertex -16.1 39.8 117.1
vertex -15.7 39.7 117.2
vertex -43.5 -11.8 117.1
endloop
endfacet
facet normal 0.88 -0.47 0
outer loop
vertex -41 -13.2 138.2
vertex -41 -13.2 120
vertex -25 16.8 128.2
endloop
endfacet
facet normal 0.88 -0.47 0.0065
outer loop
vertex -41 -13.2 138.2
vertex -25 16.8 128.2
vertex -22.4 21.8 135.6
endloop
endfacet
facet normal 0.88 -0.47 -2e-16
outer loop
vertex -25 16.8 128.2
vertex -41 -13.2 120
vertex -22.6 21.3 123.2
endloop
endfacet
facet normal 0.88 -0.47 0
outer loop
vertex -19.5 27.2 132.4
vertex -19.5 27.2 125.2
vertex -13.5 38.5 138.2
endloop
endfacet
facet normal 0.88 -0.47 0.0048
outer loop
vertex -22.4 21.8 135.6
vertex -19.5 27.2 132.4
vertex -13.5 38.5 138.2
endloop
endfacet
facet normal 0.88 -0.47 -0.0058
outer loop
vertex -41 -13.2 138.2
vertex -22.4 21.8 135.6
vertex -13.5 38.5 138.2
endloop
endfacet
facet normal 0.88 -0.47 0
outer loop
vertex -13.5 38.5 138.2
vertex -19.5 27.2 125.2
vertex -13.5 38.5 120
endloop
endfacet
facet normal 0.88 -0.47 0.0061
outer loop
vertex -19.5 27.2 125.2
vertex -22.6 21.3 123.2
vertex -13.5 38.5 120
endloop
endfacet
facet normal 0.88 -0.47 -0.014
outer loop
vertex -22.6 21.3 123.2
vertex -41 -13.2 120
vertex -13.5 38.5 120
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.5 -11.8 141.1
vertex -43.2 -12 141.1
vertex -16.1 39.8 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -15.7 39.7 141.1
vertex -16.1 39.8 141.1
vertex -43.2 -12 141.1
endloop
endfacet
facet normal 0.38 -0.2 0.9
outer loop
vertex -43.2 -12 141.1
vertex -41.9 -12.7 140.4
vertex -15.7 39.7 141.1
endloop
endfacet
facet normal 0.38 -0.2 0.9
outer loop
vertex -14.4 39 140.4
vertex -15.7 39.7 141.1
vertex -41.9 -12.7 140.4
endloop
endfacet
facet normal 0.73 -0.39 0.57
outer loop
vertex -41.9 -12.7 140.4
vertex -41.1 -13.1 139.1
vertex -14.4 39 140.4
endloop
endfacet
facet normal 0.71 -0.38 0.59
outer loop
vertex -13.6 38.5 139.1
vertex -14.4 39 140.4
vertex -41.1 -13.1 139.1
endloop
endfacet
facet normal 0.87 -0.47 0.15
outer loop
vertex -41.1 -13.1 139.1
vertex -41 -13.2 138.2
vertex -13.6 38.5 139.1
endloop
endfacet
facet normal 0.88 -0.47 0.098
outer loop
vertex -13.5 38.5 138.2
vertex -13.6 38.5 139.1
vertex -41 -13.2 138.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43.5 -11.8 117.1
vertex -43.7 -11.7 117.1
vertex -16.3 39.9 117.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -43.5 -11.8 117.1
vertex -16.3 39.9 117.1
vertex -16.1 39.8 117.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.5 -11.8 141.1
vertex -16.3 39.9 141.1
vertex -43.7 -11.7 141.1
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -43.5 -11.8 141.1
vertex -16.1 39.8 141.1
vertex -16.3 39.9 141.1
endloop
endfacet
facet normal -0.21 0.11 -0.97
outer loop
vertex -43.7 -11.7 117.1
vertex -44.8 -11.1 117.4
vertex -16.3 39.9 117.1
endloop
endfacet
facet normal -0.22 0.12 -0.97
outer loop
vertex -17.3 40.5 117.4
vertex -16.3 39.9 117.1
vertex -44.8 -11.1 117.4
endloop
endfacet
facet normal -0.59 0.32 -0.74
outer loop
vertex -44.8 -11.1 117.4
vertex -45.9 -10.6 118.5
vertex -17.3 40.5 117.4
endloop
endfacet
facet normal -0.58 0.31 -0.75
outer loop
vertex -18.4 41.1 118.5
vertex -17.3 40.5 117.4
vertex -45.9 -10.6 118.5
endloop
endfacet
facet normal -0.85 0.45 -0.29
outer loop
vertex -45.9 -10.6 118.5
vertex -46.3 -10.4 120
vertex -18.4 41.1 118.5
endloop
endfacet
facet normal -0.85 0.45 -0.29
outer loop
vertex -18.8 41.3 120
vertex -18.4 41.1 118.5
vertex -46.3 -10.4 120
endloop
endfacet
facet normal -0.85 0.45 0.27
outer loop
vertex -46.3 -10.4 138.2
vertex -45.9 -10.6 139.8
vertex -18.8 41.3 138.2
endloop
endfacet
facet normal -0.85 0.45 0.27
outer loop
vertex -18.4 41.1 139.8
vertex -18.8 41.3 138.2
vertex -45.9 -10.6 139.8
endloop
endfacet
facet normal -0.59 0.32 0.74
outer loop
vertex -45.9 -10.6 139.8
vertex -44.8 -11.1 140.9
vertex -18.4 41.1 139.8
endloop
endfacet
facet normal -0.58 0.31 0.75
outer loop
vertex -17.3 40.5 140.9
vertex -18.4 41.1 139.8
vertex -44.8 -11.1 140.9
endloop
endfacet
facet normal -0.14 0.074 0.99
outer loop
vertex -44.8 -11.1 140.9
vertex -43.7 -11.7 141.1
vertex -17.3 40.5 140.9
endloop
endfacet
facet normal -0.15 0.079 0.99
outer loop
vertex -16.3 39.9 141.1
vertex -17.3 40.5 140.9
vertex -43.7 -11.7 141.1
endloop
endfacet
facet normal 0.36 -0.19 0.92
outer loop
vertex -43.9 -11.6 103.7
vertex -18.6 41.8 104.9
vertex -46.3 -10.3 104.9
endloop
endfacet
facet normal 0.36 -0.19 0.92
outer loop
vertex -43.9 -11.6 103.7
vertex -16.2 40.5 103.7
vertex -18.6 41.8 104.9
endloop
endfacet
facet normal -0.88 0.47 0
outer loop
vertex -46.3 -10.4 138.2
vertex -30.2 19.8 127.5
vertex -46.3 -10.4 120
endloop
endfacet
facet normal -0.88 0.47 0.0013
outer loop
vertex -46.3 -10.4 138.2
vertex -28 23.9 135.5
vertex -30.2 19.8 127.5
endloop
endfacet
facet normal -0.88 0.47 0.00089
outer loop
vertex -30.2 19.8 127.5
vertex -27.7 24.5 123.1
vertex -46.3 -10.4 120
endloop
endfacet
facet normal -0.88 0.47 0.0022
outer loop
vertex -24.9 29.8 132.7
vertex -18.8 41.3 138.2
vertex -24.6 30.4 125.8
endloop
endfacet
facet normal -0.88 0.47 0.0047
outer loop
vertex -28 23.9 135.5
vertex -18.8 41.3 138.2
vertex -24.9 29.8 132.7
endloop
endfacet
facet normal -0.88 0.47 -0.018
outer loop
vertex -46.3 -10.4 138.2
vertex -18.8 41.3 138.2
vertex -28 23.9 135.5
endloop
endfacet
facet normal -0.88 0.47 0
outer loop
vertex -18.8 41.3 138.2
vertex -18.8 41.3 120
vertex -24.6 30.4 125.8
endloop
endfacet
facet normal -0.88 0.47 -0.006
outer loop
vertex -24.6 30.4 125.8
vertex -18.8 41.3 120
vertex -27.7 24.5 123.1
endloop
endfacet
facet normal -0.88 0.47 0.01
outer loop
vertex -27.7 24.5 123.1
vertex -18.8 41.3 120
vertex -46.3 -10.4 120
endloop
endfacet
facet normal -0.81 0.43 0.41
outer loop
vertex -46.3 -10.3 104.9
vertex -19.1 41.5 104.1
vertex -46.7 -10.1 103.9
endloop
endfacet
facet normal -0.81 0.43 0.4
outer loop
vertex -19.1 41.5 104.1
vertex -19.2 41.5 103.9
vertex -46.7 -10.1 103.9
endloop
endfacet
facet normal -0.83 0.44 0.35
outer loop
vertex -46.3 -10.3 104.9
vertex -18.6 41.8 104.9
vertex -19.1 41.5 104.1
endloop
endfacet
facet normal -0.24 0.95 -0.2
outer loop
vertex -18.6 41.8 104.9
vertex -17.9 41.4 102.2
vertex -19.1 41.5 104.1
endloop
endfacet
facet normal 0.34 -0.18 0.92
outer loop
vertex -19.2 41.5 103.9
vertex -88.9 12.3 123.8
vertex -46.7 -10.1 103.9
endloop
endfacet
facet normal 0.34 -0.18 0.92
outer loop
vertex -19.2 41.5 103.9
vertex -61.4 64 123.8
vertex -88.9 12.3 123.8
endloop
endfacet
facet normal 0.82 -0.44 -0.37
outer loop
vertex -88.6 12.1 124.7
vertex -88.9 12.3 123.8
vertex -61.4 63.9 124
endloop
endfacet
facet normal 0.86 -0.46 -0.23
outer loop
vertex -61.4 63.9 124
vertex -88.9 12.3 123.8
vertex -61.4 64 123.8
endloop
endfacet
facet normal 0.83 -0.43 0.35
outer loop
vertex -88.6 12.1 124.7
vertex -61.4 63.9 124
vertex -61.4 64.3 124.5
endloop
endfacet
facet normal 0.36 -0.18 0.92
outer loop
vertex -61.4 64.3 124.5
vertex -91 13.4 125.9
vertex -88.6 12.1 124.7
endloop
endfacet
facet normal 0.47 -0.25 0.85
outer loop
vertex -61.4 64.3 124.5
vertex -63.3 65.5 125.9
vertex -91 13.4 125.9
endloop
endfacet
facet normal 0.79 0.43 -0.44
outer loop
vertex 91.2 -53.2 80.6
vertex 92.7 -47.5 88.9
vertex 92.4 -55.2 80.8
endloop
endfacet
facet normal 0.9 0.26 -0.34
outer loop
vertex 91.2 -53.2 80.6
vertex 91.5 -49.1 84.5
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal 0.44 0.8 -0.41
outer loop
vertex 91.5 -49.1 84.5
vertex 91.1 -47.7 86.8
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal 0.26 0.92 -0.28
outer loop
vertex 91.1 -47.7 86.8
vertex 90.5 -46.8 89.2
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal 0.3 0.95 0.0073
outer loop
vertex 90.5 -46.8 89.2
vertex 89.5 -46.5 91.7
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal 0.53 0.78 0.33
outer loop
vertex 89.5 -46.5 91.7
vertex 88.3 -46.7 94.1
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal 0.71 0.46 0.53
outer loop
vertex 88.3 -46.7 94.1
vertex 86.1 -50.1 100
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal -0.057 0.87 0.48
outer loop
vertex 88.3 -46.7 94.1
vertex 83.7 -50.2 99.9
vertex 86.1 -50.1 100
endloop
endfacet
facet normal -0.047 0.13 0.99
outer loop
vertex 83.7 -50.2 99.9
vertex 81.1 -58.8 100.9
vertex 86.1 -50.1 100
endloop
endfacet
facet normal -0.7 0.29 0.65
outer loop
vertex 83.7 -50.2 99.9
vertex 78.5 -60.8 99
vertex 81.1 -58.8 100.9
endloop
endfacet
facet normal -0.2 -0.52 0.83
outer loop
vertex 78.5 -60.8 99
vertex 79.7 -65.4 96.4
vertex 81.1 -58.8 100.9
endloop
endfacet
facet normal -0.88 -0.38 0.27
outer loop
vertex 78.5 -60.8 99
vertex 78.8 -66.7 91.6
vertex 79.7 -65.4 96.4
endloop
endfacet
facet normal -0.02 -0.96 0.26
outer loop
vertex 78.8 -66.7 91.6
vertex 83 -68.3 86.1
vertex 79.7 -65.4 96.4
endloop
endfacet
facet normal -0.47 -0.88 -0.11
outer loop
vertex 78.8 -66.7 91.6
vertex 80.8 -67.2 86.8
vertex 83 -68.3 86.1
endloop
endfacet
facet normal -0.51 -0.71 -0.48
outer loop
vertex 80.8 -67.2 86.8
vertex 82.7 -66.4 83.6
vertex 83 -68.3 86.1
endloop
endfacet
facet normal 0.065 -0.79 -0.61
outer loop
vertex 82.7 -66.4 83.6
vertex 85.1 -64.2 81
vertex 83 -68.3 86.1
endloop
endfacet
facet normal 0.37 -0.79 -0.48
outer loop
vertex 85.1 -64.2 81
vertex 88.2 -62.2 80.1
vertex 83 -68.3 86.1
endloop
endfacet
facet normal 0.52 -0.28 -0.81
outer loop
vertex 88.1 -60.1 79.3
vertex 89.4 -57.7 79.3
vertex 88.2 -62.2 80.1
endloop
endfacet
facet normal 0.61 -0.29 -0.73
outer loop
vertex 89.4 -57.7 79.3
vertex 92.4 -55.2 80.8
vertex 88.2 -62.2 80.1
endloop
endfacet
facet normal 0.36 0.12 -0.92
outer loop
vertex 89.4 -57.7 79.3
vertex 91.2 -53.2 80.6
vertex 92.4 -55.2 80.8
endloop
endfacet
facet normal 0.81 -0.44 0.38
outer loop
vertex 79.7 -65.4 96.4
vertex 83 -68.3 86.1
vertex 83.4 -61.9 92.6
endloop
endfacet
facet normal 0.81 -0.44 0.39
outer loop
vertex 79.7 -65.4 96.4
vertex 83.4 -61.9 92.6
vertex 81.1 -58.8 100.9
endloop
endfacet
facet normal 0.85 -0.4 0.34
outer loop
vertex 83.4 -61.9 92.6
vertex 83 -68.3 86.1
vertex 88.2 -62.2 80.1
endloop
endfacet
facet normal 0.76 -0.57 0.31
outer loop
vertex 83.4 -61.9 92.6
vertex 88.2 -62.2 80.1
vertex 87.4 -60.2 85.8
endloop
endfacet
facet normal 0.81 -0.43 0.39
outer loop
vertex 81.1 -58.8 100.9
vertex 83.4 -61.9 92.6
vertex 85.1 -56.2 95.4
endloop
endfacet
facet normal 0.82 -0.43 0.39
outer loop
vertex 81.1 -58.8 100.9
vertex 85.1 -56.2 95.4
vertex 86.1 -50.1 100
endloop
endfacet
facet normal 0.81 -0.51 0.29
outer loop
vertex 87.4 -60.2 85.8
vertex 88.2 -62.2 80.1
vertex 92.4 -55.2 80.8
endloop
endfacet
facet normal 0.82 -0.43 0.39
outer loop
vertex 86.1 -50.1 100
vertex 85.1 -56.2 95.4
vertex 88.1 -53.1 92.5
endloop
endfacet
facet normal 0.82 -0.44 0.38
outer loop
vertex 87.4 -60.2 85.8
vertex 92.4 -55.2 80.8
vertex 89.5 -54.6 87.7
endloop
endfacet
facet normal 0.8 -0.46 0.38
outer loop
vertex 89.5 -54.6 87.7
vertex 92.4 -55.2 80.8
vertex 88.1 -53.1 92.5
endloop
endfacet
facet normal 0.84 -0.38 0.38
outer loop
vertex 88.1 -53.1 92.5
vertex 92.4 -55.2 80.8
vertex 86.1 -50.1 100
endloop
endfacet
facet normal 0.82 -0.43 0.38
outer loop
vertex 86.1 -50.1 100
vertex 92.4 -55.2 80.8
vertex 92.7 -47.5 88.9
endloop
endfacet
facet normal 0.11 -0.48 -0.87
outer loop
vertex 41.8 -33.7 56.8
vertex 34.6 -40.3 59.5
vertex 40.1 -33 56.2
endloop
endfacet
facet normal 0.031 -0.41 -0.91
outer loop
vertex 41.8 -33.7 56.8
vertex 37.2 -40.1 59.5
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal 0.073 -0.95 -0.29
outer loop
vertex 37.2 -40.1 59.5
vertex 32.9 -42.4 65.9
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal -0.7 -0.6 -0.38
outer loop
vertex 32.9 -42.4 65.9
vertex 30.1 -40.8 68.5
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal -0.21 -0.92 0.34
outer loop
vertex 32.9 -42.4 65.9
vertex 30.9 -38.8 74.4
vertex 30.1 -40.8 68.5
endloop
endfacet
facet normal -0.81 -0.51 0.28
outer loop
vertex 30.9 -38.8 74.4
vertex 29.5 -36.1 75.2
vertex 30.1 -40.8 68.5
endloop
endfacet
facet normal -0.24 -0.39 0.89
outer loop
vertex 30.9 -38.8 74.4
vertex 33.1 -31 78.4
vertex 29.5 -36.1 75.2
endloop
endfacet
facet normal -0.65 -0.022 0.76
outer loop
vertex 33.1 -31 78.4
vertex 32.2 -28.8 77.7
vertex 29.5 -36.1 75.2
endloop
endfacet
facet normal -0.03 0.29 0.96
outer loop
vertex 33.1 -31 78.4
vertex 38.1 -23.6 76.3
vertex 32.2 -28.8 77.7
endloop
endfacet
facet normal -0.4 0.63 0.67
outer loop
vertex 38.1 -23.6 76.3
vertex 37.9 -21.3 74
vertex 32.2 -28.8 77.7
endloop
endfacet
facet normal 0.63 0.58 0.52
outer loop
vertex 38.1 -23.6 76.3
vertex 43.5 -21.3 67.3
vertex 37.9 -21.3 74
endloop
endfacet
facet normal 0.065 1 0.054
outer loop
vertex 43.5 -21.3 67.3
vertex 42.1 -21.1 65.3
vertex 37.9 -21.3 74
endloop
endfacet
facet normal 0.66 0.64 -0.4
outer loop
vertex 43.5 -21.3 67.3
vertex 42.7 -25.9 58.5
vertex 42.1 -21.1 65.3
endloop
endfacet
facet normal 0.63 0.67 -0.4
outer loop
vertex 43.5 -21.3 67.3
vertex 44.3 -26.8 59.5
vertex 42.7 -25.9 58.5
endloop
endfacet
facet normal 0.57 0.11 -0.81
outer loop
vertex 44.3 -26.8 59.5
vertex 41.8 -33.7 56.8
vertex 42.7 -25.9 58.5
endloop
endfacet
facet normal 0.38 0.15 -0.91
outer loop
vertex 40.1 -33 56.2
vertex 42.7 -25.9 58.5
vertex 41.8 -33.7 56.8
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 30.1 -40.8 68.5
vertex 29.5 -36.1 75.2
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 29.5 -36.1 75.2
vertex 33 -35.1 68.9
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 33 -35.1 68.9
vertex 37 -33.4 62.1
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 29.5 -36.1 75.2
vertex 32.2 -28.8 77.7
vertex 33 -35.1 68.9
endloop
endfacet
facet normal -0.81 0.43 -0.4
outer loop
vertex 37 -33.4 62.1
vertex 40.1 -33 56.2
vertex 34.6 -40.3 59.5
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 32.2 -28.8 77.7
vertex 34.7 -29.4 71.7
vertex 33 -35.1 68.9
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 32.2 -28.8 77.7
vertex 37.7 -26.3 68.8
vertex 34.7 -29.4 71.7
endloop
endfacet
facet normal -0.81 0.44 -0.39
outer loop
vertex 37 -33.4 62.1
vertex 39.1 -27.8 64
vertex 40.1 -33 56.2
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 32.2 -28.8 77.7
vertex 37.9 -21.3 74
vertex 37.7 -26.3 68.8
endloop
endfacet
facet normal -0.82 0.43 -0.39
outer loop
vertex 39.1 -27.8 64
vertex 42.7 -25.9 58.5
vertex 40.1 -33 56.2
endloop
endfacet
facet normal -0.81 0.45 -0.38
outer loop
vertex 39.1 -27.8 64
vertex 37.7 -26.3 68.8
vertex 42.7 -25.9 58.5
endloop
endfacet
facet normal -0.82 0.43 -0.38
outer loop
vertex 37.7 -26.3 68.8
vertex 37.9 -21.3 74
vertex 42.7 -25.9 58.5
endloop
endfacet
facet normal -0.81 0.44 -0.38
outer loop
vertex 37.9 -21.3 74
vertex 42.1 -21.1 65.3
vertex 42.7 -25.9 58.5
endloop
endfacet
facet normal 0.81 -0.44 -0.38
outer loop
vertex -45.5 5 76.3
vertex -51.5 2.2 66.7
vertex -52.2 9.1 57.3
endloop
endfacet
facet normal 0.81 -0.45 -0.38
outer loop
vertex -45.5 5 76.3
vertex -52.2 9.1 57.3
vertex -47.5 7.7 68.9
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -47.5 7.7 68.9
vertex -52.2 9.1 57.3
vertex -48.4 12 62.1
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -45.5 5 76.3
vertex -47.5 7.7 68.9
vertex -43.8 12.3 71.7
endloop
endfacet
facet normal 0.81 -0.43 -0.39
outer loop
vertex -45.5 5 76.3
vertex -43.8 12.3 71.7
vertex -40.6 13.4 77.2
endloop
endfacet
facet normal 0.82 -0.43 -0.39
outer loop
vertex -48.4 12 62.1
vertex -52.2 9.1 57.3
vertex -47.1 19 57.1
endloop
endfacet
facet normal 0.81 -0.45 -0.38
outer loop
vertex -40.6 13.4 77.2
vertex -43.8 12.3 71.7
vertex -42.8 16.6 68.8
endloop
endfacet
facet normal 0.81 -0.43 -0.4
outer loop
vertex -48.4 12 62.1
vertex -47.1 19 57.1
vertex -44.9 16.8 64
endloop
endfacet
facet normal 0.85 -0.36 -0.39
outer loop
vertex -44.9 16.8 64
vertex -47.1 19 57.1
vertex -42.8 16.6 68.8
endloop
endfacet
facet normal 0.82 -0.42 -0.39
outer loop
vertex -42.8 16.6 68.8
vertex -47.1 19 57.1
vertex -39 20.1 73
endloop
endfacet
facet normal 0.82 -0.43 -0.38
outer loop
vertex -40.6 13.4 77.2
vertex -42.8 16.6 68.8
vertex -39 20.1 73
endloop
endfacet
facet normal 0.81 -0.45 -0.38
outer loop
vertex -39 20.1 73
vertex -47.1 19 57.1
vertex -41.6 23.2 63.8
endloop
endfacet
facet normal 0.21 0.74 -0.64
outer loop
vertex -48.6 20.1 57.9
vertex -41.6 23.2 63.8
vertex -47.1 19 57.1
endloop
endfacet
facet normal 0.12 0.82 -0.57
outer loop
vertex -48.6 20.1 57.9
vertex -43.3 24 64.6
vertex -41.6 23.2 63.8
endloop
endfacet
facet normal 0.43 0.9 0.0083
outer loop
vertex -43.3 24 64.6
vertex -41.5 23.1 69.5
vertex -41.6 23.2 63.8
endloop
endfacet
facet normal 0.77 0.64 -0.0023
outer loop
vertex -41.5 23.1 69.5
vertex -39 20.1 73
vertex -41.6 23.2 63.8
endloop
endfacet
facet normal 0.6 0.77 0.23
outer loop
vertex -41.5 23.1 69.5
vertex -41 22 71.9
vertex -39 20.1 73
endloop
endfacet
facet normal 0.26 0.68 0.69
outer loop
vertex -41 22 71.9
vertex -41.3 16.2 77.7
vertex -39 20.1 73
endloop
endfacet
facet normal 0.85 0.12 0.52
outer loop
vertex -41.3 16.2 77.7
vertex -40.6 13.4 77.2
vertex -39 20.1 73
endloop
endfacet
facet normal 0.084 -0.15 0.98
outer loop
vertex -41.3 16.2 77.7
vertex -45.5 5 76.3
vertex -40.6 13.4 77.2
endloop
endfacet
facet normal 0.17 -0.19 0.97
outer loop
vertex -41.3 16.2 77.7
vertex -47.2 6 76.8
vertex -45.5 5 76.3
endloop
endfacet
facet normal -0.32 -0.8 0.51
outer loop
vertex -47.2 6 76.8
vertex -52.7 2.9 68.5
vertex -45.5 5 76.3
endloop
endfacet
facet normal -0.071 -0.94 0.32
outer loop
vertex -52.7 2.9 68.5
vertex -51.5 2.2 66.7
vertex -45.5 5 76.3
endloop
endfacet
facet normal -0.7 -0.69 -0.19
outer loop
vertex -52.7 2.9 68.5
vertex -54.2 6.4 61.4
vertex -51.5 2.2 66.7
endloop
endfacet
facet normal -0.11 -0.81 -0.58
outer loop
vertex -54.2 6.4 61.4
vertex -52.2 9.1 57.3
vertex -51.5 2.2 66.7
endloop
endfacet
facet normal -0.72 -0.37 -0.59
outer loop
vertex -54.2 6.4 61.4
vertex -53.7 9.6 58.8
vertex -52.2 9.1 57.3
endloop
endfacet
facet normal -0.72 -0.1 -0.69
outer loop
vertex -53.7 9.6 58.8
vertex -53 12 57.7
vertex -52.2 9.1 57.3
endloop
endfacet
facet normal -0.49 -0.014 -0.87
outer loop
vertex -53 12 57.7
vertex -52 14.4 57.1
vertex -52.2 9.1 57.3
endloop
endfacet
facet normal 0.3 -0.047 -0.95
outer loop
vertex -52 14.4 57.1
vertex -48.6 20.1 57.9
vertex -52.2 9.1 57.3
endloop
endfacet
facet normal -0.36 0.17 -0.92
outer loop
vertex -48.6 20.1 57.9
vertex -47.1 19 57.1
vertex -52.2 9.1 57.3
endloop
endfacet
facet normal -0.13 0.16 -0.98
outer loop
vertex -97.1 42.9 79.5
vertex -99.2 39.4 79.2
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.33 -0.19 -0.93
outer loop
vertex -99.2 39.4 79.2
vertex -100.5 35.8 80.4
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.92 -0.14 -0.37
outer loop
vertex -100.5 35.8 80.4
vertex -101.5 29.6 85.3
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.34 -0.42 -0.84
outer loop
vertex -101.5 29.6 85.3
vertex -103 31.8 84.8
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.83 -0.56 0.011
outer loop
vertex -101.5 29.6 85.3
vertex -101 29 92.2
vertex -103 31.8 84.8
endloop
endfacet
facet normal 0.091 -0.99 -0.093
outer loop
vertex -101.5 29.6 85.3
vertex -96.6 29 96.5
vertex -101 29 92.2
endloop
endfacet
facet normal -0.51 -0.68 0.52
outer loop
vertex -96.6 29 96.5
vertex -96.8 31 98.9
vertex -101 29 92.2
endloop
endfacet
facet normal 0.35 -0.71 0.62
outer loop
vertex -96.6 29 96.5
vertex -91.3 35.2 100.6
vertex -96.8 31 98.9
endloop
endfacet
facet normal -0.012 -0.36 0.93
outer loop
vertex -91.3 35.2 100.6
vertex -92.3 37.3 101.4
vertex -96.8 31 98.9
endloop
endfacet
facet normal 0.59 -0.023 0.8
outer loop
vertex -91.3 35.2 100.6
vertex -88 43.4 98.4
vertex -92.3 37.3 101.4
endloop
endfacet
facet normal 0.2 0.31 0.93
outer loop
vertex -88 43.4 98.4
vertex -89.3 46.3 97.7
vertex -92.3 37.3 101.4
endloop
endfacet
facet normal 0.84 0.45 0.31
outer loop
vertex -88 43.4 98.4
vertex -88.3 47.7 92.9
vertex -89.3 46.3 97.7
endloop
endfacet
facet normal 0.13 0.94 0.3
outer loop
vertex -88.3 47.7 92.9
vertex -89.9 49.2 88.9
vertex -89.3 46.3 97.7
endloop
endfacet
facet normal -0.12 0.99 -0.1
outer loop
vertex -91.2 48.7 85.6
vertex -95.8 47.8 82.2
vertex -89.9 49.2 88.9
endloop
endfacet
facet normal 0.15 0.89 -0.44
outer loop
vertex -91.2 48.7 85.6
vertex -92.6 47.9 83.5
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal 0.28 0.63 -0.73
outer loop
vertex -92.6 47.9 83.5
vertex -94.9 45.9 80.9
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal -0.15 0.51 -0.85
outer loop
vertex -94.9 45.9 80.9
vertex -97.1 42.9 79.5
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal -0.36 0.52 -0.77
outer loop
vertex -97.1 42.9 79.5
vertex -100.9 40.4 79.6
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -101 29 92.2
vertex -96.8 31 98.9
vertex -103 31.8 84.8
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -96.8 31 98.9
vertex -97.9 34.5 92.6
vertex -103 31.8 84.8
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -97.9 34.5 92.6
vertex -100.9 40.4 79.6
vertex -103 31.8 84.8
endloop
endfacet
facet normal -0.81 0.44 0.39
outer loop
vertex -97.9 34.5 92.6
vertex -98.8 38.8 85.8
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.82 0.43 0.38
outer loop
vertex -96.8 31 98.9
vertex -92.3 37.3 101.4
vertex -97.9 34.5 92.6
endloop
endfacet
facet normal -0.82 0.42 0.39
outer loop
vertex -92.3 37.3 101.4
vertex -94.2 39.1 95.4
vertex -97.9 34.5 92.6
endloop
endfacet
facet normal -0.8 0.46 0.39
outer loop
vertex -92.3 37.3 101.4
vertex -93.2 43.3 92.5
vertex -94.2 39.1 95.4
endloop
endfacet
facet normal -0.81 0.44 0.39
outer loop
vertex -98.8 38.8 85.8
vertex -95.3 43.6 87.7
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.82 0.43 0.37
outer loop
vertex -92.3 37.3 101.4
vertex -89.3 46.3 97.7
vertex -93.2 43.3 92.5
endloop
endfacet
facet normal -0.82 0.42 0.4
outer loop
vertex -95.3 43.6 87.7
vertex -95.8 47.8 82.2
vertex -100.9 40.4 79.6
endloop
endfacet
facet normal -0.83 0.41 0.39
outer loop
vertex -95.3 43.6 87.7
vertex -93.2 43.3 92.5
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal -0.83 0.41 0.39
outer loop
vertex -93.2 43.3 92.5
vertex -89.3 46.3 97.7
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal -0.53 0.8 0.3
outer loop
vertex -89.3 46.3 97.7
vertex -89.9 49.2 88.9
vertex -95.8 47.8 82.2
endloop
endfacet
facet normal -0.29 -0.78 -0.56
outer loop
vertex 102.9 -73.6 24.7
vertex 104.2 -72.8 22.9
vertex 106.7 -74.3 23.7
endloop
endfacet
facet normal -0.086 -0.58 -0.81
outer loop
vertex 104.2 -72.8 22.9
vertex 105.5 -71.3 21.7
vertex 106.7 -74.3 23.7
endloop
endfacet
facet normal 0.35 -0.42 -0.84
outer loop
vertex 105.5 -71.3 21.7
vertex 106.8 -69.4 21.3
vertex 106.7 -74.3 23.7
endloop
endfacet
facet normal 0.17 -0.44 -0.88
outer loop
vertex 109.2 -70.7 22.4
vertex 106.7 -74.3 23.7
vertex 106.8 -69.4 21.3
endloop
endfacet
facet normal -0.42 -0.83 -0.37
outer loop
vertex 37.4 -55.6 41.6
vertex 59.6 -49.1 1.7
vertex 60.7 -51.1 4.9
endloop
endfacet
facet normal -0.18 -0.86 -0.48
outer loop
vertex 61.9 -50.3 3
vertex 60.7 -51.1 4.9
vertex 59.6 -49.1 1.7
endloop
endfacet
facet normal 0.057 -0.68 -0.73
outer loop
vertex 63.3 -48.9 1.8
vertex 61.9 -50.3 3
vertex 59.6 -49.1 1.7
endloop
endfacet
facet normal 0.044 -0.34 -0.94
outer loop
vertex 59.6 -49.1 1.7
vertex 63 -44 0
vertex 63.3 -48.9 1.8
endloop
endfacet
facet normal 0.23 -0.32 -0.92
outer loop
vertex 64.5 -46.9 1.4
vertex 63.3 -48.9 1.8
vertex 63 -44 0
endloop
endfacet
facet normal -0.59 -0.65 -0.48
outer loop
vertex -76.3 21.7 4.9
vertex -76.4 23.2 3
vertex -73.9 20.4 3.7
endloop
endfacet
facet normal -0.56 -0.63 -0.53
outer loop
vertex -73.9 21.9 1.9
vertex -73.9 20.4 3.7
vertex -76.4 23.2 3
endloop
endfacet
facet normal -0.52 -0.34 -0.78
outer loop
vertex -76.4 23.2 3
vertex -75.9 25.2 1.8
vertex -73.9 21.9 1.9
endloop
endfacet
facet normal -0.54 -0.35 -0.76
outer loop
vertex -73.5 23.9 0.7
vertex -73.9 21.9 1.9
vertex -75.9 25.2 1.8
endloop
endfacet
facet normal -0.41 0.0044 -0.91
outer loop
vertex -75.9 25.2 1.8
vertex -75 27.3 1.4
vertex -73.5 23.9 0.7
endloop
endfacet
facet normal -0.4 0.014 -0.92
outer loop
vertex -72.5 26 0.3
vertex -73.5 23.9 0.7
vertex -75 27.3 1.4
endloop
endfacet
facet normal -0.62 -0.73 -0.29
outer loop
vertex -114.1 25 63.7
vertex -121.1 46.3 24.7
vertex -118.6 44.2 24.7
endloop
endfacet
facet normal -0.54 -0.65 -0.54
outer loop
vertex -118.6 45.7 22.9
vertex -118.6 44.2 24.7
vertex -121.1 46.3 24.7
endloop
endfacet
facet normal -0.6 -0.37 -0.71
outer loop
vertex -121.1 46.3 24.7
vertex -120.6 48.9 22.9
vertex -118.6 45.7 22.9
endloop
endfacet
facet normal -0.54 -0.34 -0.77
outer loop
vertex -118.1 47.6 21.7
vertex -118.6 45.7 22.9
vertex -120.6 48.9 22.9
endloop
endfacet
facet normal -0.44 -0.024 -0.9
outer loop
vertex -120.6 48.9 22.9
vertex -119.7 51 22.4
vertex -118.1 47.6 21.7
endloop
endfacet
facet normal -0.4 -0.0014 -0.92
outer loop
vertex -117.2 49.7 21.3
vertex -118.1 47.6 21.7
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.17 0.31 0.94
outer loop
vertex 87.4 -60.2 85.8
vertex 84.1 -56.5 84
vertex 83.2 -57.9 84.3
endloop
endfacet
facet normal 0.0045 0.55 0.83
outer loop
vertex 87.4 -60.2 85.8
vertex 83.2 -57.9 84.3
vertex 82.2 -59.1 85.1
endloop
endfacet
facet normal 0.095 0.81 0.57
outer loop
vertex 87.4 -60.2 85.8
vertex 82.2 -59.1 85.1
vertex 81.2 -59.9 86.4
endloop
endfacet
facet normal 0.074 0.96 0.28
outer loop
vertex 87.4 -60.2 85.8
vertex 81.2 -59.9 86.4
vertex 83.4 -61.9 92.6
endloop
endfacet
facet normal 0.2 0.95 0.23
outer loop
vertex 83.4 -61.9 92.6
vertex 81.2 -59.9 86.4
vertex 80.4 -60.1 87.9
endloop
endfacet
facet normal 0.49 0.87 0.021
outer loop
vertex 83.4 -61.9 92.6
vertex 80.4 -60.1 87.9
vertex 79.8 -59.8 89.5
endloop
endfacet
facet normal 0.69 0.6 -0.4
outer loop
vertex 83.4 -61.9 92.6
vertex 79.8 -59.8 89.5
vertex 79.5 -57.1 93.1
endloop
endfacet
facet normal 0.31 0.34 -0.89
outer loop
vertex 83.4 -61.9 92.6
vertex 79.5 -57.1 93.1
vertex 85.1 -56.2 95.4
endloop
endfacet
facet normal 0.4 -0.28 -0.87
outer loop
vertex 85.1 -56.2 95.4
vertex 79.5 -57.1 93.1
vertex 82.1 -52.5 92.8
endloop
endfacet
facet normal -0.1 -0.63 -0.77
outer loop
vertex 85.1 -56.2 95.4
vertex 82.1 -52.5 92.8
vertex 88.1 -53.1 92.5
endloop
endfacet
facet normal -0.11 -0.76 -0.64
outer loop
vertex 88.1 -53.1 92.5
vertex 82.1 -52.5 92.8
vertex 83.6 -51.2 91
endloop
endfacet
facet normal -0.29 -0.91 -0.29
outer loop
vertex 88.1 -53.1 92.5
vertex 83.6 -51.2 91
vertex 84.5 -51 89.5
endloop
endfacet
facet normal -0.56 -0.82 0.099
outer loop
vertex 88.1 -53.1 92.5
vertex 84.5 -51 89.5
vertex 85.4 -52 86.3
endloop
endfacet
facet normal -0.56 -0.83 0.096
outer loop
vertex 88.1 -53.1 92.5
vertex 85.4 -52 86.3
vertex 89.5 -54.6 87.7
endloop
endfacet
facet normal -0.52 -0.41 0.75
outer loop
vertex 89.5 -54.6 87.7
vertex 85.4 -52 86.3
vertex 84.8 -54.9 84.3
endloop
endfacet
facet normal -0.58 -0.056 0.81
outer loop
vertex 89.5 -54.6 87.7
vertex 84.8 -54.9 84.3
vertex 87.4 -60.2 85.8
endloop
endfacet
facet normal -0.45 0.031 0.89
outer loop
vertex 87.4 -60.2 85.8
vertex 84.8 -54.9 84.3
vertex 84.1 -56.5 84
endloop
endfacet
facet normal -0.44 0.16 0.88
outer loop
vertex 43.3 -30.8 64.8
vertex 37 -33.4 62.1
vertex 41 -35.5 64.5
endloop
endfacet
facet normal -0.13 0.62 0.77
outer loop
vertex 41 -35.5 64.5
vertex 37 -33.4 62.1
vertex 40 -36.7 65.3
endloop
endfacet
facet normal 0.3 0.79 0.53
outer loop
vertex 40 -36.7 65.3
vertex 37 -33.4 62.1
vertex 38.1 -37.8 68
endloop
endfacet
facet normal 0.48 0.74 0.47
outer loop
vertex 38.1 -37.8 68
vertex 37 -33.4 62.1
vertex 33 -35.1 68.9
endloop
endfacet
facet normal 0.36 0.82 -0.44
outer loop
vertex 38.1 -37.8 68
vertex 33 -35.1 68.9
vertex 37.3 -34.7 73.2
endloop
endfacet
facet normal 0.69 0.14 -0.71
outer loop
vertex 37.3 -34.7 73.2
vertex 33 -35.1 68.9
vertex 34.7 -29.4 71.7
endloop
endfacet
facet normal 0.2 -0.18 -0.96
outer loop
vertex 37.3 -34.7 73.2
vertex 34.7 -29.4 71.7
vertex 39.9 -30.1 72.9
endloop
endfacet
facet normal 0.065 -0.71 -0.7
outer loop
vertex 39.9 -30.1 72.9
vertex 34.7 -29.4 71.7
vertex 37.7 -26.3 68.8
endloop
endfacet
facet normal -0.086 -0.75 -0.65
outer loop
vertex 39.9 -30.1 72.9
vertex 37.7 -26.3 68.8
vertex 41.4 -28.8 71.2
endloop
endfacet
facet normal -0.35 -0.86 -0.36
outer loop
vertex 41.4 -28.8 71.2
vertex 37.7 -26.3 68.8
vertex 42.2 -28.5 69.7
endloop
endfacet
facet normal -0.47 -0.84 0.29
outer loop
vertex 42.2 -28.5 69.7
vertex 37.7 -26.3 68.8
vertex 43.3 -30.8 64.8
endloop
endfacet
facet normal -0.59 -0.8 0.079
outer loop
vertex 43.3 -30.8 64.8
vertex 37.7 -26.3 68.8
vertex 39.1 -27.8 64
endloop
endfacet
facet normal -0.32 -0.2 0.93
outer loop
vertex 43.3 -30.8 64.8
vertex 39.1 -27.8 64
vertex 37 -33.4 62.1
endloop
endfacet
facet normal 0.39 -0.28 0.88
outer loop
vertex -48.4 12 62.1
vertex -49.7 18.7 64.8
vertex -52.3 14.1 64.5
endloop
endfacet
facet normal 0.6 0.25 0.76
outer loop
vertex -48.4 12 62.1
vertex -52.3 14.1 64.5
vertex -52.7 12.6 65.3
endloop
endfacet
facet normal 0.5 0.68 0.54
outer loop
vertex -48.4 12 62.1
vertex -52.7 12.6 65.3
vertex -52.6 10.4 68
endloop
endfacet
facet normal 0.35 0.81 0.47
outer loop
vertex -48.4 12 62.1
vertex -52.6 10.4 68
vertex -47.5 7.7 68.9
endloop
endfacet
facet normal 0.48 0.76 -0.44
outer loop
vertex -47.5 7.7 68.9
vertex -52.6 10.4 68
vertex -49.6 11.5 73.2
endloop
endfacet
facet normal -0.27 0.65 -0.71
outer loop
vertex -47.5 7.7 68.9
vertex -49.6 11.5 73.2
vertex -43.8 12.3 71.7
endloop
endfacet
facet normal -0.26 0.069 -0.96
outer loop
vertex -43.8 12.3 71.7
vertex -49.6 11.5 73.2
vertex -47.2 16.3 72.9
endloop
endfacet
facet normal -0.63 -0.33 -0.7
outer loop
vertex -43.8 12.3 71.7
vertex -47.2 16.3 72.9
vertex -42.8 16.6 68.8
endloop
endfacet
facet normal -0.56 -0.52 -0.64
outer loop
vertex -42.8 16.6 68.8
vertex -47.2 16.3 72.9
vertex -47 18.2 71.2
endloop
endfacet
facet normal -0.49 -0.8 -0.33
outer loop
vertex -42.8 16.6 68.8
vertex -47 18.2 71.2
vertex -47.3 19 69.7
endloop
endfacet
facet normal -0.41 -0.87 0.26
outer loop
vertex -42.8 16.6 68.8
vertex -47.3 19 69.7
vertex -49.7 18.7 64.8
endloop
endfacet
facet normal -0.35 -0.93 0.11
outer loop
vertex -42.8 16.6 68.8
vertex -49.7 18.7 64.8
vertex -44.9 16.8 64
endloop
endfacet
facet normal 0.0072 -0.37 0.93
outer loop
vertex -44.9 16.8 64
vertex -49.7 18.7 64.8
vertex -48.4 12 62.1
endloop
endfacet
facet normal 0.35 0.024 0.94
outer loop
vertex -93.9 38.2 84
vertex -98.8 38.8 85.8
vertex -94.6 36.6 84.3
endloop
endfacet
facet normal 0.46 0.32 0.83
outer loop
vertex -94.6 36.6 84.3
vertex -98.8 38.8 85.8
vertex -95 35.1 85.1
endloop
endfacet
facet normal 0.62 0.53 0.58
outer loop
vertex -95 35.1 85.1
vertex -98.8 38.8 85.8
vertex -95.1 33.8 86.4
endloop
endfacet
facet normal 0.76 0.59 0.27
outer loop
vertex -95.1 33.8 86.4
vertex -98.8 38.8 85.8
vertex -97.9 34.5 92.6
endloop
endfacet
facet normal 0.69 0.69 0.23
outer loop
vertex -95.1 33.8 86.4
vertex -97.9 34.5 92.6
vertex -94.8 33 87.9
endloop
endfacet
facet normal 0.44 0.9 0.0035
outer loop
vertex -94.8 33 87.9
vertex -97.9 34.5 92.6
vertex -94.2 32.7 89.5
endloop
endfacet
facet normal 0.11 0.91 -0.4
outer loop
vertex -94.2 32.7 89.5
vertex -97.9 34.5 92.6
vertex -91.8 34 93.1
endloop
endfacet
facet normal 0.11 0.45 -0.89
outer loop
vertex -91.8 34 93.1
vertex -97.9 34.5 92.6
vertex -94.2 39.1 95.4
endloop
endfacet
facet normal -0.47 0.17 -0.87
outer loop
vertex -91.8 34 93.1
vertex -94.2 39.1 95.4
vertex -89.5 38.7 92.8
endloop
endfacet
facet normal -0.47 -0.43 -0.78
outer loop
vertex -89.5 38.7 92.8
vertex -94.2 39.1 95.4
vertex -93.2 43.3 92.5
endloop
endfacet
facet normal -0.57 -0.5 -0.65
outer loop
vertex -89.5 38.7 92.8
vertex -93.2 43.3 92.5
vertex -89.2 40.7 91
endloop
endfacet
facet normal -0.6 -0.75 -0.28
outer loop
vertex -89.2 40.7 91
vertex -93.2 43.3 92.5
vertex -89.5 41.5 89.5
endloop
endfacet
facet normal -0.37 -0.92 0.1
outer loop
vertex -89.5 41.5 89.5
vertex -93.2 43.3 92.5
vertex -90.9 41.7 86.3
endloop
endfacet
facet normal -0.37 -0.92 0.1
outer loop
vertex -90.9 41.7 86.3
vertex -93.2 43.3 92.5
vertex -95.3 43.6 87.7
endloop
endfacet
facet normal -0.049 -0.66 0.75
outer loop
vertex -90.9 41.7 86.3
vertex -95.3 43.6 87.7
vertex -92.9 39.6 84.3
endloop
endfacet
facet normal 0.28 -0.52 0.81
outer loop
vertex -92.9 39.6 84.3
vertex -95.3 43.6 87.7
vertex -98.8 38.8 85.8
endloop
endfacet
facet normal 0.28 -0.39 0.88
outer loop
vertex -92.9 39.6 84.3
vertex -98.8 38.8 85.8
vertex -93.9 38.2 84
endloop
endfacet
facet normal -0.38 -0.67 0.64
outer loop
vertex 100.8 -65.9 37.9
vertex 100.8 -68 35.7
vertex 103.6 -67.8 37.6
endloop
endfacet
facet normal -0.56 0.25 0.79
outer loop
vertex 102.2 -70.6 37.5
vertex 103.6 -67.8 37.6
vertex 100.8 -68 35.7
endloop
endfacet
facet normal 0.27 0.64 0.72
outer loop
vertex 100.8 -68 35.7
vertex 98.8 -69.6 37.9
vertex 102.2 -70.6 37.5
endloop
endfacet
facet normal 0.3 0.93 0.2
outer loop
vertex 101 -70.7 39.8
vertex 102.2 -70.6 37.5
vertex 98.8 -69.6 37.9
endloop
endfacet
facet normal 0.62 0.73 -0.29
outer loop
vertex 98.8 -69.6 37.9
vertex 98.6 -69 39
vertex 101 -70.7 39.8
endloop
endfacet
facet normal 0.54 0.41 -0.74
outer loop
vertex 98.6 -69 39
vertex 98.8 -68 39.7
vertex 101 -70.7 39.8
endloop
endfacet
facet normal 0.36 0.26 -0.9
outer loop
vertex 102 -67.9 41
vertex 101 -70.7 39.8
vertex 98.8 -68 39.7
endloop
endfacet
facet normal 0.37 -0.22 -0.9
outer loop
vertex 98.8 -68 39.7
vertex 99.5 -66.8 39.7
vertex 102 -67.9 41
endloop
endfacet
facet normal 0.07 -0.69 -0.72
outer loop
vertex 99.5 -66.8 39.7
vertex 100.2 -66 39
vertex 102 -67.9 41
endloop
endfacet
facet normal -0.48 -0.81 -0.34
outer loop
vertex 100.2 -66 39
vertex 100.8 -65.9 37.9
vertex 102 -67.9 41
endloop
endfacet
facet normal -0.56 -0.78 -0.29
outer loop
vertex 103.6 -67.8 37.6
vertex 102 -67.9 41
vertex 100.8 -65.9 37.9
endloop
endfacet
facet normal -0.56 -0.79 -0.25
outer loop
vertex -111 46.7 37.9
vertex -110.8 46.2 39
vertex -113.1 47.4 40.4
endloop
endfacet
facet normal -0.61 -0.34 -0.71
outer loop
vertex -110.8 46.2 39
vertex -111 45.1 39.7
vertex -113.1 47.4 40.4
endloop
endfacet
facet normal -0.21 0.1 -0.97
outer loop
vertex -111 45.1 39.7
vertex -111.6 43.9 39.7
vertex -113.1 47.4 40.4
endloop
endfacet
facet normal -0.1 0.15 -0.98
outer loop
vertex -115 44.2 40.1
vertex -113.1 47.4 40.4
vertex -111.6 43.9 39.7
endloop
endfacet
facet normal -0.019 0.72 -0.7
outer loop
vertex -111.6 43.9 39.7
vertex -112.4 43.2 39
vertex -115 44.2 40.1
endloop
endfacet
facet normal 0.23 0.93 -0.29
outer loop
vertex -112.4 43.2 39
vertex -113 43 37.9
vertex -115 44.2 40.1
endloop
endfacet
facet normal 0.77 0.44 0.46
outer loop
vertex -113 43 37.9
vertex -112.9 45.1 35.7
vertex -115 44.2 40.1
endloop
endfacet
facet normal 0.68 0.59 0.44
outer loop
vertex -115.1 46.8 36.8
vertex -115 44.2 40.1
vertex -112.9 45.1 35.7
endloop
endfacet
facet normal -0.2 -0.7 0.68
outer loop
vertex -112.9 45.1 35.7
vertex -111 46.7 37.9
vertex -115.1 46.8 36.8
endloop
endfacet
facet normal -0.079 -0.98 0.21
outer loop
vertex -113.1 47.4 40.4
vertex -115.1 46.8 36.8
vertex -111 46.7 37.9
endloop
endfacet
facet normal 0.33 -0.17 -0.93
outer loop
vertex 109.2 -70.7 22.4
vertex 106.8 -69.4 21.3
vertex 121.5 -41.5 21.4
endloop
endfacet
facet normal 0.32 -0.17 -0.93
outer loop
vertex 109.2 -70.7 22.4
vertex 121.5 -41.5 21.4
vertex 123.3 -44.1 22.5
endloop
endfacet
facet normal 0.41 -0.22 -0.89
outer loop
vertex 64.5 -46.9 1.4
vertex 63 -44 0
vertex 78.3 -20.9 1.4
endloop
endfacet
facet normal -0.32 0.17 -0.93
outer loop
vertex -58.7 51.9 0.3
vertex -72.5 26 0.3
vertex -75 27.3 1.4
endloop
endfacet
facet normal -0.32 0.17 -0.93
outer loop
vertex -58.7 51.9 0.3
vertex -75 27.3 1.4
vertex -61.2 53.2 1.4
endloop
endfacet
facet normal -0.32 0.18 -0.93
outer loop
vertex -101.5 79 21.6
vertex -117.2 49.7 21.3
vertex -119.7 51 22.4
endloop
endfacet
facet normal -0.23 0.12 -0.97
outer loop
vertex -101.5 79 21.6
vertex -119.7 51 22.4
vertex -105.9 77 22.4
endloop
endfacet
facet normal 0.083 0.2 0.98
outer loop
vertex 112 -55.1 34
vertex 110.8 -51.1 33.3
vertex 107.3 -56.6 34.7
endloop
endfacet
facet normal -0.19 0.84 0.51
outer loop
vertex 112 -55.1 34
vertex 107.3 -56.6 34.7
vertex 108.3 -58.5 38.2
endloop
endfacet
facet normal 0.5 0.81 0.3
outer loop
vertex 108.3 -58.5 38.2
vertex 107.3 -56.6 34.7
vertex 105.5 -56.8 38.3
endloop
endfacet
facet normal 0.48 0.81 -0.32
outer loop
vertex 108.3 -58.5 38.2
vertex 105.5 -56.8 38.3
vertex 105 -55.6 40.6
endloop
endfacet
facet normal 0.55 0.81 -0.21
outer loop
vertex 108.3 -58.5 38.2
vertex 105 -55.6 40.6
vertex 107.5 -57.1 41.4
endloop
endfacet
facet normal 0.55 0.62 -0.55
outer loop
vertex 107.5 -57.1 41.4
vertex 105 -55.6 40.6
vertex 107.5 -56.3 42.3
endloop
endfacet
facet normal 0.59 0.3 -0.75
outer loop
vertex 107.5 -56.3 42.3
vertex 105 -55.6 40.6
vertex 108 -54.3 43.5
endloop
endfacet
facet normal 0.64 0.2 -0.75
outer loop
vertex 108 -54.3 43.5
vertex 105 -55.6 40.6
vertex 106.3 -51.1 42.9
endloop
endfacet
facet normal 0.25 -0.046 -0.97
outer loop
vertex 108 -54.3 43.5
vertex 106.3 -51.1 42.9
vertex 109.2 -51.9 43.7
endloop
endfacet
facet normal 0.098 -0.5 -0.86
outer loop
vertex 109.2 -51.9 43.7
vertex 106.3 -51.1 42.9
vertex 111 -49.5 42.5
endloop
endfacet
facet normal 0.23 -0.82 -0.53
outer loop
vertex 111 -49.5 42.5
vertex 106.3 -51.1 42.9
vertex 110.2 -47.4 38.9
endloop
endfacet
facet normal -0.6 -0.74 -0.3
outer loop
vertex 111 -49.5 42.5
vertex 110.2 -47.4 38.9
vertex 113.5 -49.4 37.2
endloop
endfacet
facet normal -0.23 -0.82 0.52
outer loop
vertex 113.5 -49.4 37.2
vertex 110.2 -47.4 38.9
vertex 110.8 -51.1 33.3
endloop
endfacet
facet normal -0.79 -0.13 0.6
outer loop
vertex 113.5 -49.4 37.2
vertex 110.8 -51.1 33.3
vertex 112 -55.1 34
endloop
endfacet
facet normal -0.33 -0.52 0.79
outer loop
vertex -106.2 65.3 35
vertex -105.5 61.5 32.8
vertex -101.6 65.3 36.9
endloop
endfacet
facet normal -0.045 -0.99 0.11
outer loop
vertex -106.2 65.3 35
vertex -101.6 65.3 36.9
vertex -103.2 65.8 40.8
endloop
endfacet
facet normal -0.81 -0.52 -0.27
outer loop
vertex -103.2 65.8 40.8
vertex -101.6 65.3 36.9
vertex -101 61.5 42.5
endloop
endfacet
facet normal -0.21 -0.45 -0.87
outer loop
vertex -103.2 65.8 40.8
vertex -101 61.5 42.5
vertex -104.7 60.1 44.1
endloop
endfacet
facet normal -0.5 0.5 -0.71
outer loop
vertex -104.7 60.1 44.1
vertex -101 61.5 42.5
vertex -104.6 56 41.1
endloop
endfacet
facet normal 0.13 0.59 -0.8
outer loop
vertex -104.7 60.1 44.1
vertex -104.6 56 41.1
vertex -107.3 57.3 41.6
endloop
endfacet
facet normal 0.34 0.86 -0.38
outer loop
vertex -107.3 57.3 41.6
vertex -104.6 56 41.1
vertex -108.1 57 40.2
endloop
endfacet
facet normal 0.27 0.96 1.5e-15
outer loop
vertex -108.1 57 40.2
vertex -104.6 56 41.1
vertex -108.8 57.2 38.7
endloop
endfacet
facet normal 0.37 0.91 -0.2
outer loop
vertex -108.8 57.2 38.7
vertex -104.6 56 41.1
vertex -106.3 55.9 37.5
endloop
endfacet
facet normal 0.56 0.75 0.35
outer loop
vertex -108.8 57.2 38.7
vertex -106.3 55.9 37.5
vertex -109.3 59.2 35.2
endloop
endfacet
facet normal 0.62 0.74 0.25
outer loop
vertex -109.3 59.2 35.2
vertex -106.3 55.9 37.5
vertex -106.8 57.1 35.2
endloop
endfacet
facet normal 0.32 0.38 0.87
outer loop
vertex -109.3 59.2 35.2
vertex -106.8 57.1 35.2
vertex -105.5 61.5 32.8
endloop
endfacet
facet normal 0.63 -0.3 0.72
outer loop
vertex -109.3 59.2 35.2
vertex -105.5 61.5 32.8
vertex -106.2 65.3 35
endloop
endfacet
facet normal -0.12 -0.37 0.92
outer loop
vertex 33.7 -0.6 125.8
vertex 30.6 -6.4 123.1
vertex 38.8 -3.8 125.2
endloop
endfacet
facet normal -0.17 -0.24 0.96
outer loop
vertex 35.6 -9.6 123.2
vertex 38.8 -3.8 125.2
vertex 30.6 -6.4 123.1
endloop
endfacet
facet normal 0.33 0.54 0.78
outer loop
vertex 30.6 -6.4 123.1
vertex 28 -11.2 127.5
vertex 35.6 -9.6 123.2
endloop
endfacet
facet normal 0.26 0.65 0.71
outer loop
vertex 33.3 -14.1 128.2
vertex 35.6 -9.6 123.2
vertex 28 -11.2 127.5
endloop
endfacet
facet normal 0.46 0.73 -0.51
outer loop
vertex 28 -11.2 127.5
vertex 30.2 -7 135.5
vertex 33.3 -14.1 128.2
endloop
endfacet
facet normal 0.3 0.74 -0.6
outer loop
vertex 35.9 -9.2 135.6
vertex 33.3 -14.1 128.2
vertex 30.2 -7 135.5
endloop
endfacet
facet normal -0.13 -0.37 -0.92
outer loop
vertex 30.2 -7 135.5
vertex 33.4 -1.2 132.7
vertex 35.9 -9.2 135.6
endloop
endfacet
facet normal -0.24 -0.4 -0.89
outer loop
vertex 38.8 -3.8 132.4
vertex 35.9 -9.2 135.6
vertex 33.4 -1.2 132.7
endloop
endfacet
facet normal -0.44 -0.89 -0.097
outer loop
vertex 33.4 -1.2 132.7
vertex 33.7 -0.6 125.8
vertex 38.8 -3.8 132.4
endloop
endfacet
facet normal -0.53 -0.85 0
outer loop
vertex 38.8 -3.8 125.2
vertex 38.8 -3.8 132.4
vertex 33.7 -0.6 125.8
endloop
endfacet
facet normal -0.12 -0.36 0.92
outer loop
vertex -24.6 30.4 125.8
vertex -27.7 24.5 123.1
vertex -19.5 27.2 125.2
endloop
endfacet
facet normal -0.17 -0.24 0.96
outer loop
vertex -22.6 21.3 123.2
vertex -19.5 27.2 125.2
vertex -27.7 24.5 123.1
endloop
endfacet
facet normal 0.33 0.55 0.77
outer loop
vertex -27.7 24.5 123.1
vertex -30.2 19.8 127.5
vertex -22.6 21.3 123.2
endloop
endfacet
facet normal 0.28 0.64 0.71
outer loop
vertex -25 16.8 128.2
vertex -22.6 21.3 123.2
vertex -30.2 19.8 127.5
endloop
endfacet
facet normal 0.48 0.72 -0.5
outer loop
vertex -30.2 19.8 127.5
vertex -28 23.9 135.5
vertex -25 16.8 128.2
endloop
endfacet
facet normal 0.29 0.74 -0.6
outer loop
vertex -22.4 21.8 135.6
vertex -25 16.8 128.2
vertex -28 23.9 135.5
endloop
endfacet
facet normal -0.12 -0.37 -0.92
outer loop
vertex -28 23.9 135.5
vertex -24.9 29.8 132.7
vertex -22.4 21.8 135.6
endloop
endfacet
facet normal -0.24 -0.4 -0.89
outer loop
vertex -19.5 27.2 132.4
vertex -22.4 21.8 135.6
vertex -24.9 29.8 132.7
endloop
endfacet
facet normal -0.44 -0.89 -0.097
outer loop
vertex -24.9 29.8 132.7
vertex -24.6 30.4 125.8
vertex -19.5 27.2 132.4
endloop
endfacet
facet normal -0.53 -0.85 0
outer loop
vertex -19.5 27.2 125.2
vertex -19.5 27.2 132.4
vertex -24.6 30.4 125.8
endloop
endfacet
facet normal 0.57 0.05 -0.82
outer loop
vertex 125.4 -38.6 24.3
vertex 123.3 -44.1 22.5
vertex 121.5 -41.5 21.4
endloop
endfacet
facet normal 0.38 0.35 -0.86
outer loop
vertex 121.5 -41.5 21.4
vertex 123 -36.2 24.2
vertex 125.4 -38.6 24.3
endloop
endfacet
facet normal 0.62 0.6 -0.5
outer loop
vertex 125.3 -35.7 27.7
vertex 125.4 -38.6 24.3
vertex 123 -36.2 24.2
endloop
endfacet
facet normal 0.15 -0.042 -0.99
outer loop
vertex 63 -44 0
vertex 78 -15 1.1
vertex 78.3 -20.9 1.4
endloop
endfacet
facet normal 0.071 -0.047 -1
outer loop
vertex 78.7 -20.3 1.4
vertex 78.3 -20.9 1.4
vertex 78 -15 1.1
endloop
endfacet
facet normal 0.51 0.018 -0.86
outer loop
vertex 79.8 -17.6 2.1
vertex 78.7 -20.3 1.4
vertex 78 -15 1.1
endloop
endfacet
facet normal 0.71 0.24 -0.66
outer loop
vertex 80.8 -13.4 4.7
vertex 79.8 -17.6 2.1
vertex 78 -15 1.1
endloop
endfacet
facet normal 0.46 0.63 -0.63
outer loop
vertex 78 -15 1.1
vertex 78.2 -10.6 5.6
vertex 80.8 -13.4 4.7
endloop
endfacet
facet normal -0.32 0.18 -0.93
outer loop
vertex -61.2 53.2 1.4
vertex -60.8 53.9 1.4
vertex -58.7 51.9 0.3
endloop
endfacet
facet normal -0.25 0.25 -0.93
outer loop
vertex -57.2 54.5 0.6
vertex -58.7 51.9 0.3
vertex -60.8 53.9 1.4
endloop
endfacet
facet normal -0.26 0.43 -0.86
outer loop
vertex -60.8 53.9 1.4
vertex -59.2 56.3 2.1
vertex -57.2 54.5 0.6
endloop
endfacet
facet normal -0.036 0.62 -0.79
outer loop
vertex -59.2 56.3 2.1
vertex -56.5 59.4 4.4
vertex -57.2 54.5 0.6
endloop
endfacet
facet normal -0.11 0.62 -0.78
outer loop
vertex -55.1 57 2.3
vertex -57.2 54.5 0.6
vertex -56.5 59.4 4.4
endloop
endfacet
facet normal 0.21 0.71 -0.67
outer loop
vertex -53.4 58.4 4.3
vertex -55.1 57 2.3
vertex -56.5 59.4 4.4
endloop
endfacet
facet normal 0.25 0.83 -0.49
outer loop
vertex -52.5 58.9 5.6
vertex -53.4 58.4 4.3
vertex -56.5 59.4 4.4
endloop
endfacet
facet normal -0.33 0.37 -0.87
outer loop
vertex -105.9 77 22.4
vertex -103.2 81.3 23.2
vertex -101.5 79 21.6
endloop
endfacet
facet normal 0.19 0.65 -0.73
outer loop
vertex -97.9 82.3 25.5
vertex -101.5 79 21.6
vertex -103.2 81.3 23.2
endloop
endfacet
facet normal 0.078 0.84 -0.54
outer loop
vertex -103.2 81.3 23.2
vertex -99.7 83.9 27.7
vertex -97.9 82.3 25.5
endloop
endfacet
facet normal -0.34 -0.042 0.94
outer loop
vertex 117.6 -35.3 36.8
vertex 116.3 -38.2 36.2
vertex 120 -36.9 37.6
endloop
endfacet
facet normal -0.4 0.17 0.9
outer loop
vertex 118.6 -39.7 37.5
vertex 120 -36.9 37.6
vertex 116.3 -38.2 36.2
endloop
endfacet
facet normal 0.31 0.85 0.43
outer loop
vertex 116.3 -38.2 36.2
vertex 115.3 -38.7 37.9
vertex 118.6 -39.7 37.5
endloop
endfacet
facet normal 0.31 0.88 0.36
outer loop
vertex 117.7 -40 39
vertex 118.6 -39.7 37.5
vertex 115.3 -38.7 37.9
endloop
endfacet
facet normal 0.58 0.59 -0.56
outer loop
vertex 115.3 -38.7 37.9
vertex 115.3 -36.6 40.1
vertex 117.7 -40 39
endloop
endfacet
facet normal 0.49 0.56 -0.67
outer loop
vertex 118 -37.5 41.3
vertex 117.7 -40 39
vertex 115.3 -36.6 40.1
endloop
endfacet
facet normal -0.11 -0.9 -0.43
outer loop
vertex 115.3 -36.6 40.1
vertex 117.6 -35.3 36.8
vertex 118 -37.5 41.3
endloop
endfacet
facet normal -0.43 -0.83 -0.37
outer loop
vertex 120 -36.9 37.6
vertex 118 -37.5 41.3
vertex 117.6 -35.3 36.8
endloop
endfacet
facet normal -0.32 -0.61 -0.72
outer loop
vertex -97.3 76.6 41
vertex -97.1 79.3 38.6
vertex -94.2 77.3 39
endloop
endfacet
facet normal -0.55 0.076 -0.83
outer loop
vertex -94.2 77.3 39
vertex -95.5 74.4 39.6
vertex -97.3 76.6 41
endloop
endfacet
facet normal 0.39 0.7 -0.6
outer loop
vertex -99.4 75.3 38.1
vertex -97.3 76.6 41
vertex -95.5 74.4 39.6
endloop
endfacet
facet normal 0.36 0.81 -0.45
outer loop
vertex -95.5 74.4 39.6
vertex -96.5 73.9 37.9
vertex -99.4 75.3 38.1
endloop
endfacet
facet normal 0.37 0.67 0.64
outer loop
vertex -96.5 73.9 37.9
vertex -96.5 76 35.7
vertex -99.4 75.3 38.1
endloop
endfacet
facet normal 0.63 -0.44 0.64
outer loop
vertex -97.1 79.3 38.6
vertex -99.4 75.3 38.1
vertex -96.5 76 35.7
endloop
endfacet
facet normal -0.51 -0.62 0.6
outer loop
vertex -96.5 76 35.7
vertex -94.2 77.3 39
vertex -97.1 79.3 38.6
endloop
endfacet
facet normal -0.37 -0.9 -0.24
outer loop
vertex 118.7 -29.1 41.4
vertex 114.4 -29.5 49.5
vertex 113.4 -28.8 48.4
endloop
endfacet
facet normal -0.46 -0.84 -0.28
outer loop
vertex 114.4 -29.5 49.5
vertex 118.7 -29.1 41.4
vertex 106.1 -30.7 66.4
endloop
endfacet
facet normal -0.37 -0.9 -0.24
outer loop
vertex 118.7 -29.1 41.4
vertex 113.4 -28.8 48.4
vertex 76.5 -6.6 21.5
endloop
endfacet
facet normal -0.36 -0.9 -0.24
outer loop
vertex 76.5 -6.6 21.5
vertex 113.4 -28.8 48.4
vertex 75.1 -8.4 30.3
endloop
endfacet
facet normal -0.37 -0.9 -0.24
outer loop
vertex 76.5 -6.6 21.5
vertex 75.1 -8.4 30.3
vertex 73.5 -7.6 29.8
endloop
endfacet
facet normal -0.31 -0.92 -0.22
outer loop
vertex 76.5 -6.6 21.5
vertex 73.5 -7.6 29.8
vertex 72.6 -7.3 29.8
endloop
endfacet
facet normal -0.36 -0.9 -0.24
outer loop
vertex 114.4 -29.5 49.5
vertex 106.1 -30.7 66.4
vertex 72.6 -7.3 29.8
endloop
endfacet
facet normal -0.37 -0.9 -0.24
outer loop
vertex 72.6 -7.3 29.8
vertex 106.1 -30.7 66.4
vertex 63.9 -8.2 46.5
endloop
endfacet
facet normal -0.49 -0.82 -0.3
outer loop
vertex 76.5 -6.6 21.5
vertex 72.6 -7.3 29.8
vertex 63.9 -8.2 46.5
endloop
endfacet
facet normal -0.45 -0.057 0.89
outer loop
vertex 106.1 -30.7 66.4
vertex 65.7 -3.7 47.7
vertex 63.9 -8.2 46.5
endloop
endfacet
facet normal -0.45 -0.05 0.89
outer loop
vertex 106.1 -30.7 66.4
vertex 108 -26.2 67.6
vertex 65.7 -3.7 47.7
endloop
endfacet
facet normal 0.2 -0.41 0.89
outer loop
vertex -39.9 52.4 47.7
vertex -84.8 70.8 66.4
vertex -42.6 48.4 46.5
endloop
endfacet
facet normal 0.2 -0.41 0.89
outer loop
vertex -39.9 52.4 47.7
vertex -82.1 74.8 67.6
vertex -84.8 70.8 66.4
endloop
endfacet
facet normal -0.55 -0.8 -0.24
outer loop
vertex -47.2 56.4 29.8
vertex -49 57.5 30.3
vertex -48.3 59.7 21.5
endloop
endfacet
facet normal -0.48 -0.84 -0.27
outer loop
vertex -42.6 48.4 46.5
vertex -47.2 56.4 29.8
vertex -48.3 59.7 21.5
endloop
endfacet
facet normal -0.54 -0.81 -0.24
outer loop
vertex -47.2 56.4 29.8
vertex -42.6 48.4 46.5
vertex -84.8 70.8 66.4
endloop
endfacet
facet normal -0.54 -0.8 -0.24
outer loop
vertex -48.3 59.7 21.5
vertex -49 57.5 30.3
vertex -87.3 77.9 48.4
endloop
endfacet
facet normal -0.54 -0.8 -0.24
outer loop
vertex -47.2 56.4 29.8
vertex -84.8 70.8 66.4
vertex -88.4 78.3 49.5
endloop
endfacet
facet normal -0.46 -0.84 -0.28
outer loop
vertex -88.4 78.3 49.5
vertex -84.8 70.8 66.4
vertex -90.5 82.1 41.4
endloop
endfacet
facet normal -0.54 -0.81 -0.24
outer loop
vertex -87.3 77.9 48.4
vertex -88.4 78.3 49.5
vertex -90.5 82.1 41.4
endloop
endfacet
facet normal -0.54 -0.81 -0.24
outer loop
vertex -48.3 59.7 21.5
vertex -87.3 77.9 48.4
vertex -90.5 82.1 41.4
endloop
endfacet
facet normal 0.5 0.75 -0.44
outer loop
vertex 122.9 -28.9 36.6
vertex 125.3 -35.7 27.7
vertex 123 -36.2 24.2
endloop
endfacet
facet normal 0.62 0.69 -0.37
outer loop
vertex 78.2 -5.2 15.6
vertex 80.8 -13.4 4.7
vertex 78.2 -10.6 5.6
endloop
endfacet
facet normal 0.22 0.9 -0.37
outer loop
vertex -56.5 59.4 4.4
vertex -48 61.9 15.6
vertex -52.5 58.9 5.6
endloop
endfacet
facet normal 0.28 0.87 -0.4
outer loop
vertex -99.7 83.9 27.7
vertex -92.7 85.7 36.6
vertex -97.9 82.3 25.5
endloop
endfacet
facet normal 0.36 0.9 0.24
outer loop
vertex 108 -26.2 67.6
vertex 65.9 -3.7 47.4
vertex 65.7 -3.7 47.7
endloop
endfacet
facet normal 0.43 0.9 0.11
outer loop
vertex 108 -26.2 67.6
vertex 108.1 -26.2 67.2
vertex 65.9 -3.7 47.4
endloop
endfacet
facet normal 0.55 0.79 0.26
outer loop
vertex -39.9 52.5 47.4
vertex -82.1 74.8 67.6
vertex -39.9 52.4 47.7
endloop
endfacet
facet normal 0.55 0.8 0.26
outer loop
vertex -39.9 52.5 47.4
vertex -82.2 75 67.2
vertex -82.1 74.8 67.6
endloop
endfacet
facet normal -0.45 -0.89 -0.059
outer loop
vertex 114.4 -29.5 49.5
vertex 72.6 -7.3 29.8
vertex 73 -7.5 29.8
endloop
endfacet
facet normal -0.53 -0.83 0.19
outer loop
vertex 114.4 -29.5 49.5
vertex 73 -7.5 29.8
vertex 114.1 -29.4 49.1
endloop
endfacet
facet normal -0.49 -0.87 0.068
outer loop
vertex 114.1 -29.4 49.1
vertex 73 -7.5 29.8
vertex 75 -8.6 30.3
endloop
endfacet
facet normal -0.39 -0.9 -0.18
outer loop
vertex 114.1 -29.4 49.1
vertex 75 -8.6 30.3
vertex 112.4 -28.4 47.8
endloop
endfacet
facet normal 0.79 0.33 -0.51
outer loop
vertex 114.1 -29.4 49.1
vertex 113.4 -28.8 48.4
vertex 114.4 -29.5 49.5
endloop
endfacet
facet normal 0.18 -0.65 -0.74
outer loop
vertex 114.1 -29.4 49.1
vertex 112.4 -28.4 47.8
vertex 113.4 -28.8 48.4
endloop
endfacet
facet normal 0.34 -0.17 -0.92
outer loop
vertex 112.4 -28.4 47.8
vertex 75 -8.6 30.3
vertex 75.1 -8.4 30.3
endloop
endfacet
facet normal 0.58 0.56 -0.59
outer loop
vertex 112.4 -28.4 47.8
vertex 75.1 -8.4 30.3
vertex 113.4 -28.8 48.4
endloop
endfacet
facet normal -0.47 -0.88 -5e-05
outer loop
vertex 88.4 -15.7 121
vertex 46.2 6.8 101.2
vertex 65.9 -3.7 47.4
endloop
endfacet
facet normal -0.47 -0.88 -5e-05
outer loop
vertex 88.4 -15.7 121
vertex 65.9 -3.7 47.4
vertex 108.1 -26.2 67.2
endloop
endfacet
facet normal -0.061 -0.016 1
outer loop
vertex 85.4 -14.1 123.9
vertex 87.3 -15.1 124
vertex 87.8 -10.9 124.1
endloop
endfacet
facet normal -0.73 0.071 0.68
outer loop
vertex 87.3 -15.1 124
vertex 87.7 -14.8 124.4
vertex 87.8 -10.9 124.1
endloop
endfacet
facet normal 0.3 0.065 0.95
outer loop
vertex 87.7 -14.8 124.4
vertex 91.7 -12.9 123
vertex 87.8 -10.9 124.1
endloop
endfacet
facet normal 0.48 -0.48 0.73
outer loop
vertex 87.7 -14.8 124.4
vertex 91.8 -16.9 120.3
vertex 91.7 -12.9 123
endloop
endfacet
facet normal 0.72 -0.37 0.58
outer loop
vertex 91.8 -16.9 120.3
vertex 93.4 -13.8 120.3
vertex 91.7 -12.9 123
endloop
endfacet
facet normal -0.46 -0.86 0.2
outer loop
vertex 87.4 -15.2 123.8
vertex 87.3 -15.1 124
vertex 85.4 -14.1 123.9
endloop
endfacet
facet normal -0.48 -0.88 0.028
outer loop
vertex 87.4 -15.2 123.8
vertex 85.4 -14.1 123.9
vertex 73.4 -7.7 118.3
endloop
endfacet
facet normal -0.48 -0.87 0.043
outer loop
vertex 87.4 -15.2 123.8
vertex 73.4 -7.7 118.3
vertex 45.1 7.3 103.9
endloop
endfacet
facet normal -0.48 -0.88 0.031
outer loop
vertex 45.1 7.3 103.9
vertex 73.4 -7.7 118.3
vertex 44.8 7.5 104.9
endloop
endfacet
facet normal -0.47 -0.88 0
outer loop
vertex 44.8 7.5 104.9
vertex 73.4 -7.7 118.3
vertex 44.8 7.5 120
endloop
endfacet
facet normal -0.47 -0.88 0
outer loop
vertex 44.8 7.5 120
vertex 73.4 -7.7 118.3
vertex 44.8 7.5 138.2
endloop
endfacet
facet normal -0.71 -0.71 0
outer loop
vertex 44.8 7.5 104.9
vertex 44.8 7.5 120
vertex 44.7 7.6 119.2
endloop
endfacet
facet normal -0.44 -0.9 0.051
outer loop
vertex 44.8 7.5 138.2
vertex 73.4 -7.7 118.3
vertex 44.7 7.6 139.1
endloop
endfacet
facet normal -0.45 -0.89 0.0031
outer loop
vertex 44.8 7.5 104.9
vertex 44.7 7.6 119.2
vertex 43.9 8 117.8
endloop
endfacet
facet normal -0.49 -0.87 -0.032
outer loop
vertex 44.7 7.6 139.1
vertex 73.4 -7.7 118.3
vertex 43.9 8 140.4
endloop
endfacet
facet normal -0.47 -0.88 0.001
outer loop
vertex 44.8 7.5 104.9
vertex 43.9 8 117.8
vertex 42.6 8.7 117.2
endloop
endfacet
facet normal -0.48 -0.88 0.00055
outer loop
vertex 44.8 7.5 104.9
vertex 42.6 8.7 117.2
vertex 42.4 8.8 103.7
endloop
endfacet
facet normal -0.45 -0.89 5.9e-17
outer loop
vertex 42.4 8.8 103.7
vertex 42.6 8.7 117.2
vertex 42.2 8.9 117.1
endloop
endfacet
facet normal -0.45 -0.89 2.4e-16
outer loop
vertex 42.4 8.8 103.7
vertex 42.2 8.9 117.1
vertex 42 9 117.1
endloop
endfacet
facet normal -0.45 -0.89 0
outer loop
vertex 42.4 8.8 103.7
vertex 42 9 117.1
vertex 41 9.5 117.4
endloop
endfacet
facet normal -0.48 -0.88 -0.0045
outer loop
vertex 42.4 8.8 103.7
vertex 41 9.5 117.4
vertex 39.9 10.1 118.5
endloop
endfacet
facet normal -0.42 -0.91 0.0084
outer loop
vertex 42.4 8.8 103.7
vertex 39.9 10.1 118.5
vertex 39.5 10.3 120
endloop
endfacet
facet normal -0.58 -0.81 0.044
outer loop
vertex 39.5 10.3 138.2
vertex 39.9 10.1 139.8
vertex 31.3 14.7 111
endloop
endfacet
facet normal -0.47 -0.88 0
outer loop
vertex 39.5 10.3 120
vertex 39.5 10.3 138.2
vertex 31.3 14.7 111
endloop
endfacet
facet normal -0.47 -0.88 -0.0025
outer loop
vertex 42.4 8.8 103.7
vertex 39.5 10.3 120
vertex 31.3 14.7 111
endloop
endfacet
facet normal -0.46 -0.89 0.02
outer loop
vertex 43.6 8.1 100.2
vertex 42.4 8.8 103.7
vertex 31.3 14.7 111
endloop
endfacet
facet normal -0.47 -0.88 0
outer loop
vertex 31.3 14.7 111
vertex 39.9 10.1 139.8
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.48 -0.88 -0.0024
outer loop
vertex 39.9 10.1 139.8
vertex 41 9.5 140.9
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.45 -0.89 0.012
outer loop
vertex 41 9.5 140.9
vertex 42 9 141.1
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.45 -0.89 0.014
outer loop
vertex 42 9 141.1
vertex 42.2 8.9 141.1
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.45 -0.89 0.014
outer loop
vertex 42.2 8.9 141.1
vertex 42.6 8.7 141.1
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.48 -0.88 -0.0044
outer loop
vertex 42.6 8.7 141.1
vertex 43.9 8 140.4
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.47 -0.88 -0.00036
outer loop
vertex 43.9 8 140.4
vertex 73.4 -7.7 118.3
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal 0.14 -0.77 0.63
outer loop
vertex 26.6 17.2 115.1
vertex 43.6 8.1 100.2
vertex 31.3 14.7 111
endloop
endfacet
facet normal -0.47 -0.88 0
outer loop
vertex 31.3 14.7 111
vertex 31.3 14.7 164.1
vertex 26.6 17.2 115.1
endloop
endfacet
facet normal -0.46 -0.89 -0.00067
outer loop
vertex 26.6 17.2 115.1
vertex 31.3 14.7 164.1
vertex 22.7 19.2 173.4
endloop
endfacet
facet normal -0.47 -0.88 -0.0011
outer loop
vertex 26.6 17.2 115.1
vertex 22.7 19.2 173.4
vertex -0.1 31.3 178.3
endloop
endfacet
facet normal -0.47 -0.88 0.0038
outer loop
vertex -0.1 31.3 178.3
vertex 22.7 19.2 173.4
vertex -2.8 32.8 194.5
endloop
endfacet
facet normal -0.47 -0.88 -0.0061
outer loop
vertex -2.8 32.8 194.5
vertex 22.7 19.2 173.4
vertex -8.9 36 207.3
endloop
endfacet
facet normal -0.47 -0.88 -0.0028
outer loop
vertex 26.6 17.2 115.1
vertex -0.1 31.3 178.3
vertex -6.2 34.6 168.3
endloop
endfacet
facet normal -0.46 -0.89 0.003
outer loop
vertex 26.6 17.2 115.1
vertex -6.2 34.6 168.3
vertex -10.6 36.9 165.4
endloop
endfacet
facet normal -0.47 -0.88 -0.0043
outer loop
vertex -2.8 32.8 194.5
vertex -8.9 36 207.3
vertex -15.4 39.5 202.6
endloop
endfacet
facet normal -0.47 -0.88 -0.0012
outer loop
vertex 26.6 17.2 115.1
vertex -10.6 36.9 165.4
vertex -13.5 38.5 120
endloop
endfacet
facet normal -0.48 -0.88 0
outer loop
vertex -13.5 38.5 120
vertex -10.6 36.9 165.4
vertex -13.5 38.5 138.2
endloop
endfacet
facet normal -0.46 -0.88 0.058
outer loop
vertex 26.6 17.2 115.1
vertex -13.5 38.5 120
vertex -13.6 38.5 119.2
endloop
endfacet
facet normal -0.26 -0.96 -0.029
outer loop
vertex -13.5 38.5 138.2
vertex -10.6 36.9 165.4
vertex -13.6 38.5 139.1
endloop
endfacet
facet normal -0.48 -0.88 0.00099
outer loop
vertex -13.6 38.5 139.1
vertex -10.6 36.9 165.4
vertex -14.1 38.8 164.3
endloop
endfacet
facet normal -0.47 -0.88 -0.045
outer loop
vertex 26.6 17.2 115.1
vertex -13.6 38.5 119.2
vertex -14.4 39 117.8
endloop
endfacet
facet normal -0.53 -0.85 -0.00043
outer loop
vertex -13.6 38.5 139.1
vertex -14.1 38.8 164.3
vertex -14.4 39 140.4
endloop
endfacet
facet normal -0.47 -0.88 -0.011
outer loop
vertex 26.6 17.2 115.1
vertex -14.4 39 117.8
vertex -15.7 39.7 117.2
endloop
endfacet
facet normal -0.47 -0.88 -0.0014
outer loop
vertex -14.4 39 140.4
vertex -14.1 38.8 164.3
vertex -15.7 39.7 141.1
endloop
endfacet
facet normal -0.33 -0.69 0.65
outer loop
vertex 26.6 17.2 115.1
vertex -15.7 39.7 117.2
vertex -16.1 39.8 117.1
endloop
endfacet
facet normal -0.24 -0.97 -0.021
outer loop
vertex -15.7 39.7 141.1
vertex -14.1 38.8 164.3
vertex -16.1 39.8 141.1
endloop
endfacet
facet normal -0.39 -0.78 0.49
outer loop
vertex 26.6 17.2 115.1
vertex -16.1 39.8 117.1
vertex -16.3 39.9 117.1
endloop
endfacet
facet normal -0.45 -0.89 7.2e-16
outer loop
vertex -16.1 39.8 141.1
vertex -14.1 38.8 164.3
vertex -16.3 39.9 141.1
endloop
endfacet
facet normal -0.52 -0.86 0.0083
outer loop
vertex -16.3 39.9 141.1
vertex -14.1 38.8 164.3
vertex -17.3 40.5 140.9
endloop
endfacet
facet normal -0.46 -0.89 -0.0022
outer loop
vertex -17.3 40.5 140.9
vertex -14.1 38.8 164.3
vertex -17.8 40.7 164.1
endloop
endfacet
facet normal -0.51 -0.86 0.021
outer loop
vertex -16.3 39.9 117.1
vertex -17.3 40.5 117.4
vertex -17.9 40.8 115.1
endloop
endfacet
facet normal -0.47 -0.88 -0.023
outer loop
vertex 26.6 17.2 115.1
vertex -16.3 39.9 117.1
vertex -17.9 40.8 115.1
endloop
endfacet
facet normal -0.47 -0.88 0.0083
outer loop
vertex -17.9 40.8 115.1
vertex -17.3 40.5 117.4
vertex -18.4 41.1 118.5
endloop
endfacet
facet normal -0.48 -0.88 -0.0027
outer loop
vertex -17.3 40.5 140.9
vertex -17.8 40.7 164.1
vertex -18.4 41.1 139.8
endloop
endfacet
facet normal -0.43 -0.9 0.016
outer loop
vertex -17.9 40.8 115.1
vertex -18.4 41.1 118.5
vertex -18.7 41.2 116
endloop
endfacet
facet normal -0.41 -0.91 0.013
outer loop
vertex -18.7 41.2 116
vertex -18.4 41.1 118.5
vertex -18.8 41.3 120
endloop
endfacet
facet normal -0.43 -0.9 -0.0041
outer loop
vertex -18.4 41.1 139.8
vertex -17.8 40.7 164.1
vertex -18.8 41.3 138.2
endloop
endfacet
facet normal -0.28 -0.95 0.14
outer loop
vertex -19.2 41.5 103.9
vertex -19.1 41.5 104.1
vertex -20.2 42 105.3
endloop
endfacet
facet normal -0.49 -0.87 -0.0015
outer loop
vertex -18.8 41.3 138.2
vertex -17.8 40.7 164.1
vertex -21.4 42.7 164.8
endloop
endfacet
facet normal -0.47 -0.88 0
outer loop
vertex -18.8 41.3 120
vertex -18.8 41.3 138.2
vertex -21.4 42.7 164.8
endloop
endfacet
facet normal -0.19 -0.98 0.02
outer loop
vertex -18.7 41.2 116
vertex -18.8 41.3 120
vertex -21.4 42.7 164.8
endloop
endfacet
facet normal -0.53 -0.84 -0.081
outer loop
vertex -19.2 41.5 103.9
vertex -20.2 42 105.3
vertex -22.1 43.1 106.4
endloop
endfacet
facet normal -0.49 -0.87 -0.00014
outer loop
vertex -18.7 41.2 116
vertex -21.4 42.7 164.8
vertex -22.1 43.1 106.4
endloop
endfacet
facet normal -0.47 -0.88 -0.0086
outer loop
vertex -15.4 39.5 202.6
vertex -8.9 36 207.3
vertex -27.5 45.9 205.7
endloop
endfacet
facet normal -0.46 -0.89 -0.0005
outer loop
vertex -22.1 43.1 106.4
vertex -21.4 42.7 164.8
vertex -29.8 47.1 170.1
endloop
endfacet
facet normal -0.47 -0.88 -0.00064
outer loop
vertex -15.4 39.5 202.6
vertex -27.5 45.9 205.7
vertex -29 46.7 197
endloop
endfacet
facet normal -0.48 -0.88 -0.003
outer loop
vertex -22.1 43.1 106.4
vertex -29.8 47.1 170.1
vertex -33.9 49.3 183.7
endloop
endfacet
facet normal -0.47 -0.88 -0.00078
outer loop
vertex -29 46.7 197
vertex -27.5 45.9 205.7
vertex -33.9 49.3 183.7
endloop
endfacet
facet normal -0.47 -0.88 0.0017
outer loop
vertex -33.9 49.3 183.7
vertex -27.5 45.9 205.7
vertex -37.4 51.2 192.6
endloop
endfacet
facet normal -0.48 -0.87 -0.0038
outer loop
vertex -22.1 43.1 106.4
vertex -33.9 49.3 183.7
vertex -37.4 51.2 192.6
endloop
endfacet
facet normal -0.47 -0.88 -0.00039
outer loop
vertex -22.1 43.1 106.4
vertex -37.4 51.2 192.6
vertex -58.4 62.4 123.5
endloop
endfacet
facet normal -0.45 -0.89 0.046
outer loop
vertex -19.2 41.5 103.9
vertex -22.1 43.1 106.4
vertex -58.4 62.4 123.5
endloop
endfacet
facet normal -0.58 -0.7 -0.42
outer loop
vertex -19.2 41.5 103.9
vertex -58.4 62.4 123.5
vertex -61.4 64.3 124.5
endloop
endfacet
facet normal -0.12 -0.78 0.62
outer loop
vertex -19.2 41.5 103.9
vertex -61.4 64.3 124.5
vertex -61.4 63.9 124
endloop
endfacet
facet normal -0.57 -0.74 -0.37
outer loop
vertex -19.2 41.5 103.9
vertex -61.4 63.9 124
vertex -61.4 64 123.8
endloop
endfacet
facet normal -0.49 0.52 -0.7
outer loop
vertex 73.4 -7.7 118.3
vertex 22.7 19.2 173.4
vertex 31.3 14.7 164.1
endloop
endfacet
facet normal -0.34 0.18 0.92
outer loop
vertex 85.4 -14.1 123.9
vertex 74.8 -4 118.1
vertex 73.4 -7.7 118.3
endloop
endfacet
facet normal -0.33 0.19 0.93
outer loop
vertex 85.4 -14.1 123.9
vertex 87.8 -10.9 124.1
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.24 -0.12 -0.96
outer loop
vertex 75 -8.6 30.3
vertex 73.5 -7.6 29.8
vertex 75.1 -8.4 30.3
endloop
endfacet
facet normal -0.12 -0.58 -0.81
outer loop
vertex 75 -8.6 30.3
vertex 73 -7.5 29.8
vertex 73.5 -7.6 29.8
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 73 -7.5 29.8
vertex 72.6 -7.3 29.8
vertex 73.5 -7.6 29.8
endloop
endfacet
facet normal 0.66 -0.21 0.72
outer loop
vertex 73.4 -7.7 118.3
vertex 74.8 -4 118.1
vertex 22.7 19.2 173.4
endloop
endfacet
facet normal -0.49 0.37 -0.79
outer loop
vertex 43.6 8.1 100.2
vertex 26.6 17.2 115.1
vertex 43.9 8.5 100.2
endloop
endfacet
facet normal -0.54 0.27 -0.79
outer loop
vertex 43.9 8.5 100.2
vertex 26.6 17.2 115.1
vertex 45.7 11.5 100
endloop
endfacet
facet normal -0.61 0.32 -0.72
outer loop
vertex 44.2 8.4 99.9
vertex 43.9 8.5 100.2
vertex 45.7 11.5 100
endloop
endfacet
facet normal -0.54 0.28 -0.79
outer loop
vertex 45.7 11.5 100
vertex 26.6 17.2 115.1
vertex 28.4 20.7 115.1
endloop
endfacet
facet normal 0.047 0.088 -1
outer loop
vertex 26.6 17.2 115.1
vertex -17.9 40.8 115.1
vertex -16.7 44.7 115.5
endloop
endfacet
facet normal -0.007 0.0036 -1
outer loop
vertex 26.6 17.2 115.1
vertex -16.7 44.7 115.5
vertex 28.4 20.7 115.1
endloop
endfacet
facet normal 0.47 -0.54 0.7
outer loop
vertex 22.7 19.2 173.4
vertex -2.2 37 203.6
vertex -8.9 36 207.3
endloop
endfacet
facet normal 0.58 -0.4 0.71
outer loop
vertex 22.7 19.2 173.4
vertex 74.8 -4 118.1
vertex -2.2 37 203.6
endloop
endfacet
facet normal 0.93 -0.18 0.31
outer loop
vertex -33.9 49.3 183.7
vertex -29.8 47.1 170.1
vertex -32.1 52.9 180.4
endloop
endfacet
facet normal 0.69 -0.56 0.47
outer loop
vertex -27 50.2 169.7
vertex -32.1 52.9 180.4
vertex -29.8 47.1 170.1
endloop
endfacet
facet normal 0.43 -0.28 0.86
outer loop
vertex -19.1 46 164.4
vertex -27 50.2 169.7
vertex -29.8 47.1 170.1
endloop
endfacet
facet normal 0.44 -0.2 0.87
outer loop
vertex -29.8 47.1 170.1
vertex -21.4 42.7 164.8
vertex -19.1 46 164.4
endloop
endfacet
facet normal 0.19 -0.01 0.98
outer loop
vertex -21.4 42.7 164.8
vertex -17.8 40.7 164.1
vertex -19.1 46 164.4
endloop
endfacet
facet normal -0.094 -0.079 0.99
outer loop
vertex -17.8 40.7 164.1
vertex -14.1 38.8 164.3
vertex -19.1 46 164.4
endloop
endfacet
facet normal -0.22 -0.16 0.96
outer loop
vertex -6.4 39.2 166.1
vertex -19.1 46 164.4
vertex -14.1 38.8 164.3
endloop
endfacet
facet normal -0.23 0.13 0.96
outer loop
vertex -14.1 38.8 164.3
vertex -10.6 36.9 165.4
vertex -6.4 39.2 166.1
endloop
endfacet
facet normal -0.36 0.39 0.85
outer loop
vertex -10.6 36.9 165.4
vertex -6.2 34.6 168.3
vertex -6.4 39.2 166.1
endloop
endfacet
facet normal -0.79 0.23 0.56
outer loop
vertex -6.2 34.6 168.3
vertex -0.1 31.3 178.3
vertex -6.4 39.2 166.1
endloop
endfacet
facet normal -0.77 0.27 0.57
outer loop
vertex 2 34.8 179.5
vertex -6.4 39.2 166.1
vertex -0.1 31.3 178.3
endloop
endfacet
facet normal -0.81 0.55 -0.19
outer loop
vertex -0.1 31.3 178.3
vertex -2.8 32.8 194.5
vertex 2 34.8 179.5
endloop
endfacet
facet normal -0.9 0.37 -0.24
outer loop
vertex -1.5 36.6 195.5
vertex 2 34.8 179.5
vertex -2.8 32.8 194.5
endloop
endfacet
facet normal -0.37 0.35 -0.86
outer loop
vertex -2.8 32.8 194.5
vertex -15.4 39.5 202.6
vertex -1.5 36.6 195.5
endloop
endfacet
facet normal -0.43 0.11 -0.89
outer loop
vertex -14.6 43.6 202.7
vertex -1.5 36.6 195.5
vertex -15.4 39.5 202.6
endloop
endfacet
facet normal 0.36 -0.047 -0.93
outer loop
vertex -15.4 39.5 202.6
vertex -29 46.7 197
vertex -14.6 43.6 202.7
endloop
endfacet
facet normal 0.3 -0.27 -0.91
outer loop
vertex -27.9 50.7 196.2
vertex -14.6 43.6 202.7
vertex -29 46.7 197
endloop
endfacet
facet normal 0.87 -0.32 -0.38
outer loop
vertex -29 46.7 197
vertex -33.9 49.3 183.7
vertex -27.9 50.7 196.2
endloop
endfacet
facet normal 0.73 -0.62 -0.28
outer loop
vertex -32.1 52.9 180.4
vertex -27.9 50.7 196.2
vertex -33.9 49.3 183.7
endloop
endfacet
facet normal 0.47 0.11 0.88
outer loop
vertex -8.9 36 207.3
vertex -2.2 37 203.6
vertex -12.1 42.2 208.2
endloop
endfacet
facet normal -0.21 -0.25 0.95
outer loop
vertex -12.1 42.2 208.2
vertex -27.5 45.9 205.7
vertex -8.9 36 207.3
endloop
endfacet
facet normal -0.1 0.22 0.97
outer loop
vertex -12.1 42.2 208.2
vertex -26.9 50.1 204.8
vertex -27.5 45.9 205.7
endloop
endfacet
facet normal -0.66 0.27 -0.7
outer loop
vertex -16.7 44.7 115.5
vertex -17.9 40.8 115.1
vertex -18.7 41.2 116
endloop
endfacet
facet normal 0.61 -0.36 0.71
outer loop
vertex -20.2 42 105.3
vertex -19.1 41.5 104.1
vertex -18.1 45.4 105.2
endloop
endfacet
facet normal 0.78 -0.35 0.51
outer loop
vertex -19.1 41.5 104.1
vertex -17.9 41.4 102.2
vertex -18.1 45.4 105.2
endloop
endfacet
facet normal 0.83 -0.3 0.46
outer loop
vertex -17.9 41.4 102.2
vertex -15.9 44.3 100.5
vertex -18.1 45.4 105.2
endloop
endfacet
facet normal 0.8 -0.6 -0.075
outer loop
vertex -17.9 41.4 102.2
vertex -18.2 41.5 98.2
vertex -15.9 44.3 100.5
endloop
endfacet
facet normal 0.78 -0.5 -0.38
outer loop
vertex -16.7 44.7 115.5
vertex -18.7 41.2 116
vertex -22.1 43.1 106.4
endloop
endfacet
facet normal 0.81 -0.42 -0.41
outer loop
vertex -16.7 44.7 115.5
vertex -22.1 43.1 106.4
vertex -20.3 46.6 106.4
endloop
endfacet
facet normal -0.47 -0.88 -0.0003
outer loop
vertex -39.9 52.5 47.4
vertex -20.2 42 101.2
vertex -62.5 64.5 121
endloop
endfacet
facet normal -0.47 -0.88 -0.0003
outer loop
vertex -39.9 52.5 47.4
vertex -62.5 64.5 121
vertex -82.2 75 67.2
endloop
endfacet
facet normal 0.39 -0.22 0.89
outer loop
vertex -18.1 45.4 105.2
vertex -22.1 43.1 106.4
vertex -20.2 42 105.3
endloop
endfacet
facet normal 0.38 -0.2 0.9
outer loop
vertex -18.1 45.4 105.2
vertex -20.3 46.6 106.4
vertex -22.1 43.1 106.4
endloop
endfacet
facet normal -0.72 0.24 0.65
outer loop
vertex -26.9 50.1 204.8
vertex -37.4 51.2 192.6
vertex -27.5 45.9 205.7
endloop
endfacet
facet normal -0.65 0.47 0.6
outer loop
vertex -26.9 50.1 204.8
vertex -35.7 54.8 191.6
vertex -37.4 51.2 192.6
endloop
endfacet
facet normal -0.82 0.48 0.33
outer loop
vertex -35.7 54.8 191.6
vertex -58.4 62.4 123.5
vertex -37.4 51.2 192.6
endloop
endfacet
facet normal -0.84 0.43 0.33
outer loop
vertex -35.7 54.8 191.6
vertex -56.6 65.9 123.5
vertex -58.4 62.4 123.5
endloop
endfacet
facet normal -0.46 -0.89 0.022
outer loop
vertex -47.2 56.4 29.8
vertex -88.4 78.3 49.5
vertex -49.1 57.4 30.3
endloop
endfacet
facet normal -0.53 -0.82 -0.19
outer loop
vertex -49.1 57.4 30.3
vertex -88.4 78.3 49.5
vertex -88.1 78.2 49.1
endloop
endfacet
facet normal -0.4 -0.9 0.18
outer loop
vertex -49.1 57.4 30.3
vertex -88.1 78.2 49.1
vertex -86.4 77.2 47.8
endloop
endfacet
facet normal -0.17 0.17 -0.97
outer loop
vertex -47.2 56.4 29.8
vertex -49.1 57.4 30.3
vertex -49 57.5 30.3
endloop
endfacet
facet normal -0.28 0.28 -0.92
outer loop
vertex -49 57.5 30.3
vertex -49.1 57.4 30.3
vertex -86.4 77.2 47.8
endloop
endfacet
facet normal -0.04 0.62 -0.78
outer loop
vertex -49 57.5 30.3
vertex -86.4 77.2 47.8
vertex -87.3 77.9 48.4
endloop
endfacet
facet normal 0.24 -0.12 0.96
outer loop
vertex -56.6 65.9 123.5
vertex -61.4 64.3 124.5
vertex -58.4 62.4 123.5
endloop
endfacet
facet normal -0.71 0.081 0.7
outer loop
vertex -65.3 66.6 120.3
vertex -61.4 64.3 124.5
vertex -61.7 68.6 123.7
endloop
endfacet
facet normal 0.14 0.19 0.97
outer loop
vertex -61.4 64.3 124.5
vertex -56.6 65.9 123.5
vertex -61.7 68.6 123.7
endloop
endfacet
facet normal -0.69 -0.33 -0.64
outer loop
vertex -86.4 77.2 47.8
vertex -88.1 78.2 49.1
vertex -87.3 77.9 48.4
endloop
endfacet
facet normal 0.41 0.91 0.082
outer loop
vertex -88.1 78.2 49.1
vertex -88.4 78.3 49.5
vertex -87.3 77.9 48.4
endloop
endfacet
facet normal 0.45 0.89 -0.0062
outer loop
vertex 87.7 -14.8 124.4
vertex 89.7 -15.8 125.9
vertex 91.8 -16.9 120.3
endloop
endfacet
facet normal 0.2 0.97 -0.12
outer loop
vertex 44.6 8.1 98.2
vertex 43.9 8.5 100.2
vertex 44.2 8.4 99.9
endloop
endfacet
facet normal -0.86 0.43 -0.28
outer loop
vertex 44.6 8.1 98.2
vertex 44.2 8.4 99.9
vertex 45.7 11.5 100
endloop
endfacet
facet normal 0.48 0.88 -0.014
outer loop
vertex -16.2 40.5 103.7
vertex -18.2 41.5 98.2
vertex -17.9 41.4 102.2
endloop
endfacet
facet normal 0.47 0.88 -0.0078
outer loop
vertex -17.9 41.4 102.2
vertex -18.6 41.8 104.9
vertex -16.2 40.5 103.7
endloop
endfacet
facet normal 0.52 0.85 -0.02
outer loop
vertex -61.4 64.3 124.5
vertex -65.3 66.6 120.3
vertex -63.3 65.5 125.9
endloop
endfacet
facet normal 0.46 0.088 -0.88
outer loop
vertex 118.7 -29.1 41.4
vertex 76.5 -6.6 21.5
vertex 119.1 -28.2 41.7
endloop
endfacet
facet normal 0.46 0.088 -0.88
outer loop
vertex 119.1 -28.2 41.7
vertex 76.5 -6.6 21.5
vertex 76.9 -5.7 21.8
endloop
endfacet
facet normal 0.45 0.053 -0.89
outer loop
vertex 76.9 -5.7 21.8
vertex 123 -25.9 43.8
vertex 119.1 -28.2 41.7
endloop
endfacet
facet normal 0.42 -0.031 -0.91
outer loop
vertex 76.9 -5.7 21.8
vertex 74.4 -4.4 20.6
vertex 123 -25.9 43.8
endloop
endfacet
facet normal 0.44 0.063 -0.89
outer loop
vertex 123 -25.9 43.8
vertex 121.5 -29.5 42.8
vertex 119.1 -28.2 41.7
endloop
endfacet
facet normal 0.45 0.059 -0.89
outer loop
vertex 123 -25.9 43.8
vertex 74.4 -4.4 20.6
vertex 75.9 -0.8 21.6
endloop
endfacet
facet normal -0.17 0.46 -0.87
outer loop
vertex -48.3 59.7 21.5
vertex -90.5 82.1 41.4
vertex -47.7 60.5 21.8
endloop
endfacet
facet normal -0.2 0.41 -0.89
outer loop
vertex -47.7 60.5 21.8
vertex -90.5 82.1 41.4
vertex -90 83 41.7
endloop
endfacet
facet normal -0.21 0.4 -0.89
outer loop
vertex -90 83 41.7
vertex -43.1 62.4 21.6
vertex -47.7 60.5 21.8
endloop
endfacet
facet normal -0.28 0.27 -0.92
outer loop
vertex -90 83 41.7
vertex -92.4 84.3 42.8
vertex -43.1 62.4 21.6
endloop
endfacet
facet normal -0.21 0.42 -0.88
outer loop
vertex -43.1 62.4 21.6
vertex -45.3 59.2 20.6
vertex -47.7 60.5 21.8
endloop
endfacet
facet normal -0.2 0.41 -0.89
outer loop
vertex -43.1 62.4 21.6
vertex -92.4 84.3 42.8
vertex -90.3 87.5 43.8
endloop
endfacet
facet normal 0.4 0.9 0.18
outer loop
vertex 121.5 -29.5 42.8
vertex 122.9 -28.9 36.6
vertex 119.1 -28.2 41.7
endloop
endfacet
facet normal 0.4 0.91 0.16
outer loop
vertex 76.9 -5.7 21.8
vertex 78.2 -5.2 15.6
vertex 74.4 -4.4 20.6
endloop
endfacet
facet normal 0.53 0.83 0.16
outer loop
vertex -48 61.9 15.6
vertex -47.7 60.5 21.8
vertex -45.3 59.2 20.6
endloop
endfacet
facet normal 0.53 0.83 0.16
outer loop
vertex -92.7 85.7 36.6
vertex -92.4 84.3 42.8
vertex -90 83 41.7
endloop
endfacet
facet normal -0.12 0.99 0
outer loop
vertex 117.4 -26.6 54.7
vertex 117.4 -26.6 54.9
vertex 123 -25.9 43.8
endloop
endfacet
facet normal 0.36 0.9 0.24
outer loop
vertex 123 -25.9 43.8
vertex 75.9 -0.8 21.6
vertex 117.4 -26.6 54.7
endloop
endfacet
facet normal 0.36 0.9 0.25
outer loop
vertex 75.9 -0.8 21.6
vertex 70.3 -1.6 32.7
vertex 117.4 -26.6 54.7
endloop
endfacet
facet normal 0.54 0.81 0.24
outer loop
vertex -43.1 62.4 21.6
vertex -87.7 82.4 54.8
vertex -40.6 57.4 32.7
endloop
endfacet
facet normal 0.54 0.8 0.24
outer loop
vertex -43.1 62.4 21.6
vertex -90.3 87.5 43.8
vertex -87.7 82.4 54.8
endloop
endfacet
facet normal 0.47 0.88 0
outer loop
vertex 117.4 -26.6 54.7
vertex 93.4 -13.8 120.3
vertex 117.4 -26.6 54.9
endloop
endfacet
facet normal 0.46 0.89 -0.003
outer loop
vertex 117.4 -26.6 54.7
vertex 91.7 -12.9 123
vertex 93.4 -13.8 120.3
endloop
endfacet
facet normal 0.45 0.89 -0.0076
outer loop
vertex 117.4 -26.6 54.7
vertex 87.8 -10.9 124.1
vertex 91.7 -12.9 123
endloop
endfacet
facet normal 0.47 0.88 0.00011
outer loop
vertex 117.4 -26.6 54.7
vertex 74.8 -4 118.1
vertex 87.8 -10.9 124.1
endloop
endfacet
facet normal 0.47 0.88 0.00012
outer loop
vertex 117.4 -26.6 54.7
vertex 70.3 -1.6 32.7
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.47 0.88 3.3e-05
outer loop
vertex 70.3 -1.6 32.7
vertex 45.7 11.5 100
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.47 0.88 0.0005
outer loop
vertex 45.7 11.5 100
vertex 28.4 20.7 115.1
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.47 0.88 -0.00062
outer loop
vertex 28.4 20.7 115.1
vertex 2 34.8 179.5
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.47 0.88 0.0044
outer loop
vertex 2 34.8 179.5
vertex -1.5 36.6 195.5
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.47 0.88 -0.0033
outer loop
vertex -1.5 36.6 195.5
vertex -2.2 37 203.6
vertex 74.8 -4 118.1
endloop
endfacet
facet normal 0.47 0.88 -0.0023
outer loop
vertex 28.4 20.7 115.1
vertex -6.4 39.2 166.1
vertex 2 34.8 179.5
endloop
endfacet
facet normal 0.47 0.88 -0.003
outer loop
vertex -1.5 36.6 195.5
vertex -14.6 43.6 202.7
vertex -2.2 37 203.6
endloop
endfacet
facet normal 0.47 0.88 0.012
outer loop
vertex -14.6 43.6 202.7
vertex -12.1 42.2 208.2
vertex -2.2 37 203.6
endloop
endfacet
facet normal 0.47 0.88 0.0021
outer loop
vertex 28.4 20.7 115.1
vertex -19.1 46 164.4
vertex -6.4 39.2 166.1
endloop
endfacet
facet normal 0.47 0.88 -0.00041
outer loop
vertex 28.4 20.7 115.1
vertex -16.7 44.7 115.5
vertex -19.1 46 164.4
endloop
endfacet
facet normal 0.49 0.87 0.025
outer loop
vertex -15.9 44.3 100.5
vertex -20.3 46.6 106.4
vertex -18.1 45.4 105.2
endloop
endfacet
facet normal 0.47 0.88 -0.00054
outer loop
vertex -16.7 44.7 115.5
vertex -20.3 46.6 106.4
vertex -19.1 46 164.4
endloop
endfacet
facet normal 0.47 0.88 0.012
outer loop
vertex -14.6 43.6 202.7
vertex -26.9 50.1 204.8
vertex -12.1 42.2 208.2
endloop
endfacet
facet normal 0.47 0.88 0.0072
outer loop
vertex -14.6 43.6 202.7
vertex -27.9 50.7 196.2
vertex -26.9 50.1 204.8
endloop
endfacet
facet normal 0.47 0.88 -0.00057
outer loop
vertex -20.3 46.6 106.4
vertex -27 50.2 169.7
vertex -19.1 46 164.4
endloop
endfacet
facet normal 0.47 0.88 -0.00095
outer loop
vertex -20.3 46.6 106.4
vertex -32.1 52.9 180.4
vertex -27 50.2 169.7
endloop
endfacet
facet normal 0.42 0.91 0.014
outer loop
vertex -27.9 50.7 196.2
vertex -32.1 52.9 180.4
vertex -26.9 50.1 204.8
endloop
endfacet
facet normal 0.47 0.88 0.0012
outer loop
vertex -32.1 52.9 180.4
vertex -35.7 54.8 191.6
vertex -26.9 50.1 204.8
endloop
endfacet
facet normal 0.46 0.89 -0.0017
outer loop
vertex -20.3 46.6 106.4
vertex -35.7 54.8 191.6
vertex -32.1 52.9 180.4
endloop
endfacet
facet normal 0.47 0.88 -4.3e-05
outer loop
vertex -20.3 46.6 106.4
vertex -40.6 57.4 32.7
vertex -35.7 54.8 191.6
endloop
endfacet
facet normal 0.46 0.89 0.0017
outer loop
vertex -15.9 44.3 100.5
vertex -40.6 57.4 32.7
vertex -20.3 46.6 106.4
endloop
endfacet
facet normal 0.47 0.88 -1.5e-05
outer loop
vertex -40.6 57.4 32.7
vertex -56.6 65.9 123.5
vertex -35.7 54.8 191.6
endloop
endfacet
facet normal 0.47 0.88 -0.00029
outer loop
vertex -40.6 57.4 32.7
vertex -61.7 68.6 123.7
vertex -56.6 65.9 123.5
endloop
endfacet
facet normal 0.47 0.88 -4.6e-06
outer loop
vertex -40.6 57.4 32.7
vertex -87.7 82.4 54.8
vertex -61.7 68.6 123.7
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
