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
facet normal -0.94 -0.31 0.14
outer loop
vertex -34.9 -106.6 69.6
vertex -32.9 -112 71
vertex -32.9 -88.1 126.1
endloop
endfacet
facet normal -0.93 0.33 -0.14
outer loop
vertex -32.8 -54 46.6
vertex -34.9 -58.6 49.6
vertex -34.9 -37.2 101.2
endloop
endfacet
facet normal -0.92 -0.37 0.15
outer loop
vertex -34.9 -85.2 121.1
vertex -34.9 -106.6 69.6
vertex -32.9 -88.1 126.1
endloop
endfacet
facet normal -0.97 0.21 -0.1
outer loop
vertex -33.1 -28.7 101.4
vertex -32.8 -54 46.6
vertex -34.9 -37.2 101.2
endloop
endfacet
facet normal -0.93 -0.35 -0.14
outer loop
vertex -34.9 37.2 101.2
vertex -34.9 58.6 49.6
vertex -32.9 54.4 46.8
endloop
endfacet
facet normal -0.87 0.19 0.46
outer loop
vertex -34.9 -85.2 121.1
vertex -32.9 -88.1 126.1
vertex -34.9 -37.2 101.2
endloop
endfacet
facet normal -1 -0.038 0.0022
outer loop
vertex -34.9 -37.2 101.2
vertex -32.9 -88.1 126.1
vertex -34.9 -33.4 165.9
endloop
endfacet
facet normal -0.98 0.21 -0.012
outer loop
vertex -34.9 -37.2 101.2
vertex -34.9 -33.4 165.9
vertex -33.1 -28.7 101.4
endloop
endfacet
facet normal -1 0.015 -0.027
outer loop
vertex -33.1 -28.7 101.4
vertex -34.9 -33.4 165.9
vertex -32.8 -13 98.8
endloop
endfacet
facet normal -1 0.054 -0.015
outer loop
vertex -32.8 -13 98.8
vertex -34.9 -33.4 165.9
vertex -32.7 24.8 227.9
endloop
endfacet
facet normal -1 -0.025 0.008
outer loop
vertex -32.8 -13 98.8
vertex -32.7 24.8 227.9
vertex -32.9 15.4 173.9
endloop
endfacet
facet normal -1 -0.067 0.015
outer loop
vertex -32.9 15.4 173.9
vertex -32.7 24.8 227.9
vertex -33 23 200.5
endloop
endfacet
facet normal -1 -0.019 0.0057
outer loop
vertex -32.8 -13 98.8
vertex -32.9 15.4 173.9
vertex -33.5 27 106.3
endloop
endfacet
facet normal -1 -0.011 0.007
outer loop
vertex -33.5 27 106.3
vertex -32.9 15.4 173.9
vertex -33.3 45.4 164.6
endloop
endfacet
facet normal -0.99 -0.12 0.04
outer loop
vertex -33.5 27 106.3
vertex -33.3 45.4 164.6
vertex -34.9 37.2 101.2
endloop
endfacet
facet normal -1 0.013 0.01
outer loop
vertex -33 23 200.5
vertex -32.7 24.8 227.9
vertex -32.7 50.7 194.1
endloop
endfacet
facet normal -0.98 -0.18 -0.093
outer loop
vertex -33.5 27 106.3
vertex -34.9 37.2 101.2
vertex -32.9 54.4 46.8
endloop
endfacet
facet normal -1 0.0036 0.0028
outer loop
vertex -32.7 50.7 194.1
vertex -32.7 24.8 227.9
vertex -32.6 75.6 197.8
endloop
endfacet
facet normal -1 0.001 0.02
outer loop
vertex -33.3 45.4 164.6
vertex -32.7 50.7 194.1
vertex -32.6 75.6 197.8
endloop
endfacet
facet normal -1 -0.0053 0.026
outer loop
vertex -34.9 37.2 101.2
vertex -33.3 45.4 164.6
vertex -32.6 75.6 197.8
endloop
endfacet
facet normal -1 0.014 0.018
outer loop
vertex -34.9 37.2 101.2
vertex -32.6 75.6 197.8
vertex -33.3 71.3 162.6
endloop
endfacet
facet normal -1 -0.014 0.034
outer loop
vertex -34.9 37.2 101.2
vertex -33.3 71.3 162.6
vertex -34.9 85.2 121.1
endloop
endfacet
facet normal -0.87 0.46 0.19
outer loop
vertex -34.9 85.2 121.1
vertex -33.3 71.3 162.6
vertex -32.3 88.2 125.8
endloop
endfacet
facet normal -0.87 0.44 0.2
outer loop
vertex -34.9 85.2 121.1
vertex -32.3 88.2 125.8
vertex -33 111.8 70.8
endloop
endfacet
facet normal -0.94 0.31 0.13
outer loop
vertex -34.9 106.6 69.6
vertex -34.9 85.2 121.1
vertex -33 111.8 70.8
endloop
endfacet
facet normal 0 -0.25 -0.97
outer loop
vertex -32.9 -112 71
vertex -34.9 -106.6 69.6
vertex -33.4 -106.6 69.6
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -33.4 -85.2 121.1
vertex -34.9 -106.6 69.6
vertex -34.9 -85.2 121.1
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -33.4 -85.2 121.1
vertex -33.4 -106.6 69.6
vertex -34.9 -106.6 69.6
endloop
endfacet
facet normal 0 -0.59 0.81
outer loop
vertex -32.9 -88.1 126.1
vertex -30.9 -33.4 165.9
vertex -34.9 -33.4 165.9
endloop
endfacet
facet normal -0.75 -0.37 0.55
outer loop
vertex -32.9 -88.1 126.1
vertex -30.9 -87 129.6
vertex -30.9 -33.4 165.9
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -34.9 -85.2 121.1
vertex -34.9 -37.2 101.2
vertex -33.4 -37.2 101.2
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -34.9 -85.2 121.1
vertex -33.4 -37.2 101.2
vertex -33.4 -85.2 121.1
endloop
endfacet
facet normal 0 -0.55 -0.84
outer loop
vertex -34.9 -58.6 49.6
vertex -32.8 -54 46.6
vertex -33.4 -58.6 49.6
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.4 -37.2 101.2
vertex -34.9 -37.2 101.2
vertex -34.9 -58.6 49.6
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.4 -37.2 101.2
vertex -34.9 -58.6 49.6
vertex -33.4 -58.6 49.6
endloop
endfacet
facet normal -0.71 0.64 -0.3
outer loop
vertex -30.9 -26.8 100.3
vertex -32.8 -54 46.6
vertex -33.1 -28.7 101.4
endloop
endfacet
facet normal -0.92 0.36 -0.15
outer loop
vertex -30.9 -26.8 100.3
vertex -30.9 -48.3 48.6
vertex -32.8 -54 46.6
endloop
endfacet
facet normal -0.0039 -0.78 0.62
outer loop
vertex -30.9 -33.1 166.3
vertex -30.9 -32.7 166.8
vertex -34.9 -33.4 165.9
endloop
endfacet
facet normal 0 -0.8 0.6
outer loop
vertex -30.9 -33.4 165.9
vertex -30.9 -33.1 166.3
vertex -34.9 -33.4 165.9
endloop
endfacet
facet normal -0.027 -0.73 0.68
outer loop
vertex -34.9 -33.4 165.9
vertex -30.9 -32.7 166.8
vertex -32.7 24.8 227.9
endloop
endfacet
facet normal 0.58 0.04 0.81
outer loop
vertex -30.9 30.7 163.6
vertex -30.9 34.8 163.4
vertex -33.3 45.4 164.6
endloop
endfacet
facet normal 0.9 0.12 0.43
outer loop
vertex -30.9 26.7 164.7
vertex -30.9 30.7 163.6
vertex -33.3 45.4 164.6
endloop
endfacet
facet normal 0.93 0.12 0.35
outer loop
vertex -33.3 45.4 164.6
vertex -32.9 15.4 173.9
vertex -30.9 26.7 164.7
endloop
endfacet
facet normal -0.69 -0.67 -0.28
outer loop
vertex -33.5 27 106.3
vertex -30.9 48.3 48.6
vertex -30.9 26.8 100.3
endloop
endfacet
facet normal 0.9 -0.17 0.4
outer loop
vertex -33.5 27 106.3
vertex -30.9 26.8 100.3
vertex -30.9 31.4 102.3
endloop
endfacet
facet normal 0.7 -0.66 -0.28
outer loop
vertex -33.5 27 106.3
vertex -30.9 31.4 102.3
vertex -30.9 29.9 105.9
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 37.2 101.2
vertex -34.9 58.6 49.6
vertex -34.9 37.2 101.2
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 37.2 101.2
vertex -33.4 58.6 49.6
vertex -34.9 58.6 49.6
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex -33.4 37.2 101.2
vertex -34.9 37.2 101.2
vertex -34.9 85.2 121.1
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex -33.4 37.2 101.2
vertex -34.9 85.2 121.1
vertex -33.4 85.2 121.1
endloop
endfacet
facet normal -0.92 -0.35 -0.17
outer loop
vertex -33.5 27 106.3
vertex -32.9 54.4 46.8
vertex -30.9 48.3 48.6
endloop
endfacet
facet normal 0 0.55 -0.83
outer loop
vertex -32.9 54.4 46.8
vertex -34.9 58.6 49.6
vertex -33.4 58.6 49.6
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -33.4 85.2 121.1
vertex -34.9 85.2 121.1
vertex -34.9 106.6 69.6
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -33.4 85.2 121.1
vertex -34.9 106.6 69.6
vertex -33.4 106.6 69.6
endloop
endfacet
facet normal 0 0.22 -0.97
outer loop
vertex -34.9 106.6 69.6
vertex -33 111.8 70.8
vertex -33.4 106.6 69.6
endloop
endfacet
facet normal 0.13 -0.91 0.39
outer loop
vertex -32.9 -88.1 126.1
vertex -32.9 -112 71
vertex -23.2 -100.5 94.3
endloop
endfacet
facet normal 0.2 -0.91 0.36
outer loop
vertex -23.2 -100.5 94.3
vertex -32.9 -112 71
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.036 -0.94 0.35
outer loop
vertex -23.2 -100.5 94.3
vertex -15.6 -127.6 22.5
vertex -13 -122.1 37.5
endloop
endfacet
facet normal -0.033 -0.94 0.35
outer loop
vertex -23.2 -100.5 94.3
vertex -13 -122.1 37.5
vertex -17.3 -104.3 84.7
endloop
endfacet
facet normal -0.024 -0.94 0.35
outer loop
vertex -13 -122.1 37.5
vertex -15.6 -127.6 22.5
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal -0.0033 -0.93 0.36
outer loop
vertex -32.9 -88.1 126.1
vertex -23.2 -100.5 94.3
vertex -3 -98.9 98.6
endloop
endfacet
facet normal -0.032 -0.94 0.35
outer loop
vertex -13 -122.1 37.5
vertex -11.1 -128.2 21.2
vertex -5.2 -106.7 79.8
endloop
endfacet
facet normal -0.044 -0.94 0.35
outer loop
vertex -17.3 -104.3 84.7
vertex -13 -122.1 37.5
vertex -5.2 -106.7 79.8
endloop
endfacet
facet normal 0.081 -0.94 0.34
outer loop
vertex -5.2 -106.7 79.8
vertex -11.1 -128.2 21.2
vertex -0.6 -122.1 35.7
endloop
endfacet
facet normal 0.25 -0.9 0.34
outer loop
vertex -5.2 -106.7 79.8
vertex -0.6 -122.1 35.7
vertex -0.4 -103.8 83.9
endloop
endfacet
facet normal -0.9 -0.41 0.16
outer loop
vertex -0.4 -103.8 83.9
vertex -0.6 -122.1 35.7
vertex 0.1 -121.7 40.7
endloop
endfacet
facet normal -0.0095 -0.92 0.38
outer loop
vertex -0.4 -103.8 83.9
vertex 0.1 -121.7 40.7
vertex 0.7 -102.9 86.1
endloop
endfacet
facet normal -0.097 -0.92 0.38
outer loop
vertex 0.7 -102.9 86.1
vertex 0.1 -121.7 40.7
vertex 0.8 -121.4 41.6
endloop
endfacet
facet normal -0.97 -0.24 0.098
outer loop
vertex 0.7 -102.9 86.1
vertex 0.8 -121.4 41.6
vertex 1 -103.9 86.6
endloop
endfacet
facet normal -0.018 -0.92 0.4
outer loop
vertex -0.6 -122.1 35.7
vertex -11.1 -128.2 21.2
vertex 10.4 -122.4 35.5
endloop
endfacet
facet normal 0.91 -0.39 0.15
outer loop
vertex 1 -103.9 86.6
vertex 0.8 -121.4 41.6
vertex 1.9 -118.7 42
endloop
endfacet
facet normal -0.55 -0.8 0.25
outer loop
vertex 1 -103.9 86.6
vertex 1.9 -118.7 42
vertex 5.4 -120.8 43
endloop
endfacet
facet normal 0.92 -0.32 0.22
outer loop
vertex 1 -100.9 91
vertex 1 -103.9 86.6
vertex 5.4 -120.8 43
endloop
endfacet
facet normal 0.3 -0.87 0.39
outer loop
vertex 1 -100.9 91
vertex 5.4 -120.8 43
vertex 10.4 -122.4 35.5
endloop
endfacet
facet normal -0.0028 -0.93 0.38
outer loop
vertex 10.4 -122.4 35.5
vertex -11.1 -128.2 21.2
vertex 23.1 -128.1 21.7
endloop
endfacet
facet normal -0.032 -0.93 0.36
outer loop
vertex 1 -100.9 91
vertex 10.4 -122.4 35.5
vertex 23.1 -128.1 21.7
endloop
endfacet
facet normal -0.47 -0.86 0.19
outer loop
vertex 1 -100.9 91
vertex 23.1 -128.1 21.7
vertex 19.9 -122.7 38.4
endloop
endfacet
facet normal 0.078 -0.91 0.41
outer loop
vertex 0.2 -99.9 93.4
vertex 1 -100.9 91
vertex 19.9 -122.7 38.4
endloop
endfacet
facet normal 0.54 -0.69 0.48
outer loop
vertex 0.2 -99.9 93.4
vertex 19.9 -122.7 38.4
vertex 22.3 -121.3 37.7
endloop
endfacet
facet normal 0.55 -0.76 0.35
outer loop
vertex 19.9 -122.7 38.4
vertex 23.1 -128.1 21.7
vertex 22.3 -121.3 37.7
endloop
endfacet
facet normal -0.31 -0.88 0.36
outer loop
vertex 22.3 -121.3 37.7
vertex 23.1 -128.1 21.7
vertex 27.3 -127.4 27.1
endloop
endfacet
facet normal -0.3 -0.88 0.37
outer loop
vertex 22.3 -121.3 37.7
vertex 27.3 -127.4 27.1
vertex 28.1 -86.7 125.2
endloop
endfacet
facet normal 0.023 -0.93 0.37
outer loop
vertex 0.2 -99.9 93.4
vertex 22.3 -121.3 37.7
vertex 28.1 -86.7 125.2
endloop
endfacet
facet normal 0.14 -0.95 0.27
outer loop
vertex -3 -98.9 98.6
vertex 0.2 -99.9 93.4
vertex 28.1 -86.7 125.2
endloop
endfacet
facet normal 0.027 -0.92 0.39
outer loop
vertex -32.9 -88.1 126.1
vertex -3 -98.9 98.6
vertex 28.1 -86.7 125.2
endloop
endfacet
facet normal 0.43 -0.84 0.34
outer loop
vertex 28.1 -86.7 125.2
vertex 27.3 -127.4 27.1
vertex 28.1 -89 119.6
endloop
endfacet
facet normal -0.007 -0.92 0.38
outer loop
vertex 28.1 -89 119.6
vertex 27.3 -127.4 27.1
vertex 31 -121.2 42.1
endloop
endfacet
facet normal 0.064 -0.92 0.38
outer loop
vertex 28.1 -89 119.6
vertex 31 -121.2 42.1
vertex 31.6 -116.1 54.2
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex 28.1 -89 119.6
vertex 31.6 -116.1 54.2
vertex 31.6 -89 119.6
endloop
endfacet
facet normal 0.66 -0.74 0.14
outer loop
vertex 31 -121.2 42.1
vertex 27.3 -127.4 27.1
vertex 31.2 -123.4 29.7
endloop
endfacet
facet normal -0.0051 -0.92 0.39
outer loop
vertex 31.6 -116.1 54.2
vertex 31 -121.2 42.1
vertex 34.9 -120.8 43.1
endloop
endfacet
facet normal 0.079 0.92 -0.38
outer loop
vertex -33.4 -85.4 120.3
vertex -15.6 -127.6 22.5
vertex -33.3 -107.2 67.9
endloop
endfacet
facet normal 0.33 0.89 -0.32
outer loop
vertex -33.4 -85.4 120.3
vertex -17.3 -104.3 84.7
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.88 0.44 -0.19
outer loop
vertex -17.3 -104.3 84.7
vertex -15.3 -99.2 87.2
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.94 0.32 -0.14
outer loop
vertex -15.3 -99.2 87.2
vertex -15.1 -119.9 37.2
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.033 0.92 -0.38
outer loop
vertex -15.3 -99.2 87.2
vertex -14.7 -99.8 85.7
vertex -15.1 -119.9 37.2
endloop
endfacet
facet normal 0.13 0.92 -0.38
outer loop
vertex -14.7 -99.8 85.7
vertex -14.7 -119.5 38.3
vertex -15.1 -119.9 37.2
endloop
endfacet
facet normal 0.7 0.62 -0.35
outer loop
vertex -15.1 -119.9 37.2
vertex -13 -122.1 37.5
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.034 0.92 -0.38
outer loop
vertex -14.7 -99.8 85.7
vertex -13.6 -100.3 84.4
vertex -14.7 -119.5 38.3
endloop
endfacet
facet normal 0.77 0.58 -0.26
outer loop
vertex -13.6 -100.3 84.4
vertex -13 -122.1 37.5
vertex -14.7 -119.5 38.3
endloop
endfacet
facet normal -0.94 0.31 -0.15
outer loop
vertex -13.6 -100.3 84.4
vertex -12.3 -119.2 39
vertex -13 -122.1 37.5
endloop
endfacet
facet normal 0.042 0.92 -0.38
outer loop
vertex -13.6 -100.3 84.4
vertex -12.1 -100.7 83.6
vertex -12.3 -119.2 39
endloop
endfacet
facet normal 0.0089 0.92 -0.38
outer loop
vertex -12.1 -100.7 83.6
vertex -11.3 -119.5 38.3
vertex -12.3 -119.2 39
endloop
endfacet
facet normal 0.024 0.94 -0.35
outer loop
vertex -13 -122.1 37.5
vertex -11.1 -128.2 21.2
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.14 0.91 -0.38
outer loop
vertex -12.1 -100.7 83.6
vertex -10.9 -119.9 37.2
vertex -11.3 -119.5 38.3
endloop
endfacet
facet normal -0.71 0.63 -0.32
outer loop
vertex -13 -122.1 37.5
vertex -10.9 -119.9 37.2
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal -0.013 0.92 -0.38
outer loop
vertex -12.1 -100.7 83.6
vertex -10.4 -100.8 83.3
vertex -10.9 -119.9 37.2
endloop
endfacet
facet normal -0.07 0.87 -0.49
outer loop
vertex -33.4 -85.4 120.3
vertex -5.3 -99.3 91.8
vertex -17.3 -104.3 84.7
endloop
endfacet
facet normal 0.012 0.92 -0.38
outer loop
vertex -10.4 -100.8 83.3
vertex -8.6 -100.7 83.6
vertex -10.9 -119.9 37.2
endloop
endfacet
facet normal 0.93 0.33 -0.18
outer loop
vertex -10.9 -119.9 37.2
vertex -8.6 -100.7 83.6
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal 0.56 0.75 -0.35
outer loop
vertex -8.6 -100.7 83.6
vertex -5.3 -99.3 91.8
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal -0.016 0.93 -0.38
outer loop
vertex -5.3 -99.3 91.8
vertex -0.6 -122.1 35.7
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal -0.25 0.89 -0.38
outer loop
vertex -5.3 -99.3 91.8
vertex 1.9 -118.7 42
vertex -0.6 -122.1 35.7
endloop
endfacet
facet normal 0.018 0.92 -0.4
outer loop
vertex -0.6 -122.1 35.7
vertex 10.4 -122.4 35.5
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal 0.14 0.93 -0.34
outer loop
vertex -5.3 -99.3 91.8
vertex 10.4 -122.4 35.5
vertex 1.9 -118.7 42
endloop
endfacet
facet normal 0.0028 0.93 -0.38
outer loop
vertex 10.4 -122.4 35.5
vertex 23.1 -128.1 21.7
vertex -11.1 -128.2 21.2
endloop
endfacet
facet normal 0.004 0.93 -0.38
outer loop
vertex -5.3 -99.3 91.8
vertex 23.1 -128.1 21.7
vertex 10.4 -122.4 35.5
endloop
endfacet
facet normal -0.037 0.92 -0.39
outer loop
vertex -5.3 -99.3 91.8
vertex 22.3 -121.3 37.7
vertex 23.1 -128.1 21.7
endloop
endfacet
facet normal -0.11 0.9 -0.42
outer loop
vertex -5.3 -99.3 91.8
vertex 22.7 -108.1 65.7
vertex 22.3 -121.3 37.7
endloop
endfacet
facet normal -0.58 0.34 -0.74
outer loop
vertex -33.4 -85.4 120.3
vertex 22.7 -108.1 65.7
vertex -5.3 -99.3 91.8
endloop
endfacet
facet normal -0.14 0.91 -0.39
outer loop
vertex 22.3 -121.3 37.7
vertex 31.2 -123.4 29.7
vertex 23.1 -128.1 21.7
endloop
endfacet
facet normal -0.17 0.89 -0.42
outer loop
vertex 22.7 -108.1 65.7
vertex 31.2 -123.4 29.7
vertex 22.3 -121.3 37.7
endloop
endfacet
facet normal -0.00017 0.92 -0.38
outer loop
vertex -33.4 -85.4 120.3
vertex 27.5 -107.6 66.9
vertex 22.7 -108.1 65.7
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex -33.4 -85.4 120.3
vertex 27.6 -85.4 120.3
vertex 27.5 -107.6 66.9
endloop
endfacet
facet normal 0.57 0.76 -0.32
outer loop
vertex 27.6 -85.4 120.3
vertex 27.6 -107.8 66.6
vertex 27.5 -107.6 66.9
endloop
endfacet
facet normal -0.14 0.9 -0.42
outer loop
vertex 22.7 -108.1 65.7
vertex 30 -118.5 40.7
vertex 31.2 -123.4 29.7
endloop
endfacet
facet normal 0.03 0.91 -0.4
outer loop
vertex 30 -118.5 40.7
vertex 31 -118.4 41
vertex 31.2 -123.4 29.7
endloop
endfacet
facet normal -0.99 -0.098 -0.024
outer loop
vertex -33.3 -107.2 67.9
vertex -32.9 -112 71
vertex -33.4 -106.6 69.6
endloop
endfacet
facet normal -0.71 0.65 -0.27
outer loop
vertex -33.3 -107.2 67.9
vertex -33.4 -106.6 69.6
vertex -33.4 -85.4 120.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -85.4 120.3
vertex -33.4 -106.6 69.6
vertex -33.4 -85.2 121.1
endloop
endfacet
facet normal -0.99 0.07 -0.091
outer loop
vertex -33.3 -59.4 47.9
vertex -33.4 -58.6 49.6
vertex -32.8 -54 46.6
endloop
endfacet
facet normal -0.67 -0.68 0.28
outer loop
vertex -33.4 -58.6 49.6
vertex -33.3 -59.4 47.9
vertex -33.4 -37.6 100.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -85.4 120.3
vertex -33.4 -85.2 121.1
vertex -33.4 -37.6 100.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -37.6 100.5
vertex -33.4 -85.2 121.1
vertex -33.4 -37.2 101.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 -58.6 49.6
vertex -33.4 -37.6 100.5
vertex -33.4 -37.2 101.2
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -33.4 -85.4 120.3
vertex -33.4 -37.6 100.5
vertex 27.6 -37.6 100.5
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex -33.4 -85.4 120.3
vertex 27.6 -37.6 100.5
vertex 27.6 -85.4 120.3
endloop
endfacet
facet normal 0.095 -0.92 0.38
outer loop
vertex -33.4 -37.6 100.5
vertex -33.3 -59.4 47.9
vertex -14.8 -77.1 0.6
endloop
endfacet
facet normal 0.31 -0.86 0.4
outer loop
vertex -33.4 -37.6 100.5
vertex -14.8 -77.1 0.6
vertex -19.1 -49.2 64.4
endloop
endfacet
facet normal -0.014 -0.92 0.4
outer loop
vertex -19.1 -49.2 64.4
vertex -14.8 -77.1 0.6
vertex -7.1 -51.7 59.1
endloop
endfacet
facet normal -0.027 -0.92 0.4
outer loop
vertex -7.1 -51.7 59.1
vertex -14.8 -77.1 0.6
vertex 23 -78.2 0.6
endloop
endfacet
facet normal 0.042 -0.95 0.32
outer loop
vertex -33.4 -37.6 100.5
vertex -19.1 -49.2 64.4
vertex -6.4 -46.4 71
endloop
endfacet
facet normal -0.012 -0.91 0.41
outer loop
vertex -6.4 -46.4 71
vertex -7.1 -51.7 59.1
vertex 23 -78.2 0.6
endloop
endfacet
facet normal -0.13 -0.92 0.36
outer loop
vertex -6.4 -46.4 71
vertex 23 -78.2 0.6
vertex 22.7 -60.3 45.8
endloop
endfacet
facet normal -0.66 -0.62 -0.42
outer loop
vertex -33.4 -37.6 100.5
vertex -6.4 -46.4 71
vertex 22.7 -60.3 45.8
endloop
endfacet
facet normal 0.00031 -0.92 0.38
outer loop
vertex -33.4 -37.6 100.5
vertex 22.7 -60.3 45.8
vertex 27.5 -59.8 47
endloop
endfacet
facet normal 0 -0.92 0.38
outer loop
vertex -33.4 -37.6 100.5
vertex 27.5 -59.8 47
vertex 27.6 -37.6 100.5
endloop
endfacet
facet normal 0.22 -0.9 0.37
outer loop
vertex 27.6 -37.6 100.5
vertex 27.5 -59.8 47
vertex 27.6 -59.9 46.7
endloop
endfacet
facet normal -0.052 -0.93 0.37
outer loop
vertex 22.7 -60.3 45.8
vertex 23 -78.2 0.6
vertex 30 -70.6 20.8
endloop
endfacet
facet normal 0.63 -0.78 0.075
outer loop
vertex 30 -70.6 20.8
vertex 23 -78.2 0.6
vertex 32.1 -69 19.8
endloop
endfacet
facet normal 0.12 0.93 -0.35
outer loop
vertex -30.9 -33.3 103
vertex -19.1 -49.2 64.4
vertex -32.8 -54 46.6
endloop
endfacet
facet normal -0.4 0.8 -0.45
outer loop
vertex -30.9 -33.3 103
vertex -19.7 -43.4 75.2
vertex -19.1 -49.2 64.4
endloop
endfacet
facet normal 0.18 0.91 -0.38
outer loop
vertex -19.1 -49.2 64.4
vertex -14.8 -77.1 0.6
vertex -32.8 -54 46.6
endloop
endfacet
facet normal 0.014 0.92 -0.4
outer loop
vertex -19.1 -49.2 64.4
vertex -7.1 -51.7 59.1
vertex -14.8 -77.1 0.6
endloop
endfacet
facet normal 0.033 0.94 -0.33
outer loop
vertex -30.9 -33.3 103
vertex 2 -45.7 70.8
vertex -19.7 -43.4 75.2
endloop
endfacet
facet normal -0.11 0.92 -0.38
outer loop
vertex -7.1 -51.7 59.1
vertex 2 -45.7 70.8
vertex -14.8 -77.1 0.6
endloop
endfacet
facet normal 0.026 0.91 -0.41
outer loop
vertex 2 -45.7 70.8
vertex 23 -78.2 0.6
vertex -14.8 -77.1 0.6
endloop
endfacet
facet normal -0.32 0.82 -0.48
outer loop
vertex 2 -45.7 70.8
vertex 27.3 -74 4.9
vertex 23 -78.2 0.6
endloop
endfacet
facet normal 0.035 0.92 -0.38
outer loop
vertex 2 -45.7 70.8
vertex 27.6 -33.3 103
vertex 27.3 -74 4.9
endloop
endfacet
facet normal 0 0.93 -0.36
outer loop
vertex -30.9 -33.3 103
vertex 27.6 -33.3 103
vertex 2 -45.7 70.8
endloop
endfacet
facet normal -0.98 0.2 -0.08
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -34.7 99.5
vertex 27.3 -74 4.9
endloop
endfacet
facet normal 0 0.92 -0.38
outer loop
vertex 27.6 -34.7 99.5
vertex 28.1 -34.7 99.5
vertex 27.3 -74 4.9
endloop
endfacet
facet normal 0.97 0.24 -0.11
outer loop
vertex 28.1 -34.7 99.5
vertex 28.1 -35.6 97.5
vertex 27.3 -74 4.9
endloop
endfacet
facet normal 0.23 0.9 -0.37
outer loop
vertex 28.1 -35.6 97.5
vertex 32.1 -69 19.8
vertex 27.3 -74 4.9
endloop
endfacet
facet normal -0.99 0.13 -0.11
outer loop
vertex 28.1 -35.6 97.5
vertex 31.6 -62.8 32
vertex 32.1 -69 19.8
endloop
endfacet
facet normal 0.038 0.92 -0.38
outer loop
vertex 28.1 -35.6 97.5
vertex 31.6 -35 99.3
vertex 31.6 -62.8 32
endloop
endfacet
facet normal -0.31 0.84 -0.44
outer loop
vertex 31.6 -62.8 32
vertex 34.9 -67.4 20.9
vertex 32.1 -69 19.8
endloop
endfacet
facet normal -0.00043 -0.94 -0.35
outer loop
vertex -30.9 33.3 103
vertex -32.9 54.4 46.8
vertex -21.2 48.2 63.3
endloop
endfacet
facet normal 0.00088 -0.94 -0.35
outer loop
vertex -30.9 33.3 103
vertex -21.2 48.2 63.3
vertex -6.4 42.4 78.8
endloop
endfacet
facet normal 0.1 -0.9 -0.41
outer loop
vertex -21.2 48.2 63.3
vertex -32.9 54.4 46.8
vertex -16.7 76 3.5
endloop
endfacet
facet normal 0.27 -0.88 -0.39
outer loop
vertex -21.2 48.2 63.3
vertex -16.7 76 3.5
vertex -16.7 51.9 58.1
endloop
endfacet
facet normal -0.71 -0.65 -0.29
outer loop
vertex -16.7 51.9 58.1
vertex -16.7 76 3.5
vertex -15.4 75.6 1.2
endloop
endfacet
facet normal 0.016 -0.92 -0.38
outer loop
vertex -16.7 51.9 58.1
vertex -15.4 75.6 1.2
vertex -14.3 52.4 57
endloop
endfacet
facet normal 0.00049 -0.92 -0.38
outer loop
vertex -14.3 52.4 57
vertex -15.4 75.6 1.2
vertex -13.4 76.1 0
endloop
endfacet
facet normal -0.018 -0.92 -0.38
outer loop
vertex -14.3 52.4 57
vertex -13.4 76.1 0
vertex -11.7 52.6 56.4
endloop
endfacet
facet normal 0.47 -0.81 -0.35
outer loop
vertex -11.7 52.6 56.4
vertex -13.4 76.1 0
vertex -11.1 77.4 0.1
endloop
endfacet
facet normal -0.091 -0.91 -0.4
outer loop
vertex -11.7 52.6 56.4
vertex -11.1 77.4 0.1
vertex -1 50.6 58.5
endloop
endfacet
facet normal -0.0016 -0.91 -0.42
outer loop
vertex -1 50.6 58.5
vertex -11.1 77.4 0.1
vertex 20.5 77.3 0.2
endloop
endfacet
facet normal 0.45 -0.86 -0.23
outer loop
vertex -6.4 42.4 78.8
vertex -1 50.6 58.5
vertex 20.5 77.3 0.2
endloop
endfacet
facet normal 0.021 -0.92 -0.4
outer loop
vertex -6.4 42.4 78.8
vertex 20.5 77.3 0.2
vertex 33.3 70.4 16.7
endloop
endfacet
facet normal 0.046 -0.92 -0.39
outer loop
vertex -6.4 42.4 78.8
vertex 33.3 70.4 16.7
vertex 30 34.6 101.7
endloop
endfacet
facet normal 0.013 -0.94 -0.34
outer loop
vertex -30.9 33.3 103
vertex -6.4 42.4 78.8
vertex 30 34.6 101.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 37.2 101.2
vertex -33.4 37.6 100.5
vertex -33.4 58.6 49.6
endloop
endfacet
facet normal -0.67 0.68 0.28
outer loop
vertex -33.4 58.6 49.6
vertex -33.4 37.6 100.5
vertex -33.3 59.4 47.9
endloop
endfacet
facet normal -0.99 -0.06 -0.087
outer loop
vertex -32.9 54.4 46.8
vertex -33.4 58.6 49.6
vertex -33.3 59.4 47.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 37.6 100.5
vertex -33.4 37.2 101.2
vertex -33.4 85.2 121.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 37.6 100.5
vertex -33.4 85.2 121.1
vertex -33.4 85.4 120.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -33.4 85.4 120.3
vertex -33.4 85.2 121.1
vertex -33.4 106.6 69.6
endloop
endfacet
facet normal -0.71 -0.65 -0.27
outer loop
vertex -33.4 85.4 120.3
vertex -33.4 106.6 69.6
vertex -33.3 107.2 67.9
endloop
endfacet
facet normal -1 0.083 -0.029
outer loop
vertex -33.3 107.2 67.9
vertex -33.4 106.6 69.6
vertex -33 111.8 70.8
endloop
endfacet
facet normal 0.1 0.92 0.38
outer loop
vertex -33.4 37.6 100.5
vertex -16.7 76 3.5
vertex -33.3 59.4 47.9
endloop
endfacet
facet normal -0.86 0.51 0.055
outer loop
vertex -33.4 37.6 100.5
vertex -15.4 78.3 2.4
vertex -16.7 76 3.5
endloop
endfacet
facet normal -0.00018 0.92 0.38
outer loop
vertex -33.4 37.6 100.5
vertex -15.5 49.8 71.1
vertex -15.4 78.3 2.4
endloop
endfacet
facet normal -0.0017 0.92 0.38
outer loop
vertex -15.5 49.8 71.1
vertex -13.6 52.5 64.6
vertex -15.4 78.3 2.4
endloop
endfacet
facet normal -0.001 0.92 0.38
outer loop
vertex -13.6 52.5 64.6
vertex -13.4 78.8 1.2
vertex -15.4 78.3 2.4
endloop
endfacet
facet normal 0.02 0.92 0.38
outer loop
vertex -13.6 52.5 64.6
vertex -12.1 52.8 63.8
vertex -13.4 78.8 1.2
endloop
endfacet
facet normal 0.6 0.75 0.3
outer loop
vertex -12.1 52.8 63.8
vertex -11.1 77.4 0.1
vertex -13.4 78.8 1.2
endloop
endfacet
facet normal 0.39 0.86 0.34
outer loop
vertex -12.1 52.8 63.8
vertex -7.4 51 63
vertex -11.1 77.4 0.1
endloop
endfacet
facet normal 0.37 0.75 0.54
outer loop
vertex -33.4 37.6 100.5
vertex -6.4 45.6 70.7
vertex -15.5 49.8 71.1
endloop
endfacet
facet normal 0.0017 0.92 0.39
outer loop
vertex -7.4 51 63
vertex 20.5 77.3 0.2
vertex -11.1 77.4 0.1
endloop
endfacet
facet normal -0.42 0.89 0.18
outer loop
vertex -5.4 50.7 69
vertex 20.5 77.3 0.2
vertex -7.4 51 63
endloop
endfacet
facet normal -0.71 0.7 0.0054
outer loop
vertex -5.4 50.7 69
vertex 21.9 78.7 1.4
vertex 20.5 77.3 0.2
endloop
endfacet
facet normal 0.92 0.067 0.4
outer loop
vertex -6 50 70.5
vertex 21.9 78.7 1.4
vertex -5.4 50.7 69
endloop
endfacet
facet normal -0.002 0.92 0.38
outer loop
vertex -6 50 70.5
vertex 22.7 60.3 45.8
vertex 21.9 78.7 1.4
endloop
endfacet
facet normal 0.66 -0.026 0.75
outer loop
vertex -6.4 45.6 70.7
vertex 22.7 60.3 45.8
vertex -6 50 70.5
endloop
endfacet
facet normal -0.68 0.56 -0.47
outer loop
vertex -33.4 37.6 100.5
vertex 22.7 60.3 45.8
vertex -6.4 45.6 70.7
endloop
endfacet
facet normal 0.16 0.91 0.38
outer loop
vertex 22.7 60.3 45.8
vertex 33.3 70.4 16.7
vertex 21.9 78.7 1.4
endloop
endfacet
facet normal 0.00031 0.92 0.38
outer loop
vertex -33.4 37.6 100.5
vertex 27.5 59.8 47
vertex 22.7 60.3 45.8
endloop
endfacet
facet normal 0 0.92 0.38
outer loop
vertex -33.4 37.6 100.5
vertex 27.6 37.6 100.5
vertex 27.5 59.8 47
endloop
endfacet
facet normal 0.22 0.9 0.37
outer loop
vertex 27.6 37.6 100.5
vertex 27.6 59.9 46.7
vertex 27.5 59.8 47
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 27.6 37.6 100.5
vertex -33.4 37.6 100.5
vertex -33.4 85.4 120.3
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 27.6 37.6 100.5
vertex -33.4 85.4 120.3
vertex 27.6 85.4 120.3
endloop
endfacet
facet normal 0.073 -0.92 -0.38
outer loop
vertex -33.4 85.4 120.3
vertex -33.3 107.2 67.9
vertex -15.5 127.5 22.5
endloop
endfacet
facet normal 0.36 -0.88 -0.31
outer loop
vertex -33.4 85.4 120.3
vertex -15.5 127.5 22.5
vertex -19.4 103.6 85.2
endloop
endfacet
facet normal -0.62 -0.72 -0.31
outer loop
vertex -19.4 103.6 85.2
vertex -15.5 127.5 22.5
vertex -15.3 99.2 87.2
endloop
endfacet
facet normal -0.95 -0.29 -0.12
outer loop
vertex -15.3 99.2 87.2
vertex -15.5 127.5 22.5
vertex -15.1 119.9 37.2
endloop
endfacet
facet normal -0.033 -0.92 -0.38
outer loop
vertex -15.3 99.2 87.2
vertex -15.1 119.9 37.2
vertex -14.7 99.8 85.7
endloop
endfacet
facet normal 0.13 -0.92 -0.38
outer loop
vertex -14.7 99.8 85.7
vertex -15.1 119.9 37.2
vertex -14.7 119.5 38.3
endloop
endfacet
facet normal 0.71 -0.61 -0.34
outer loop
vertex -15.1 119.9 37.2
vertex -15.5 127.5 22.5
vertex -13.1 122 37.6
endloop
endfacet
facet normal -0.034 -0.92 -0.38
outer loop
vertex -14.7 99.8 85.7
vertex -14.7 119.5 38.3
vertex -13.6 100.3 84.4
endloop
endfacet
facet normal 0.78 -0.57 -0.26
outer loop
vertex -13.6 100.3 84.4
vertex -14.7 119.5 38.3
vertex -13.1 122 37.6
endloop
endfacet
facet normal -0.92 -0.35 -0.17
outer loop
vertex -13.6 100.3 84.4
vertex -13.1 122 37.6
vertex -12.3 119.2 39
endloop
endfacet
facet normal 0.042 -0.92 -0.38
outer loop
vertex -13.6 100.3 84.4
vertex -12.3 119.2 39
vertex -12.1 100.7 83.6
endloop
endfacet
facet normal 0.0089 -0.92 -0.38
outer loop
vertex -12.1 100.7 83.6
vertex -12.3 119.2 39
vertex -11.3 119.5 38.3
endloop
endfacet
facet normal 0.046 -0.94 -0.35
outer loop
vertex -13.1 122 37.6
vertex -15.5 127.5 22.5
vertex -11.1 128.2 21.2
endloop
endfacet
facet normal -0.14 -0.91 -0.38
outer loop
vertex -12.1 100.7 83.6
vertex -11.3 119.5 38.3
vertex -10.9 119.9 37.2
endloop
endfacet
facet normal -0.68 -0.65 -0.33
outer loop
vertex -13.1 122 37.6
vertex -11.1 128.2 21.2
vertex -10.9 119.9 37.2
endloop
endfacet
facet normal -0.013 -0.92 -0.38
outer loop
vertex -12.1 100.7 83.6
vertex -10.9 119.9 37.2
vertex -10.4 100.8 83.3
endloop
endfacet
facet normal 0.085 -0.9 -0.43
outer loop
vertex -33.4 85.4 120.3
vertex -19.4 103.6 85.2
vertex -6.4 100.8 93.6
endloop
endfacet
facet normal 0.73 -0.63 -0.27
outer loop
vertex -10.4 100.8 83.3
vertex -10.9 119.9 37.2
vertex -7.3 105.2 81.4
endloop
endfacet
facet normal 0.92 -0.34 -0.19
outer loop
vertex -10.9 119.9 37.2
vertex -11.1 128.2 21.2
vertex -7.3 105.2 81.4
endloop
endfacet
facet normal -0.1 -0.93 -0.35
outer loop
vertex -7.3 105.2 81.4
vertex -11.1 128.2 21.2
vertex 2.4 118.6 42.8
endloop
endfacet
facet normal -0.68 -0.62 -0.39
outer loop
vertex -5.4 98.5 88.8
vertex -7.3 105.2 81.4
vertex 2.4 118.6 42.8
endloop
endfacet
facet normal 0.043 -0.9 -0.43
outer loop
vertex 2.4 118.6 42.8
vertex -11.1 128.2 21.2
vertex 6.9 123.6 32.7
endloop
endfacet
facet normal 0.19 -0.91 -0.37
outer loop
vertex -5.4 98.5 88.8
vertex 2.4 118.6 42.8
vertex 6.9 123.6 32.7
endloop
endfacet
facet normal -0.0044 -0.93 -0.37
outer loop
vertex 6.9 123.6 32.7
vertex -11.1 128.2 21.2
vertex 23.5 127.8 21.8
endloop
endfacet
facet normal -0.043 -0.91 -0.42
outer loop
vertex -5.4 98.5 88.8
vertex 6.9 123.6 32.7
vertex 23.5 127.8 21.8
endloop
endfacet
facet normal -0.31 -0.81 -0.49
outer loop
vertex -5.4 98.5 88.8
vertex 23.5 127.8 21.8
vertex 19.9 119.9 37.2
endloop
endfacet
facet normal 0.15 -0.94 -0.31
outer loop
vertex -6 97.9 90.3
vertex -5.4 98.5 88.8
vertex 19.9 119.9 37.2
endloop
endfacet
facet normal 0.56 -0.82 -0.065
outer loop
vertex -6 97.9 90.3
vertex 19.9 119.9 37.2
vertex 22.3 121.5 37.8
endloop
endfacet
facet normal 0.58 -0.77 -0.26
outer loop
vertex 19.9 119.9 37.2
vertex 23.5 127.8 21.8
vertex 22.3 121.5 37.8
endloop
endfacet
facet normal -0.05 -0.9 -0.43
outer loop
vertex -6 97.9 90.3
vertex 22.3 121.5 37.8
vertex 22.7 108.1 65.7
endloop
endfacet
facet normal 0.65 -0.53 0.54
outer loop
vertex -6.4 100.8 93.6
vertex -6 97.9 90.3
vertex 22.7 108.1 65.7
endloop
endfacet
facet normal -0.68 -0.069 -0.73
outer loop
vertex -33.4 85.4 120.3
vertex -6.4 100.8 93.6
vertex 22.7 108.1 65.7
endloop
endfacet
facet normal -0.66 -0.68 -0.32
outer loop
vertex 22.7 108.1 65.7
vertex 22.3 121.5 37.8
vertex 23.5 127.8 21.8
endloop
endfacet
facet normal -0.00017 -0.92 -0.38
outer loop
vertex -33.4 85.4 120.3
vertex 22.7 108.1 65.7
vertex 27.5 107.6 66.9
endloop
endfacet
facet normal 0 -0.92 -0.38
outer loop
vertex -33.4 85.4 120.3
vertex 27.5 107.6 66.9
vertex 27.6 85.4 120.3
endloop
endfacet
facet normal 0.57 -0.76 -0.32
outer loop
vertex 27.6 85.4 120.3
vertex 27.5 107.6 66.9
vertex 27.6 107.8 66.6
endloop
endfacet
facet normal 0.15 -0.9 -0.4
outer loop
vertex 22.7 108.1 65.7
vertex 23.5 127.8 21.8
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal 0.14 0.91 0.39
outer loop
vertex -32.3 88.2 125.8
vertex -19.4 103.6 85.2
vertex -33 111.8 70.8
endloop
endfacet
facet normal -0.15 0.94 0.31
outer loop
vertex -32.3 88.2 125.8
vertex -19.7 99.2 98.4
vertex -19.4 103.6 85.2
endloop
endfacet
facet normal 0.17 0.92 0.36
outer loop
vertex -19.4 103.6 85.2
vertex -15.5 127.5 22.5
vertex -33 111.8 70.8
endloop
endfacet
facet normal -0.072 0.93 0.35
outer loop
vertex -19.4 103.6 85.2
vertex -13.1 122 37.6
vertex -15.5 127.5 22.5
endloop
endfacet
facet normal -0.046 0.94 0.35
outer loop
vertex -13.1 122 37.6
vertex -11.1 128.2 21.2
vertex -15.5 127.5 22.5
endloop
endfacet
facet normal -0.011 0.93 0.36
outer loop
vertex -19.4 103.6 85.2
vertex -7.3 105.2 81.4
vertex -13.1 122 37.6
endloop
endfacet
facet normal 0.02 0.93 0.36
outer loop
vertex -13.1 122 37.6
vertex -7.3 105.2 81.4
vertex -11.1 128.2 21.2
endloop
endfacet
facet normal 0.017 0.93 0.38
outer loop
vertex -32.3 88.2 125.8
vertex -2.7 99.1 97.9
vertex -19.7 99.2 98.4
endloop
endfacet
facet normal 0.056 0.93 0.35
outer loop
vertex -7.3 105.2 81.4
vertex -1.1 104.3 82.8
vertex -11.1 128.2 21.2
endloop
endfacet
facet normal -0.14 0.91 0.38
outer loop
vertex -1.1 104.3 82.8
vertex -0.6 122.9 38
vertex -11.1 128.2 21.2
endloop
endfacet
facet normal 0.31 0.88 0.37
outer loop
vertex -1.1 104.3 82.8
vertex -0.4 122.2 39.5
vertex -0.6 122.9 38
endloop
endfacet
facet normal 0.087 0.96 0.25
outer loop
vertex -0.6 122.9 38
vertex 6.9 123.6 32.7
vertex -11.1 128.2 21.2
endloop
endfacet
facet normal -0.0066 0.92 0.38
outer loop
vertex -1.1 104.3 82.8
vertex 0.2 103.4 85
vertex -0.4 122.2 39.5
endloop
endfacet
facet normal -0.031 0.92 0.38
outer loop
vertex 0.2 103.4 85
vertex 0.2 121.6 41
vertex -0.4 122.2 39.5
endloop
endfacet
facet normal -0.37 0.86 0.35
outer loop
vertex 0.2 103.4 85
vertex 1.6 102.6 88.4
vertex 0.2 121.6 41
endloop
endfacet
facet normal 0.71 0.66 0.25
outer loop
vertex 1.6 102.6 88.4
vertex 2.4 118.6 42.8
vertex 0.2 121.6 41
endloop
endfacet
facet normal -0.3 0.9 0.31
outer loop
vertex 1.6 102.6 88.4
vertex 6.9 123.6 32.7
vertex 2.4 118.6 42.8
endloop
endfacet
facet normal 0.0044 0.93 0.37
outer loop
vertex 6.9 123.6 32.7
vertex 23.5 127.8 21.8
vertex -11.1 128.2 21.2
endloop
endfacet
facet normal -0.0054 0.94 0.35
outer loop
vertex 1.6 102.6 88.4
vertex 23.5 127.8 21.8
vertex 6.9 123.6 32.7
endloop
endfacet
facet normal 0.056 0.93 0.37
outer loop
vertex 1.6 102.6 88.4
vertex 22.3 121.5 37.8
vertex 23.5 127.8 21.8
endloop
endfacet
facet normal -0.028 0.93 0.36
outer loop
vertex 22.3 121.5 37.8
vertex 32.6 119.5 43.7
vertex 23.5 127.8 21.8
endloop
endfacet
facet normal -0.04 0.92 0.38
outer loop
vertex 22.3 121.5 37.8
vertex 30.9 86.2 124
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal 0.065 0.93 0.37
outer loop
vertex 1.6 102.6 88.4
vertex 30.9 86.2 124
vertex 22.3 121.5 37.8
endloop
endfacet
facet normal 0.067 0.93 0.37
outer loop
vertex -2.7 99.1 97.9
vertex 30.9 86.2 124
vertex 1.6 102.6 88.4
endloop
endfacet
facet normal 0.04 0.92 0.4
outer loop
vertex -32.3 88.2 125.8
vertex 30.9 86.2 124
vertex -2.7 99.1 97.9
endloop
endfacet
facet normal -0.94 -0.24 -0.26
outer loop
vertex -32.9 -112 71
vertex -33.3 -107.2 67.9
vertex -15.6 -127.6 22.5
endloop
endfacet
facet normal -0.93 -0.0013 -0.36
outer loop
vertex -33.3 -59.4 47.9
vertex -32.8 -54 46.6
vertex -14.8 -77.1 0.6
endloop
endfacet
facet normal -0.94 0.0019 -0.35
outer loop
vertex -16.7 76 3.5
vertex -32.9 54.4 46.8
vertex -33.3 59.4 47.9
endloop
endfacet
facet normal -0.94 0.23 -0.27
outer loop
vertex -15.5 127.5 22.5
vertex -33.3 107.2 67.9
vertex -33 111.8 70.8
endloop
endfacet
facet normal 0.92 -0.36 0.15
outer loop
vertex -30.9 -48.3 48.6
vertex -30.9 -33.4 84.5
vertex -32.8 -54 46.6
endloop
endfacet
facet normal 0.93 0.35 0.14
outer loop
vertex -30.9 33.4 84.5
vertex -30.9 48.3 48.6
vertex -32.9 54.4 46.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 26.8 100.3
vertex -30.9 48.3 48.6
vertex -30.9 33.4 84.5
endloop
endfacet
facet normal 0.8 -0.53 -0.29
outer loop
vertex -32.9 -88.1 126.1
vertex -30.9 -83.9 124
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -83.9 124
vertex -30.9 -36.4 103.2
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -84.3 123.1
vertex -30.9 -36.4 103.2
vertex -30.9 -83.9 124
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.4 103.2
vertex -30.9 -36.1 104.2
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.2
vertex -30.9 -36 119.3
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36 119.3
vertex -30.9 -36 137.5
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.2
vertex -30.9 -35.9 118.5
vertex -30.9 -36 119.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36 137.5
vertex -30.9 -35.9 138.4
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.2
vertex -30.9 -35 117.2
vertex -30.9 -35.9 118.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -35.9 138.4
vertex -30.9 -35 139.7
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.2
vertex -30.9 -33.5 116.5
vertex -30.9 -35 117.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -35 139.7
vertex -30.9 -33.5 140.4
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.5 140.4
vertex -30.9 -33.4 165.9
vertex -30.9 -87 129.6
endloop
endfacet
facet normal 1 -0.093 0.0005
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -33.3 103
vertex -32.8 -54 46.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -36.1 104.2
vertex -30.9 -33.3 103
vertex -30.9 -33.5 116.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.3 103
vertex -30.9 -33.1 116.4
vertex -30.9 -33.5 116.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -33.1 116.4
vertex -30.9 -33.3 103
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.5 140.4
vertex -30.9 -33.1 140.4
vertex -30.9 -33.4 165.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.1 140.4
vertex -30.9 -33.1 166.3
vertex -30.9 -33.4 165.9
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -32.9 116.4
vertex -30.9 -33.1 116.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.1 140.4
vertex -30.9 -32.9 140.4
vertex -30.9 -33.1 166.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -32.9 140.4
vertex -30.9 -32.7 166.8
vertex -30.9 -33.1 166.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -31.7 116.7
vertex -30.9 -32.9 116.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -32.9 140.4
vertex -30.9 -31.7 140.2
vertex -30.9 -32.7 166.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -30.5 117.8
vertex -30.9 -31.7 116.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -31.7 140.2
vertex -30.9 -30.5 139.1
vertex -30.9 -32.7 166.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -30 119.3
vertex -30.9 -30.5 117.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -30.5 139.1
vertex -30.9 -30 137.5
vertex -30.9 -32.7 166.8
endloop
endfacet
facet normal 0.51 0.86 0
outer loop
vertex -30.9 -30 119.3
vertex -33.1 -28.7 101.4
vertex -30.9 -30 137.5
endloop
endfacet
facet normal 0.81 0.58 -0.057
outer loop
vertex -30.9 -33.4 84.5
vertex -33.1 -28.7 101.4
vertex -30.9 -30 119.3
endloop
endfacet
facet normal 0.7 -0.66 0.27
outer loop
vertex -30.9 -33.4 84.5
vertex -30.9 -26.8 100.3
vertex -33.1 -28.7 101.4
endloop
endfacet
facet normal 1 -0.029 -0.062
outer loop
vertex -33.1 -28.7 101.4
vertex -32.8 -13 98.8
vertex -30.9 -30 137.5
endloop
endfacet
facet normal 0.99 0.14 0.013
outer loop
vertex -30.9 -30 137.5
vertex -32.8 -13 98.8
vertex -30.9 -32.7 166.8
endloop
endfacet
facet normal 1 0.047 -0.014
outer loop
vertex -32.8 -13 98.8
vertex -32.7 24.8 227.9
vertex -30.9 -32.7 166.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 -48.3 48.6
vertex -30.9 -26.8 100.3
vertex -30.9 -33.4 84.5
endloop
endfacet
facet normal 1 0.025 -0.008
outer loop
vertex -32.8 -13 98.8
vertex -32.9 15.4 173.9
vertex -32.7 24.8 227.9
endloop
endfacet
facet normal 1 0.019 -0.0057
outer loop
vertex -32.8 -13 98.8
vertex -33.5 27 106.3
vertex -32.9 15.4 173.9
endloop
endfacet
facet normal 1 0.067 -0.015
outer loop
vertex -32.9 15.4 173.9
vertex -33 23 200.5
vertex -32.7 24.8 227.9
endloop
endfacet
facet normal 0.98 -0.21 -0.045
outer loop
vertex -33.5 27 106.3
vertex -30.9 26.7 164.7
vertex -32.9 15.4 173.9
endloop
endfacet
facet normal 0.74 -0.67 -0.036
outer loop
vertex -33.5 27 106.3
vertex -30.9 29.9 105.9
vertex -30.9 26.7 164.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 105.9
vertex -30.9 30 119.3
vertex -30.9 26.7 164.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30 119.3
vertex -30.9 30 137.5
vertex -30.9 26.7 164.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 105.9
vertex -30.9 30.1 118.5
vertex -30.9 30 119.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30 137.5
vertex -30.9 30.1 138.4
vertex -30.9 26.7 164.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30.1 138.4
vertex -30.9 30.7 163.6
vertex -30.9 26.7 164.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 105.9
vertex -30.9 31 117.2
vertex -30.9 30.1 118.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 30.1 138.4
vertex -30.9 31 139.7
vertex -30.9 30.7 163.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 29.9 105.9
vertex -30.9 31.4 102.3
vertex -30.9 31 117.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.3
vertex -30.9 32.5 116.5
vertex -30.9 31 117.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31 139.7
vertex -30.9 32.5 140.4
vertex -30.9 30.7 163.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.3
vertex -30.9 32.9 116.4
vertex -30.9 32.5 116.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 32.5 140.4
vertex -30.9 32.9 140.4
vertex -30.9 30.7 163.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.3
vertex -30.9 33.1 116.4
vertex -30.9 32.9 116.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 32.9 140.4
vertex -30.9 33.1 140.4
vertex -30.9 30.7 163.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.3
vertex -30.9 33.3 103
vertex -30.9 33.1 116.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 31.4 102.3
vertex -30.9 33.4 84.5
vertex -30.9 33.3 103
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 26.8 100.3
vertex -30.9 33.4 84.5
vertex -30.9 31.4 102.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103
vertex -30.9 34.3 116.7
vertex -30.9 33.1 116.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.1 140.4
vertex -30.9 34.3 140.2
vertex -30.9 30.7 163.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 34.3 140.2
vertex -30.9 34.8 163.4
vertex -30.9 30.7 163.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103
vertex -30.9 35.5 117.8
vertex -30.9 34.3 116.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 34.3 140.2
vertex -30.9 35.5 139.1
vertex -30.9 34.8 163.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103
vertex -30.9 36 119.3
vertex -30.9 35.5 117.8
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 35.5 139.1
vertex -30.9 36 137.5
vertex -30.9 34.8 163.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36 119.3
vertex -30.9 36.1 104.2
vertex -30.9 36 137.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 33.3 103
vertex -30.9 36.1 104.2
vertex -30.9 36 119.3
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.1 104.2
vertex -30.9 36.4 103.2
vertex -30.9 36 137.5
endloop
endfacet
facet normal 0.97 0.24 0.0028
outer loop
vertex -30.9 36.4 103.2
vertex -33.3 45.4 164.6
vertex -30.9 36 137.5
endloop
endfacet
facet normal 0.98 0.22 0.01
outer loop
vertex -30.9 36 137.5
vertex -33.3 45.4 164.6
vertex -30.9 34.8 163.4
endloop
endfacet
facet normal 1 -0.013 -0.01
outer loop
vertex -33 23 200.5
vertex -32.7 50.7 194.1
vertex -32.7 24.8 227.9
endloop
endfacet
facet normal 1 0.096 0.00052
outer loop
vertex -30.9 33.4 84.5
vertex -32.9 54.4 46.8
vertex -30.9 33.3 103
endloop
endfacet
facet normal 1 -0.0036 -0.0028
outer loop
vertex -32.7 50.7 194.1
vertex -32.6 75.6 197.8
vertex -32.7 24.8 227.9
endloop
endfacet
facet normal 1 -0.001 -0.02
outer loop
vertex -33.3 45.4 164.6
vertex -32.6 75.6 197.8
vertex -32.7 50.7 194.1
endloop
endfacet
facet normal 1 -0.079 0.05
outer loop
vertex -30.9 36.4 103.2
vertex -32.6 75.6 197.8
vertex -33.3 45.4 164.6
endloop
endfacet
facet normal 0.99 0.13 -0.035
outer loop
vertex -30.9 36.4 103.2
vertex -33.3 71.3 162.6
vertex -32.6 75.6 197.8
endloop
endfacet
facet normal 1 -0.024 0.054
outer loop
vertex -30.9 36.4 103.2
vertex -30.9 83.9 124
vertex -33.3 71.3 162.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -30.9 36.4 103.2
vertex -30.9 84.3 123.1
vertex -30.9 83.9 124
endloop
endfacet
facet normal 0.96 0.25 0.14
outer loop
vertex -30.9 83.9 124
vertex -32.3 88.2 125.8
vertex -33.3 71.3 162.6
endloop
endfacet
facet normal 0.0076 0.44 0.9
outer loop
vertex -32.9 -88.1 126.1
vertex 28.1 -84.3 123.7
vertex -30.9 -83.9 124
endloop
endfacet
facet normal 0.00035 0.53 0.85
outer loop
vertex -32.9 -88.1 126.1
vertex 28.1 -86.7 125.2
vertex 28.1 -84.3 123.7
endloop
endfacet
facet normal 0 0.38 0.92
outer loop
vertex -30.9 -84.3 123.1
vertex 27.6 -36.4 103.2
vertex -30.9 -36.4 103.2
endloop
endfacet
facet normal 0 0.38 0.92
outer loop
vertex -30.9 -84.3 123.1
vertex 27.6 -84.3 123.1
vertex 27.6 -36.4 103.2
endloop
endfacet
facet normal -0.00017 0.91 -0.41
outer loop
vertex -30.9 -83.9 124
vertex 27.6 -84.2 123.3
vertex -30.9 -84.3 123.1
endloop
endfacet
facet normal 0 0.89 -0.45
outer loop
vertex 27.6 -84.2 123.3
vertex 27.6 -84.3 123.1
vertex -30.9 -84.3 123.1
endloop
endfacet
facet normal 0.0078 0.97 0.23
outer loop
vertex -30.9 -83.9 124
vertex 28.1 -84.3 123.7
vertex 27.6 -84.2 123.3
endloop
endfacet
facet normal 0 -0.96 0.29
outer loop
vertex 27.6 -36.1 104.2
vertex -30.9 -36.1 104.2
vertex -30.9 -36.4 103.2
endloop
endfacet
facet normal 0 -0.96 0.29
outer loop
vertex 27.6 -36.1 104.2
vertex -30.9 -36.4 103.2
vertex 27.6 -36.4 103.2
endloop
endfacet
facet normal 0 0.39 0.92
outer loop
vertex -30.9 -36.1 104.2
vertex 27.6 -33.3 103
vertex -30.9 -33.3 103
endloop
endfacet
facet normal 0 0.39 0.92
outer loop
vertex -30.9 -36.1 104.2
vertex 27.6 -36.1 104.2
vertex 27.6 -33.3 103
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex -30.9 -36 119.3
vertex -30.9 -35.9 118.5
vertex 27.6 -36 119.3
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex 27.6 -35.9 118.5
vertex 27.6 -36 119.3
vertex -30.9 -35.9 118.5
endloop
endfacet
facet normal 0 -0.82 -0.57
outer loop
vertex -30.9 -35.9 118.5
vertex -30.9 -35 117.2
vertex 27.6 -35.9 118.5
endloop
endfacet
facet normal 0 -0.82 -0.57
outer loop
vertex 27.6 -35 117.2
vertex 27.6 -35.9 118.5
vertex -30.9 -35 117.2
endloop
endfacet
facet normal 0 -0.42 -0.91
outer loop
vertex -30.9 -35 117.2
vertex -30.9 -33.5 116.5
vertex 27.6 -35 117.2
endloop
endfacet
facet normal 0 -0.42 -0.91
outer loop
vertex 27.6 -33.5 116.5
vertex 27.6 -35 117.2
vertex -30.9 -33.5 116.5
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex -30.9 -33.5 116.5
vertex -30.9 -33.1 116.4
vertex 27.6 -33.5 116.5
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex 27.6 -33.1 116.4
vertex 27.6 -33.5 116.5
vertex -30.9 -33.1 116.4
endloop
endfacet
facet normal 0.086 -1 0
outer loop
vertex -30.9 -36 137.5
vertex -30.9 -36 119.3
vertex 3.7 -33 124.5
endloop
endfacet
facet normal 0.039 -0.99 -0.13
outer loop
vertex -30.9 -36 137.5
vertex 3.7 -33 124.5
vertex 16 -33.5 132.3
endloop
endfacet
facet normal -0.1 -0.99 0.099
outer loop
vertex 16 -33.5 132.3
vertex 3.7 -33 124.5
vertex 27.6 -36 119.3
endloop
endfacet
facet normal 0 -0.87 0.5
outer loop
vertex 3.7 -33 124.5
vertex -30.9 -36 119.3
vertex 27.6 -36 119.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 -33.1 140.4
vertex -30.9 -33.5 140.4
vertex 27.6 -33.1 140.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.6 -33.5 140.4
vertex 27.6 -33.1 140.4
vertex -30.9 -33.5 140.4
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex -30.9 -33.5 140.4
vertex -30.9 -35 139.7
vertex 27.6 -33.5 140.4
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex 27.6 -35 139.7
vertex 27.6 -33.5 140.4
vertex -30.9 -35 139.7
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex -30.9 -35 139.7
vertex -30.9 -35.9 138.4
vertex 27.6 -35 139.7
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex 27.6 -35.9 138.4
vertex 27.6 -35 139.7
vertex -30.9 -35.9 138.4
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex -30.9 -35.9 138.4
vertex -30.9 -36 137.5
vertex 27.6 -35.9 138.4
endloop
endfacet
facet normal 0.0074 -0.93 -0.38
outer loop
vertex 16 -33.5 132.3
vertex 27.6 -35.9 138.4
vertex -30.9 -36 137.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 -33.1 116.4
vertex -30.9 -32.9 116.4
vertex 27.6 -32.9 116.4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 -33.1 116.4
vertex 27.6 -32.9 116.4
vertex 27.6 -33.1 116.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 -33.1 140.4
vertex 27.6 -32.9 140.4
vertex -30.9 -32.9 140.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 -33.1 140.4
vertex 27.6 -33.1 140.4
vertex 27.6 -32.9 140.4
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex -30.9 -32.9 116.4
vertex -30.9 -31.7 116.7
vertex 27.6 -32.9 116.4
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex 27.6 -31.7 116.7
vertex 27.6 -32.9 116.4
vertex -30.9 -31.7 116.7
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex -30.9 -31.7 116.7
vertex -30.9 -30.5 117.8
vertex 27.6 -31.7 116.7
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex 27.6 -30.5 117.8
vertex 27.6 -31.7 116.7
vertex -30.9 -30.5 117.8
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex -30.9 -30.5 117.8
vertex -30.9 -30 119.3
vertex 27.6 -30.5 117.8
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex 27.6 -30 119.3
vertex 27.6 -30.5 117.8
vertex -30.9 -30 119.3
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex -30.9 -30 137.5
vertex -30.9 -30.5 139.1
vertex 27.6 -30 137.5
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex 27.6 -30.5 139.1
vertex 27.6 -30 137.5
vertex -30.9 -30.5 139.1
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex -30.9 -30.5 139.1
vertex -30.9 -31.7 140.2
vertex 27.6 -30.5 139.1
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex 27.6 -31.7 140.2
vertex 27.6 -30.5 139.1
vertex -30.9 -31.7 140.2
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex -30.9 -31.7 140.2
vertex -30.9 -32.9 140.4
vertex 27.6 -31.7 140.2
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex 27.6 -32.9 140.4
vertex 27.6 -31.7 140.2
vertex -30.9 -32.9 140.4
endloop
endfacet
facet normal 0.086 1 0
outer loop
vertex -30.9 -30 137.5
vertex 3.7 -33 124.5
vertex -30.9 -30 119.3
endloop
endfacet
facet normal 0.069 1 -0.045
outer loop
vertex -30.9 -30 137.5
vertex 16 -33.5 132.3
vertex 3.7 -33 124.5
endloop
endfacet
facet normal 0 0.83 -0.56
outer loop
vertex -30.9 -30 137.5
vertex 27.6 -30 137.5
vertex 16 -33.5 132.3
endloop
endfacet
facet normal -0.29 0.96 0
outer loop
vertex 27.6 -30 137.5
vertex 27.6 -30 119.3
vertex 16 -33.5 132.3
endloop
endfacet
facet normal -0.081 0.98 0.19
outer loop
vertex 16 -33.5 132.3
vertex 27.6 -30 119.3
vertex 3.7 -33 124.5
endloop
endfacet
facet normal 0 0.87 0.5
outer loop
vertex 3.7 -33 124.5
vertex 27.6 -30 119.3
vertex -30.9 -30 119.3
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex -30.9 30 119.3
vertex -30.9 30.1 118.5
vertex 27.6 30 119.3
endloop
endfacet
facet normal 0 -0.99 -0.12
outer loop
vertex 27.6 30.1 118.5
vertex 27.6 30 119.3
vertex -30.9 30.1 118.5
endloop
endfacet
facet normal 0 -0.82 -0.57
outer loop
vertex -30.9 30.1 118.5
vertex -30.9 31 117.2
vertex 27.6 30.1 118.5
endloop
endfacet
facet normal 0 -0.82 -0.57
outer loop
vertex 27.6 31 117.2
vertex 27.6 30.1 118.5
vertex -30.9 31 117.2
endloop
endfacet
facet normal 0 -0.42 -0.91
outer loop
vertex -30.9 31 117.2
vertex -30.9 32.5 116.5
vertex 27.6 31 117.2
endloop
endfacet
facet normal 0 -0.42 -0.91
outer loop
vertex 27.6 32.5 116.5
vertex 27.6 31 117.2
vertex -30.9 32.5 116.5
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex -30.9 32.5 116.5
vertex -30.9 32.9 116.4
vertex 27.6 32.5 116.5
endloop
endfacet
facet normal 0 -0.24 -0.97
outer loop
vertex 27.6 32.9 116.4
vertex 27.6 32.5 116.5
vertex -30.9 32.9 116.4
endloop
endfacet
facet normal 0.088 -1 0
outer loop
vertex -30.9 30 137.5
vertex -30.9 30 119.3
vertex 3.1 33 129.7
endloop
endfacet
facet normal -0.046 -0.97 -0.23
outer loop
vertex 3.1 33 129.7
vertex 16.6 33 127
vertex 27.6 30 137.5
endloop
endfacet
facet normal 0 -0.93 -0.36
outer loop
vertex -30.9 30 137.5
vertex 3.1 33 129.7
vertex 27.6 30 137.5
endloop
endfacet
facet normal -0.26 -0.96 0
outer loop
vertex 27.6 30 137.5
vertex 16.6 33 127
vertex 27.6 30 119.3
endloop
endfacet
facet normal 0.095 -0.87 0.48
outer loop
vertex 16.6 33 127
vertex 3.1 33 129.7
vertex 27.6 30 119.3
endloop
endfacet
facet normal 0 -0.96 0.28
outer loop
vertex 3.1 33 129.7
vertex -30.9 30 119.3
vertex 27.6 30 119.3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 32.9 140.4
vertex -30.9 32.5 140.4
vertex 27.6 32.9 140.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.6 32.5 140.4
vertex 27.6 32.9 140.4
vertex -30.9 32.5 140.4
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex -30.9 32.5 140.4
vertex -30.9 31 139.7
vertex 27.6 32.5 140.4
endloop
endfacet
facet normal 0 -0.42 0.91
outer loop
vertex 27.6 31 139.7
vertex 27.6 32.5 140.4
vertex -30.9 31 139.7
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex -30.9 31 139.7
vertex -30.9 30.1 138.4
vertex 27.6 31 139.7
endloop
endfacet
facet normal 0 -0.82 0.57
outer loop
vertex 27.6 30.1 138.4
vertex 27.6 31 139.7
vertex -30.9 30.1 138.4
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex -30.9 30.1 138.4
vertex -30.9 30 137.5
vertex 27.6 30.1 138.4
endloop
endfacet
facet normal 0 -0.99 0.11
outer loop
vertex 27.6 30 137.5
vertex 27.6 30.1 138.4
vertex -30.9 30 137.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 32.9 116.4
vertex -30.9 33.1 116.4
vertex 27.6 33.1 116.4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -30.9 32.9 116.4
vertex 27.6 33.1 116.4
vertex 27.6 32.9 116.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 32.9 140.4
vertex 27.6 33.1 140.4
vertex -30.9 33.1 140.4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.9 32.9 140.4
vertex 27.6 32.9 140.4
vertex 27.6 33.1 140.4
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex -30.9 33.1 116.4
vertex -30.9 34.3 116.7
vertex 27.6 33.1 116.4
endloop
endfacet
facet normal 0 0.24 -0.97
outer loop
vertex 27.6 34.3 116.7
vertex 27.6 33.1 116.4
vertex -30.9 34.3 116.7
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex -30.9 34.3 116.7
vertex -30.9 35.5 117.8
vertex 27.6 34.3 116.7
endloop
endfacet
facet normal 0 0.68 -0.74
outer loop
vertex 27.6 35.5 117.8
vertex 27.6 34.3 116.7
vertex -30.9 35.5 117.8
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex -30.9 35.5 117.8
vertex -30.9 36 119.3
vertex 27.6 35.5 117.8
endloop
endfacet
facet normal 0 0.95 -0.32
outer loop
vertex 27.6 36 119.3
vertex 27.6 35.5 117.8
vertex -30.9 36 119.3
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex -30.9 36 137.5
vertex -30.9 35.5 139.1
vertex 27.6 36 137.5
endloop
endfacet
facet normal 0 0.95 0.3
outer loop
vertex 27.6 35.5 139.1
vertex 27.6 36 137.5
vertex -30.9 35.5 139.1
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex -30.9 35.5 139.1
vertex -30.9 34.3 140.2
vertex 27.6 35.5 139.1
endloop
endfacet
facet normal 0 0.68 0.74
outer loop
vertex 27.6 34.3 140.2
vertex 27.6 35.5 139.1
vertex -30.9 34.3 140.2
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex -30.9 34.3 140.2
vertex -30.9 33.1 140.4
vertex 27.6 34.3 140.2
endloop
endfacet
facet normal 0 0.16 0.99
outer loop
vertex 27.6 33.1 140.4
vertex 27.6 34.3 140.2
vertex -30.9 33.1 140.4
endloop
endfacet
facet normal 0 -0.39 0.92
outer loop
vertex -30.9 33.3 103
vertex 28.1 36.1 104.2
vertex -30.9 36.1 104.2
endloop
endfacet
facet normal 0.029 -0.85 0.53
outer loop
vertex -30.9 33.3 103
vertex 30 34.6 101.7
vertex 28.1 36.1 104.2
endloop
endfacet
facet normal 0.088 1 0
outer loop
vertex -30.9 36 137.5
vertex 3.1 33 129.7
vertex -30.9 36 119.3
endloop
endfacet
facet normal -0.046 0.97 -0.23
outer loop
vertex 3.1 33 129.7
vertex 27.6 36 137.5
vertex 16.6 33 127
endloop
endfacet
facet normal 0 0.93 -0.36
outer loop
vertex -30.9 36 137.5
vertex 27.6 36 137.5
vertex 3.1 33 129.7
endloop
endfacet
facet normal -0.26 0.96 0
outer loop
vertex 27.6 36 137.5
vertex 27.6 36 119.3
vertex 16.6 33 127
endloop
endfacet
facet normal 0.095 0.87 0.48
outer loop
vertex 16.6 33 127
vertex 27.6 36 119.3
vertex 3.1 33 129.7
endloop
endfacet
facet normal 0 0.96 0.28
outer loop
vertex 3.1 33 129.7
vertex 27.6 36 119.3
vertex -30.9 36 119.3
endloop
endfacet
facet normal -0.00098 0.96 0.29
outer loop
vertex -30.9 36.1 104.2
vertex 27.6 36.4 103.4
vertex -30.9 36.4 103.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 27.6 36.4 103.4
vertex 27.6 36.4 103.2
vertex -30.9 36.4 103.2
endloop
endfacet
facet normal 0 0.94 0.35
outer loop
vertex -30.9 36.1 104.2
vertex 28.1 36.1 104.2
vertex 27.6 36.4 103.4
endloop
endfacet
facet normal 0.57 0.82 -0.053
outer loop
vertex 28.1 36.1 104.2
vertex 30 34.6 101.7
vertex 27.6 36.4 103.4
endloop
endfacet
facet normal 0 -0.38 0.92
outer loop
vertex 27.6 36.4 103.2
vertex -30.9 84.3 123.1
vertex -30.9 36.4 103.2
endloop
endfacet
facet normal 0 -0.38 0.92
outer loop
vertex 27.6 36.4 103.2
vertex 27.6 84.3 123.1
vertex -30.9 84.3 123.1
endloop
endfacet
facet normal -0.00017 -0.91 -0.41
outer loop
vertex -30.9 83.9 124
vertex -30.9 84.3 123.1
vertex 27.6 84.2 123.3
endloop
endfacet
facet normal 0 -0.89 -0.45
outer loop
vertex 27.6 84.2 123.3
vertex -30.9 84.3 123.1
vertex 27.6 84.3 123.1
endloop
endfacet
facet normal -0.0078 -0.5 -0.87
outer loop
vertex -30.9 83.9 124
vertex 27.6 84.2 123.3
vertex 27.9 83.5 123.7
endloop
endfacet
facet normal 0.0021 -0.39 0.92
outer loop
vertex 27.9 83.5 123.7
vertex -32.3 88.2 125.8
vertex -30.9 83.9 124
endloop
endfacet
facet normal 0.024 -0.14 0.99
outer loop
vertex 27.9 83.5 123.7
vertex 30.9 86.2 124
vertex -32.3 88.2 125.8
endloop
endfacet
facet normal 0.69 -0.61 -0.38
outer loop
vertex -5.2 -106.7 79.8
vertex -0.4 -103.8 83.9
vertex 1 -103.9 86.6
endloop
endfacet
facet normal 0.89 0.037 -0.46
outer loop
vertex -0.4 -103.8 83.9
vertex 0.7 -102.9 86.1
vertex 1 -103.9 86.6
endloop
endfacet
facet normal 0.55 -0.69 0.47
outer loop
vertex 1 -100.9 91
vertex -3 -98.9 98.6
vertex 1 -103.9 86.6
endloop
endfacet
facet normal 0.55 -0.69 0.47
outer loop
vertex 1 -100.9 91
vertex 0.2 -99.9 93.4
vertex -3 -98.9 98.6
endloop
endfacet
facet normal 0.12 -0.9 0.43
outer loop
vertex -23.2 -100.5 94.3
vertex -17.3 -104.3 84.7
vertex -5.3 -99.3 91.8
endloop
endfacet
facet normal 0.044 -0.85 0.52
outer loop
vertex -17.3 -104.3 84.7
vertex -5.2 -106.7 79.8
vertex -5.3 -99.3 91.8
endloop
endfacet
facet normal 0.072 -1 0.034
outer loop
vertex -23.2 -100.5 94.3
vertex -5.3 -99.3 91.8
vertex -3 -98.9 98.6
endloop
endfacet
facet normal -0.81 -0.5 0.3
outer loop
vertex -5.3 -99.3 91.8
vertex -5.2 -106.7 79.8
vertex -3 -98.9 98.6
endloop
endfacet
facet normal -0.0036 -0.92 0.38
outer loop
vertex -3 -98.9 98.6
vertex -5.2 -106.7 79.8
vertex 1 -103.9 86.6
endloop
endfacet
facet normal 0.05 0.88 -0.47
outer loop
vertex -19.7 -43.4 75.2
vertex -6.4 -46.4 71
vertex -19.1 -49.2 64.4
endloop
endfacet
facet normal -0.074 0.69 -0.72
outer loop
vertex -19.7 -43.4 75.2
vertex 2 -45.7 70.8
vertex -6.4 -46.4 71
endloop
endfacet
facet normal -0.086 0.91 -0.4
outer loop
vertex -6.4 -46.4 71
vertex 2 -45.7 70.8
vertex -7.1 -51.7 59.1
endloop
endfacet
facet normal 0.02 -0.93 -0.37
outer loop
vertex -6.4 42.4 78.8
vertex -21.2 48.2 63.3
vertex -6.4 45.6 70.7
endloop
endfacet
facet normal 0.19 -0.91 0.36
outer loop
vertex -7.4 51 63
vertex -21.2 48.2 63.3
vertex -1 50.6 58.5
endloop
endfacet
facet normal -0.39 -0.78 -0.49
outer loop
vertex -7.4 51 63
vertex -1 50.6 58.5
vertex -6.4 45.6 70.7
endloop
endfacet
facet normal 0.031 -0.93 -0.37
outer loop
vertex -6.4 45.6 70.7
vertex -1 50.6 58.5
vertex -6.4 42.4 78.8
endloop
endfacet
facet normal -0.14 -0.74 -0.65
outer loop
vertex -16.7 51.9 58.1
vertex -14.3 52.4 57
vertex -21.2 48.2 63.3
endloop
endfacet
facet normal -0.081 -0.79 -0.61
outer loop
vertex -14.3 52.4 57
vertex -11.7 52.6 56.4
vertex -21.2 48.2 63.3
endloop
endfacet
facet normal -0.04 -0.82 -0.58
outer loop
vertex -11.7 52.6 56.4
vertex -1 50.6 58.5
vertex -21.2 48.2 63.3
endloop
endfacet
facet normal 0.69 0.71 -0.12
outer loop
vertex 0.2 103.4 85
vertex -1.1 104.3 82.8
vertex 1.6 102.6 88.4
endloop
endfacet
facet normal 0.083 0.96 0.25
outer loop
vertex -1.1 104.3 82.8
vertex -7.3 105.2 81.4
vertex 1.6 102.6 88.4
endloop
endfacet
facet normal 4.3e-16 0.95 0.32
outer loop
vertex -19.7 99.2 98.4
vertex -6.4 100.8 93.6
vertex -19.4 103.6 85.2
endloop
endfacet
facet normal 0.016 0.93 0.36
outer loop
vertex -19.7 99.2 98.4
vertex -2.7 99.1 97.9
vertex -6.4 100.8 93.6
endloop
endfacet
facet normal 0.041 0.94 0.34
outer loop
vertex -6.4 100.8 93.6
vertex -2.7 99.1 97.9
vertex -7.3 105.2 81.4
endloop
endfacet
facet normal 0.0016 0.94 0.35
outer loop
vertex -2.7 99.1 97.9
vertex 1.6 102.6 88.4
vertex -7.3 105.2 81.4
endloop
endfacet
facet normal -0.83 0.23 -0.51
outer loop
vertex -15.4 75.6 1.2
vertex -16.7 76 3.5
vertex -15.4 78.3 2.4
endloop
endfacet
facet normal -0.54 0.34 -0.77
outer loop
vertex -15.4 78.3 2.4
vertex -13.4 78.8 1.2
vertex -15.4 75.6 1.2
endloop
endfacet
facet normal -0.54 0.34 -0.77
outer loop
vertex -13.4 76.1 0
vertex -15.4 75.6 1.2
vertex -13.4 78.8 1.2
endloop
endfacet
facet normal -0.19 0.4 -0.9
outer loop
vertex -13.4 78.8 1.2
vertex -11.1 77.4 0.1
vertex -13.4 76.1 0
endloop
endfacet
facet normal 0.18 0.046 0.98
outer loop
vertex -17.3 -104.3 84.7
vertex -10.4 -100.8 83.3
vertex -12.1 -100.7 83.6
endloop
endfacet
facet normal 0.39 -0.29 0.87
outer loop
vertex -17.3 -104.3 84.7
vertex -12.1 -100.7 83.6
vertex -13.6 -100.3 84.4
endloop
endfacet
facet normal 0.57 -0.48 0.67
outer loop
vertex -17.3 -104.3 84.7
vertex -13.6 -100.3 84.4
vertex -14.7 -99.8 85.7
endloop
endfacet
facet normal 0.7 -0.52 0.49
outer loop
vertex -17.3 -104.3 84.7
vertex -14.7 -99.8 85.7
vertex -15.3 -99.2 87.2
endloop
endfacet
facet normal -0.38 0.92 -0.0037
outer loop
vertex -17.3 -104.3 84.7
vertex -5.3 -99.3 91.8
vertex -8.6 -100.7 83.6
endloop
endfacet
facet normal -0.16 0.62 0.76
outer loop
vertex -17.3 -104.3 84.7
vertex -8.6 -100.7 83.6
vertex -10.4 -100.8 83.3
endloop
endfacet
facet normal 0.071 -0.25 0.97
outer loop
vertex -7.4 51 63
vertex -12.1 52.8 63.8
vertex -21.2 48.2 63.3
endloop
endfacet
facet normal 0.39 -0.82 0.42
outer loop
vertex -21.2 48.2 63.3
vertex -12.1 52.8 63.8
vertex -13.6 52.5 64.6
endloop
endfacet
facet normal 0.51 -0.84 -0.2
outer loop
vertex -21.2 48.2 63.3
vertex -13.6 52.5 64.6
vertex -15.5 49.8 71.1
endloop
endfacet
facet normal 0.36 0.83 -0.43
outer loop
vertex -21.2 48.2 63.3
vertex -15.5 49.8 71.1
vertex -6.4 45.6 70.7
endloop
endfacet
facet normal -0.94 0.07 -0.34
outer loop
vertex -6.4 45.6 70.7
vertex -6 50 70.5
vertex -5.4 50.7 69
endloop
endfacet
facet normal -0.91 0.28 0.32
outer loop
vertex -6.4 45.6 70.7
vertex -5.4 50.7 69
vertex -7.4 51 63
endloop
endfacet
facet normal 0.15 0.3 0.94
outer loop
vertex -10.4 100.8 83.3
vertex -7.3 105.2 81.4
vertex -12.1 100.7 83.6
endloop
endfacet
facet normal 0.27 0.17 0.95
outer loop
vertex -12.1 100.7 83.6
vertex -7.3 105.2 81.4
vertex -19.4 103.6 85.2
endloop
endfacet
facet normal 0.35 0.4 0.85
outer loop
vertex -12.1 100.7 83.6
vertex -19.4 103.6 85.2
vertex -13.6 100.3 84.4
endloop
endfacet
facet normal 0.45 0.64 0.63
outer loop
vertex -13.6 100.3 84.4
vertex -19.4 103.6 85.2
vertex -14.7 99.8 85.7
endloop
endfacet
facet normal 0.52 0.7 0.49
outer loop
vertex -14.7 99.8 85.7
vertex -19.4 103.6 85.2
vertex -15.3 99.2 87.2
endloop
endfacet
facet normal -0.93 0.2 -0.29
outer loop
vertex -6 97.9 90.3
vertex -6.4 100.8 93.6
vertex -5.4 98.5 88.8
endloop
endfacet
facet normal -0.95 -0.32 -0.045
outer loop
vertex -5.4 98.5 88.8
vertex -6.4 100.8 93.6
vertex -7.3 105.2 81.4
endloop
endfacet
facet normal 0.67 0.58 -0.46
outer loop
vertex -15.1 -119.9 37.2
vertex -14.7 -119.5 38.3
vertex -13 -122.1 37.5
endloop
endfacet
facet normal -0.39 0.5 -0.77
outer loop
vertex -12.3 -119.2 39
vertex -11.3 -119.5 38.3
vertex -13 -122.1 37.5
endloop
endfacet
facet normal -0.67 0.58 -0.46
outer loop
vertex -11.3 -119.5 38.3
vertex -10.9 -119.9 37.2
vertex -13 -122.1 37.5
endloop
endfacet
facet normal -0.66 -0.6 -0.46
outer loop
vertex -10.9 119.9 37.2
vertex -11.3 119.5 38.3
vertex -13.1 122 37.6
endloop
endfacet
facet normal -0.39 -0.5 -0.77
outer loop
vertex -11.3 119.5 38.3
vertex -12.3 119.2 39
vertex -13.1 122 37.6
endloop
endfacet
facet normal 0.69 -0.57 -0.46
outer loop
vertex -14.7 119.5 38.3
vertex -15.1 119.9 37.2
vertex -13.1 122 37.6
endloop
endfacet
facet normal 0.87 -0.49 -0.083
outer loop
vertex -0.6 -122.1 35.7
vertex 1.9 -118.7 42
vertex 0.1 -121.7 40.7
endloop
endfacet
facet normal 0.8 -0.25 -0.54
outer loop
vertex 0.1 -121.7 40.7
vertex 1.9 -118.7 42
vertex 0.8 -121.4 41.6
endloop
endfacet
facet normal -0.48 -0.87 -0.14
outer loop
vertex 5.4 -120.8 43
vertex 1.9 -118.7 42
vertex 10.4 -122.4 35.5
endloop
endfacet
facet normal 0.83 0.54 -0.12
outer loop
vertex 0.2 121.6 41
vertex 2.4 118.6 42.8
vertex -0.4 122.2 39.5
endloop
endfacet
facet normal 0.64 0.73 0.26
outer loop
vertex -0.4 122.2 39.5
vertex 2.4 118.6 42.8
vertex -0.6 122.9 38
endloop
endfacet
facet normal 0.3 0.8 0.53
outer loop
vertex -0.6 122.9 38
vertex 2.4 118.6 42.8
vertex 6.9 123.6 32.7
endloop
endfacet
facet normal 0.75 -0.39 -0.53
outer loop
vertex 27.3 -127.4 27.1
vertex 23.1 -128.1 21.7
vertex 31.2 -123.4 29.7
endloop
endfacet
facet normal 0.74 -0.18 -0.65
outer loop
vertex 21.9 78.7 1.4
vertex 33.3 70.4 16.7
vertex 20.5 77.3 0.2
endloop
endfacet
facet normal -0.96 -0.071 -0.25
outer loop
vertex 30 -118.5 40.7
vertex 27.6 -114.8 48.8
vertex 27.8 -113.6 47.7
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 27.6 -114.8 48.8
vertex 30 -118.5 40.7
vertex 22.7 -108.1 65.7
endloop
endfacet
facet normal -0.97 -0.098 -0.24
outer loop
vertex 30 -118.5 40.7
vertex 27.8 -113.6 47.7
vertex 30 -70.6 20.8
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 30 -70.6 20.8
vertex 27.8 -113.6 47.7
vertex 27.8 -70.3 29.6
endloop
endfacet
facet normal -0.96 -0.11 -0.24
outer loop
vertex 30 -70.6 20.8
vertex 27.8 -70.3 29.6
vertex 27.7 -68.4 29.1
endloop
endfacet
facet normal -0.97 -0.11 -0.24
outer loop
vertex 30 -70.6 20.8
vertex 27.7 -68.4 29.1
vertex 27.6 -67.5 29.1
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 27.6 -114.8 48.8
vertex 22.7 -108.1 65.7
vertex 27.6 -67.5 29.1
endloop
endfacet
facet normal -0.97 -0.1 -0.24
outer loop
vertex 27.6 -67.5 29.1
vertex 22.7 -108.1 65.7
vertex 22.7 -60.3 45.8
endloop
endfacet
facet normal -0.96 -0.071 -0.25
outer loop
vertex 30 -70.6 20.8
vertex 27.6 -67.5 29.1
vertex 22.7 -60.3 45.8
endloop
endfacet
facet normal -0.26 0.37 0.89
outer loop
vertex 22.7 -108.1 65.7
vertex 27.5 -59.8 47
vertex 22.7 -60.3 45.8
endloop
endfacet
facet normal -0.26 0.37 0.89
outer loop
vertex 22.7 -108.1 65.7
vertex 27.5 -107.6 66.9
vertex 27.5 -59.8 47
endloop
endfacet
facet normal -0.26 -0.37 0.89
outer loop
vertex 27.5 59.8 47
vertex 22.7 108.1 65.7
vertex 22.7 60.3 45.8
endloop
endfacet
facet normal -0.26 -0.37 0.89
outer loop
vertex 27.5 59.8 47
vertex 27.5 107.6 66.9
vertex 22.7 108.1 65.7
endloop
endfacet
facet normal -0.91 0.13 -0.39
outer loop
vertex 27.7 68.1 29.1
vertex 27.8 70.3 29.6
vertex 33.3 70.4 16.7
endloop
endfacet
facet normal -0.79 -0.43 -0.44
outer loop
vertex 22.7 60.3 45.8
vertex 27.7 68.1 29.1
vertex 33.3 70.4 16.7
endloop
endfacet
facet normal -0.97 0.1 -0.24
outer loop
vertex 27.7 68.1 29.1
vertex 22.7 60.3 45.8
vertex 22.7 108.1 65.7
endloop
endfacet
facet normal -0.9 0.2 -0.38
outer loop
vertex 33.3 70.4 16.7
vertex 27.8 70.3 29.6
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal -0.97 0.099 -0.24
outer loop
vertex 27.7 68.1 29.1
vertex 22.7 108.1 65.7
vertex 27.6 114.8 48.8
endloop
endfacet
facet normal -0.6 0.79 0.14
outer loop
vertex 27.6 114.8 48.8
vertex 22.7 108.1 65.7
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal 0.69 -0.73 0.022
outer loop
vertex 32.1 -69 19.8
vertex 23 -78.2 0.6
vertex 27.3 -74 4.9
endloop
endfacet
facet normal 0.95 0.12 0.28
outer loop
vertex 27.5 -107.6 66.9
vertex 27.6 -59.9 46.7
vertex 27.5 -59.8 47
endloop
endfacet
facet normal 0.96 0.1 0.25
outer loop
vertex 27.5 -107.6 66.9
vertex 27.6 -107.8 66.6
vertex 27.6 -59.9 46.7
endloop
endfacet
facet normal 0.95 -0.12 0.28
outer loop
vertex 27.6 59.9 46.7
vertex 27.5 107.6 66.9
vertex 27.5 59.8 47
endloop
endfacet
facet normal 0.96 -0.1 0.25
outer loop
vertex 27.6 59.9 46.7
vertex 27.6 107.8 66.6
vertex 27.5 107.6 66.9
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.8 48.8
vertex 27.6 -67.5 29.1
vertex 27.6 -68 29.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.8 48.8
vertex 27.6 -68 29.1
vertex 27.6 -114.5 48.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.5 48.4
vertex 27.6 -68 29.1
vertex 27.6 -70.3 29.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -114.5 48.4
vertex 27.6 -70.3 29.6
vertex 27.6 -112.6 47.1
endloop
endfacet
facet normal 0.83 -0.44 -0.33
outer loop
vertex 27.6 -114.5 48.4
vertex 27.8 -113.6 47.7
vertex 27.6 -114.8 48.8
endloop
endfacet
facet normal -0.33 -0.53 -0.78
outer loop
vertex 27.6 -114.5 48.4
vertex 27.6 -112.6 47.1
vertex 27.8 -113.6 47.7
endloop
endfacet
facet normal 0 -0.38 -0.92
outer loop
vertex 27.6 -112.6 47.1
vertex 27.6 -70.3 29.6
vertex 27.8 -70.3 29.6
endloop
endfacet
facet normal 0.64 -0.3 -0.71
outer loop
vertex 27.6 -112.6 47.1
vertex 27.8 -70.3 29.6
vertex 27.8 -113.6 47.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -85.4 120.3
vertex 27.6 -37.6 100.5
vertex 27.6 -59.9 46.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -85.4 120.3
vertex 27.6 -59.9 46.7
vertex 27.6 -107.8 66.6
endloop
endfacet
facet normal -0.46 0.53 0.71
outer loop
vertex 27.6 -84.2 123.3
vertex 28.1 -84.3 123.7
vertex 29.6 -82.6 123.4
endloop
endfacet
facet normal 0.3 -0.1 0.95
outer loop
vertex 28.1 -84.3 123.7
vertex 31.6 -87 122.3
vertex 29.6 -82.6 123.4
endloop
endfacet
facet normal -0.2 -0.64 0.74
outer loop
vertex 28.1 -84.3 123.7
vertex 28.1 -89 119.6
vertex 31.6 -87 122.3
endloop
endfacet
facet normal 0 -0.8 0.6
outer loop
vertex 28.1 -89 119.6
vertex 31.6 -89 119.6
vertex 31.6 -87 122.3
endloop
endfacet
facet normal -0.57 0.74 -0.37
outer loop
vertex 27.6 -84.3 123.1
vertex 27.6 -84.2 123.3
vertex 29.6 -82.6 123.4
endloop
endfacet
facet normal -0.39 0.3 0.87
outer loop
vertex 27.6 -84.3 123.1
vertex 29.6 -82.6 123.4
vertex 27.6 -68.5 117.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -84.3 123.1
vertex 27.6 -68.5 117.6
vertex 27.6 -36.4 103.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.4 103.2
vertex 27.6 -68.5 117.6
vertex 27.6 -36.1 104.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.2
vertex 27.6 -68.5 117.6
vertex 27.6 -36 119.3
endloop
endfacet
facet normal -0.74 0.035 -0.67
outer loop
vertex 27.6 -36 119.3
vertex 27.6 -68.5 117.6
vertex 16 -33.5 132.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.2
vertex 27.6 -36 119.3
vertex 27.6 -35.9 118.5
endloop
endfacet
facet normal -0.49 -0.47 0.74
outer loop
vertex 16 -33.5 132.3
vertex 27.6 -68.5 117.6
vertex 27.6 -35.9 138.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.2
vertex 27.6 -35.9 118.5
vertex 27.6 -35 117.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -35.9 138.4
vertex 27.6 -68.5 117.6
vertex 27.6 -35 139.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.2
vertex 27.6 -35 117.2
vertex 27.6 -33.5 116.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -36.1 104.2
vertex 27.6 -33.5 116.5
vertex 27.6 -33.3 103
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -33.5 116.5
vertex 27.6 -33.1 116.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -33.1 116.4
vertex 27.6 -32.9 116.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -32.9 116.4
vertex 27.6 -31.7 116.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -31.7 116.7
vertex 27.6 -30.5 117.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -30.5 117.8
vertex 27.6 -30 119.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -30 137.5
vertex 27.6 -30.5 139.1
vertex 27.6 -20.7 110.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -30 119.3
vertex 27.6 -30 137.5
vertex 27.6 -20.7 110.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.3 103
vertex 27.6 -30 119.3
vertex 27.6 -20.7 110.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -34.7 99.5
vertex 27.6 -33.3 103
vertex 27.6 -20.7 110.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -20.7 110.3
vertex 27.6 -30.5 139.1
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -30.5 139.1
vertex 27.6 -31.7 140.2
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -31.7 140.2
vertex 27.6 -32.9 140.4
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -32.9 140.4
vertex 27.6 -33.1 140.4
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.1 140.4
vertex 27.6 -33.5 140.4
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -33.5 140.4
vertex 27.6 -35 139.7
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -35 139.7
vertex 27.6 -68.5 117.6
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 -34.7 99.5
vertex 27.6 -20.7 110.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -20.7 110.3
vertex 27.6 -20.7 163.4
vertex 27.6 -15.4 114.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 -20.7 163.4
vertex 27.6 -11.1 172.7
endloop
endfacet
facet normal -1 0.083 -0.0061
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 -11.1 172.7
vertex 29.9 16.3 171.1
endloop
endfacet
facet normal -1 0.082 -0.027
outer loop
vertex 29.9 16.3 171.1
vertex 27.6 -11.1 172.7
vertex 29.7 24.9 204
endloop
endfacet
facet normal -0.98 -0.14 0.12
outer loop
vertex 27.6 -15.4 114.4
vertex 29.9 16.3 171.1
vertex 27.6 26.7 164.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 26.7 164.7
vertex 27.6 30 119.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30 119.3
vertex 27.6 26.7 164.7
vertex 27.6 30 137.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 30 119.3
vertex 27.6 30.1 118.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30 137.5
vertex 27.6 26.7 164.7
vertex 27.6 30.1 138.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30.1 138.4
vertex 27.6 26.7 164.7
vertex 27.6 30.7 163.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 30.1 118.5
vertex 27.6 31 117.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 30.1 138.4
vertex 27.6 30.7 163.6
vertex 27.6 31 139.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 31 117.2
vertex 27.6 32.5 116.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 31 139.7
vertex 27.6 30.7 163.6
vertex 27.6 32.5 140.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 32.5 116.5
vertex 27.6 32.9 116.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 32.5 140.4
vertex 27.6 30.7 163.6
vertex 27.6 32.9 140.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 32.9 116.4
vertex 27.6 33.1 116.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 32.9 140.4
vertex 27.6 30.7 163.6
vertex 27.6 33.1 140.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 33.1 140.4
vertex 27.6 30.7 163.6
vertex 27.6 34.3 140.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 34.3 140.2
vertex 27.6 30.7 163.6
vertex 27.6 34.8 163.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 33.1 116.4
vertex 27.6 34.3 116.7
vertex 27.6 35 114.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 33.1 116.4
vertex 27.6 35 114.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35 114.4
vertex 27.6 34.3 116.7
vertex 27.6 35.5 117.8
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 34.3 140.2
vertex 27.6 34.8 163.4
vertex 27.6 35.5 139.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35 114.4
vertex 27.6 35.5 117.8
vertex 27.6 35.8 115.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.8 115.3
vertex 27.6 35.5 117.8
vertex 27.6 36 119.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.5 139.1
vertex 27.6 34.8 163.4
vertex 27.6 36 137.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36.4 103.2
vertex 27.6 36.4 103.4
vertex 27.6 37.6 104.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36 137.5
vertex 27.6 34.8 163.4
vertex 27.6 38.9 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36 119.3
vertex 27.6 36 137.5
vertex 27.6 38.9 164.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 35.8 115.3
vertex 27.6 36 119.3
vertex 27.6 38.9 164.1
endloop
endfacet
facet normal -0.43 0.69 -0.59
outer loop
vertex 27.6 36.4 103.2
vertex 27.6 37.6 104.6
vertex 29.6 39.8 105.7
endloop
endfacet
facet normal -0.92 0.4 -0.025
outer loop
vertex 27.6 35.8 115.3
vertex 27.6 38.9 164.1
vertex 29.6 39.8 105.7
endloop
endfacet
facet normal -0.92 0.38 -0.026
outer loop
vertex 29.6 39.8 105.7
vertex 27.6 38.9 164.1
vertex 30.1 45.1 165.8
endloop
endfacet
facet normal -0.99 -0.1 0.017
outer loop
vertex 29.6 39.8 105.7
vertex 30.1 45.1 165.8
vertex 29.7 53.9 194.7
endloop
endfacet
facet normal -1 -0.042 0.0078
outer loop
vertex 29.6 39.8 105.7
vertex 29.7 53.9 194.7
vertex 27.9 83.5 123.7
endloop
endfacet
facet normal -0.43 -0.36 0.83
outer loop
vertex 27.6 36.4 103.2
vertex 29.6 39.8 105.7
vertex 27.9 83.5 123.7
endloop
endfacet
facet normal -0.91 -0.16 0.39
outer loop
vertex 27.6 36.4 103.2
vertex 27.9 83.5 123.7
vertex 27.6 84.2 123.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 36.4 103.2
vertex 27.6 84.2 123.3
vertex 27.6 84.3 123.1
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 -68.5 117.6
vertex 27.6 -11.1 172.7
vertex 27.6 -20.7 163.4
endloop
endfacet
facet normal -0.011 0.38 0.93
outer loop
vertex 29.6 -82.6 123.4
vertex 31.6 -67.9 117.4
vertex 27.6 -68.5 117.6
endloop
endfacet
facet normal 0 -0.25 -0.97
outer loop
vertex 27.6 -70.3 29.6
vertex 27.7 -68.4 29.1
vertex 27.8 -70.3 29.6
endloop
endfacet
facet normal -0.65 -0.16 -0.74
outer loop
vertex 27.6 -70.3 29.6
vertex 27.6 -68 29.1
vertex 27.7 -68.4 29.1
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 27.6 -68 29.1
vertex 27.6 -67.5 29.1
vertex 27.7 -68.4 29.1
endloop
endfacet
facet normal 0.14 -0.69 0.71
outer loop
vertex 27.6 -68.5 117.6
vertex 31.6 -67.9 117.4
vertex 27.6 -11.1 172.7
endloop
endfacet
facet normal 0 0.61 -0.79
outer loop
vertex 27.6 -34.7 99.5
vertex 27.6 -15.4 114.4
vertex 28.1 -34.7 99.5
endloop
endfacet
facet normal 0.0072 0.61 -0.79
outer loop
vertex 28.1 -34.7 99.5
vertex 27.6 -15.4 114.4
vertex 31.6 -35 99.3
endloop
endfacet
facet normal 0.0057 0.6 -0.8
outer loop
vertex 28.1 -35.1 99.2
vertex 28.1 -34.7 99.5
vertex 31.6 -35 99.3
endloop
endfacet
facet normal -0.92 0.11 -0.39
outer loop
vertex 31.6 -35 99.3
vertex 27.6 -15.4 114.4
vertex 31.6 31.7 118.3
endloop
endfacet
facet normal 0.7 0 -0.72
outer loop
vertex 27.6 -15.4 114.4
vertex 27.6 35 114.4
vertex 31.6 31.7 118.3
endloop
endfacet
facet normal 0.51 -0.58 0.63
outer loop
vertex 27.6 -11.1 172.7
vertex 31.6 -67.9 117.4
vertex 29.7 24.9 204
endloop
endfacet
facet normal -0.25 -0.16 0.96
outer loop
vertex 27.6 38.9 164.1
vertex 27.6 34.8 163.4
vertex 30.1 45.1 165.8
endloop
endfacet
facet normal -0.76 0.032 0.65
outer loop
vertex 27.6 34.8 163.4
vertex 27.6 30.7 163.6
vertex 30.1 45.1 165.8
endloop
endfacet
facet normal -0.89 0.088 0.44
outer loop
vertex 29.9 16.3 171.1
vertex 30.1 45.1 165.8
vertex 27.6 30.7 163.6
endloop
endfacet
facet normal -0.83 0.15 0.54
outer loop
vertex 27.6 30.7 163.6
vertex 27.6 26.7 164.7
vertex 29.9 16.3 171.1
endloop
endfacet
facet normal 0.78 0.46 -0.41
outer loop
vertex 31.6 31.7 118.3
vertex 27.6 35 114.4
vertex 27.6 35.8 115.3
endloop
endfacet
facet normal -0.029 -0.71 0.71
outer loop
vertex 27.6 37.6 104.6
vertex 27.6 36.4 103.4
vertex 30 34.6 101.7
endloop
endfacet
facet normal -0.48 -0.77 -0.42
outer loop
vertex 31.6 31.7 118.3
vertex 27.6 35.8 115.3
vertex 29.6 39.8 105.7
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 59.9 46.7
vertex 27.6 37.6 100.5
vertex 27.6 85.4 120.3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 59.9 46.7
vertex 27.6 85.4 120.3
vertex 27.6 107.8 66.6
endloop
endfacet
facet normal 0.21 -0.59 0.78
outer loop
vertex 30 34.6 101.7
vertex 29.6 39.8 105.7
vertex 27.6 37.6 104.6
endloop
endfacet
facet normal -0.65 0.69 0.31
outer loop
vertex 29.7 53.9 194.7
vertex 30.9 86.2 124
vertex 27.9 83.5 123.7
endloop
endfacet
facet normal -0.97 -0.093 0.22
outer loop
vertex 27.7 68.1 29.1
vertex 27.6 114.8 48.8
vertex 27.6 70.3 29.6
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 70.3 29.6
vertex 27.6 114.8 48.8
vertex 27.6 114.5 48.4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 27.6 70.3 29.6
vertex 27.6 114.5 48.4
vertex 27.6 112.6 47.1
endloop
endfacet
facet normal 0 0.22 -0.98
outer loop
vertex 27.7 68.1 29.1
vertex 27.6 70.3 29.6
vertex 27.8 70.3 29.6
endloop
endfacet
facet normal 0 0.38 -0.92
outer loop
vertex 27.8 70.3 29.6
vertex 27.6 70.3 29.6
vertex 27.6 112.6 47.1
endloop
endfacet
facet normal -0.75 0.25 -0.61
outer loop
vertex 27.8 70.3 29.6
vertex 27.6 112.6 47.1
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal -0.8 0.34 -0.49
outer loop
vertex 27.6 112.6 47.1
vertex 27.6 114.5 48.4
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal -0.81 0.47 -0.35
outer loop
vertex 27.6 114.5 48.4
vertex 27.6 114.8 48.8
vertex 32.6 119.5 43.7
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.1 -84.3 123.7
vertex 28.1 -86.7 125.2
vertex 28.1 -89 119.6
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 28.1 -35.6 97.5
vertex 28.1 -34.7 99.5
vertex 28.1 -35.1 99.2
endloop
endfacet
facet normal -0.019 0.96 -0.28
outer loop
vertex 28.1 -35.6 97.5
vertex 28.1 -35.1 99.2
vertex 31.6 -35 99.3
endloop
endfacet
facet normal 0.3 -0.37 -0.88
outer loop
vertex 30 -118.5 40.7
vertex 30 -70.6 20.8
vertex 31 -118.4 41
endloop
endfacet
facet normal -0.14 -0.39 -0.91
outer loop
vertex 31 -118.4 41
vertex 30 -70.6 20.8
vertex 32.1 -69 19.8
endloop
endfacet
facet normal 0.24 -0.39 -0.89
outer loop
vertex 32.1 -69 19.8
vertex 34.9 -120.8 43.1
vertex 31 -118.4 41
endloop
endfacet
facet normal 0.27 -0.35 -0.9
outer loop
vertex 34.9 -120.8 43.1
vertex 31 -121.2 42.1
vertex 31 -118.4 41
endloop
endfacet
facet normal 0.5 -0.33 -0.8
outer loop
vertex 34.9 -120.8 43.1
vertex 32.1 -69 19.8
vertex 34.9 -67.4 20.9
endloop
endfacet
facet normal 1 0.0059 0.015
outer loop
vertex 31 -121.2 42.1
vertex 31.2 -123.4 29.7
vertex 31 -118.4 41
endloop
endfacet
facet normal 0.82 0.57 0
outer loop
vertex 31.6 -116.1 54
vertex 31.6 -116.1 54.2
vertex 34.9 -120.8 43.1
endloop
endfacet
facet normal 0.96 0.1 0.25
outer loop
vertex 34.9 -120.8 43.1
vertex 34.9 -67.4 20.9
vertex 31.6 -116.1 54
endloop
endfacet
facet normal 0.96 0.1 0.24
outer loop
vertex 34.9 -67.4 20.9
vertex 31.6 -62.8 32
vertex 31.6 -116.1 54
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54
vertex 31.6 -89 119.6
vertex 31.6 -116.1 54.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54
vertex 31.6 -87 122.3
vertex 31.6 -89 119.6
endloop
endfacet
facet normal 0.88 0.45 -0.19
outer loop
vertex 31.6 -116.1 54
vertex 29.6 -82.6 123.4
vertex 31.6 -87 122.3
endloop
endfacet
facet normal 0.99 -0.1 0.078
outer loop
vertex 31.6 -116.1 54
vertex 31.6 -67.9 117.4
vertex 29.6 -82.6 123.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -116.1 54
vertex 31.6 -62.8 32
vertex 31.6 -67.9 117.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -62.8 32
vertex 31.6 -35 99.3
vertex 31.6 -67.9 117.4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 31.6 -35 99.3
vertex 31.6 31.7 118.3
vertex 31.6 -67.9 117.4
endloop
endfacet
facet normal 1 -0.00029 0.032
outer loop
vertex 31.6 31.7 118.3
vertex 29.9 16.3 171.1
vertex 31.6 -67.9 117.4
endloop
endfacet
facet normal 1 0.02 0.00096
outer loop
vertex 29.9 16.3 171.1
vertex 29.7 24.9 204
vertex 31.6 -67.9 117.4
endloop
endfacet
facet normal 1 -0.0011 0.032
outer loop
vertex 31.6 31.7 118.3
vertex 30.1 45.1 165.8
vertex 29.9 16.3 171.1
endloop
endfacet
facet normal 0.98 0.2 -0.026
outer loop
vertex 31.6 31.7 118.3
vertex 29.6 39.8 105.7
vertex 30.1 45.1 165.8
endloop
endfacet
facet normal 0.99 0.1 -0.017
outer loop
vertex 29.6 39.8 105.7
vertex 29.7 53.9 194.7
vertex 30.1 45.1 165.8
endloop
endfacet
facet normal 1 -0.085 0.012
outer loop
vertex 29.6 39.8 105.7
vertex 33.3 70.4 16.7
vertex 29.7 53.9 194.7
endloop
endfacet
facet normal 1 0.035 0.054
outer loop
vertex 30 34.6 101.7
vertex 33.3 70.4 16.7
vertex 29.6 39.8 105.7
endloop
endfacet
facet normal 1 0.0089 0.021
outer loop
vertex 33.3 70.4 16.7
vertex 30.9 86.2 124
vertex 29.7 53.9 194.7
endloop
endfacet
facet normal 1 0.0021 0.022
outer loop
vertex 33.3 70.4 16.7
vertex 32.6 119.5 43.7
vertex 30.9 86.2 124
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
