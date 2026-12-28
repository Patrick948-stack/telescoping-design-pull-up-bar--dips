> **About this file:** ChatGPT wrote these notes about version 2 after I asked it to research the faults. I kept them as a record. I haven't checked every claim or link, and version 4 doesn't use most of the suggestions.

# Folding pull-up and dip station — engineering research

## 1. Verdict

**A 55 cm folded station is geometrically plausible, but I would recommend developing a 75 cm version first.** Your existing CAD concept has a reasonable folding architecture, particularly the two A-frames connected by a folding pull-up bar. The biggest challenges are the number of telescoping interfaces, reliable automatic locking, lateral stability and the strength of the aluminum around the joints. I would retain the A-frame architecture, introduce automatic mechanical locks inspired by telescoping ladders, use permanently attached foot restraints, and redesign the knee connections around mechanically fastened collars. The closest commercial benchmark I found, the BULLBAR 2.0 EXT, folds to 114 cm, weighs approximately 26 kg and carries a manufacturer-stated static rating of 400 lb. Its manufacturer excludes muscle-ups and kipping. Achieving your smaller package while accommodating those exercises remains an unverified engineering challenge. [BULLBAR specifications](https://bullbarfit.com/products/bullbar-2-0-portable-pull-up-bar)

Nothing in this assessment establishes that the proposed structure is safe for human use.

---

## 2. Recommended solutions and real-world products

The following are actual products and mechanisms worth investigating for your design. Prices are observed listings in USD, excluding applicable taxes. Component ratings refer to their original applications.

| Problem | Recommended solution | Real product or mechanism | Published rating | Price |
|---|---|---|---|---:|
| 1. Telescoping locks | Captive automatic through-pins with visible engagement indicators | [KIPP K0642.14408050](https://www.kippusa.com/en-us/products/METRIC/Spring-plungers-indexing-plungers-ball-lock-pins-cam-action-indexing-plungers/Ball-lock-pins-Threaded-lock-pins/Ball-lock-pins-with-aluminum-L-grip/Ball-lock-pin-with-L-grip-stainless-steel/p/K0642.14408050), Ø8 × 50 mm | 63.8 kN theoretical double-shear breaking load | $47.58 |
| 2. Knees and hubs | Custom automatic locking hinge with retained pivot | [Werner ALMP-16IAA](https://cms.wernerco.com/us/products/ladders/multi-ladders/ALMPSeries/ALMP-16IAA), [US4566150](https://patents.google.com/patent/US4566150) | 375 lb complete ladder. Individual hinge rating unavailable | Custom |
| 3. Foot spreading | Permanently captured webbing through enclosed foot slots | [MSA Workman 10105612](https://my.msasafety.com/Fall-Protection/Confined-Space-Products/Workman%C2%AE-Tripods/pn/10105612?locale=en) | Individual strap rating unavailable | Quote |
| 4. Dip-bar retention | Self-latching rotary catch with secondary engagement | [Southco R4-50-42-101-10](https://media.southco.com/media/static/Literature/R4r.en.pdf), M6 mounting, striker R4-90-441-10 | Gym-equipment working load unverified | [$37.28](https://shop.southco.com/en_us/latches/push-to-close-latches/remote-actuated/r4-rotary-latches) per latch |
| 5. Pinching and uncontrolled folding | Guarded joints and controlled descent | [ACE HBD-15-50](https://www.acecontrols.com/us/products/motion-control/hydraulic-dampers/hbd-15-to-hbd-40/hbd-15/hbd-15-50.html), 50 mm stroke | Approximately 36–800 N adjustable compression damping | $198.04 |
| 6. Weld weakening | Mechanically attached reinforced collars | [Eurocode 9, Table 3.2b](https://www.phd.eng.br/wp-content/uploads/2014/11/en.1999.1.1.2007.pdf#page=37) | 6061-T6 extrusion, 240 MPa parent material and 115 MPa heat-affected zone under stated conditions | Custom |
| 7. Tipping | Wider deployable base and positive lateral bracing | [Gravity Fitness Portable Rack](https://www.gravityfitness.co.uk/products/gravity-fitness-portable-bodyweight-pull-up-rack) | Manufacturer states up to 200 kg with additional support bars | Configuration dependent |
| 8. Packed length | Reduced-stage telescoping A-frame | [BULLBAR 2.0 EXT](https://bullbarfit.com/products/bullbar-2-0-portable-pull-up-bar) | 400 lb static, 45-inch folded length | $474 observed |

**Important distinction:** The KIPP pin figure is a theoretical breaking load. It cannot be treated as an allowable working load or as evidence that the surrounding aluminum tube can sustain an equivalent force.

---

# 3. Detailed engineering recommendations

## Problem 1 — Leg locks that cannot half-engage

### Best precedent — telescoping ladders

The most useful reference I found for your project is [Telesteps patent US8104580B2](https://patents.google.com/patent/US8104580B2/en).

It addresses several of your problems simultaneously.

- Spring-loaded locking pins.
- Locking cartridges housed inside the ladder rungs.
- Mechanical red and green indicators.
- Coordinated release of multiple telescoping sections.
- Dampers that control collapse.

The indicator is mechanically connected to the locking pin, allowing the user to see its actual position.

The publicly available [EN 131-6:2015 ladder standard](https://cdn.standards.iteh.ai/samples/33370/8e1d8f9ee0b54549baa12fe47fba7f2d/SIST-EN-131-6-2015.pdf#page=9) also specifies individual locking mechanisms for the two sides of each rung section and visible indication of locking.

### How I would adapt this to your station

Replace the individual exposed spring buttons with a **locking cartridge at the mouth of each outer tube**.

Conceptual arrangement:

```text
              Inner square tube
                 │       │
                 │       │
           ┌─────┴───────┴─────┐
           │   Locking collar  │
 Spring →  │═══●═══════════●═══│
           │   Indicator       │
           └─────┬───────┬─────┘
                 │       │
              Outer tube
```

The collar provides space for the spring, locking mechanism, indicator and release control without interfering with the nested section.

I would investigate a design in which full extension automatically engages the lock, and the indicator cannot display green until the pin reaches its required engagement depth.

### Lock comparison

| Lock type | Automatic engagement | Setup speed | Suitability |
|---|---|---|---|
| Spring plunger | Yes | Excellent | Requires verified structural engagement |
| Ball-lock through-pin | Manual insertion | Moderate | Excellent prototype candidate |
| Cam lever | Manual | Fast | Secondary clamping and removal of play |
| Twist lock | Manual | Moderate | Poor fit for your square tubes |
| Automatic ladder-style cartridge | Yes | Excellent | **Best development direction** |

These suitability judgments are my engineering assessment.

### A real pin worth examining

[KIPP K0642.14408050](https://www.kippusa.com/en-us/products/METRIC/Spring-plungers-indexing-plungers-ball-lock-pins-cam-action-indexing-plungers/Ball-lock-pins-Threaded-lock-pins/Ball-lock-pins-with-aluminum-L-grip/Ball-lock-pin-with-L-grip-stainless-steel/p/K0642.14408050)

- Diameter of 8 mm.
- Grip length of 50 mm.
- Stainless steel 1.4542.
- Push-button release.
- Provision for a retaining cable.
- Theoretical double-shear breaking load of 63.8 kN.
- Listed price of $47.58.

The 50 mm grip is an example. Your actual tube dimensions determine the required grip length.

### Why the tube may fail before the pin

An illustrative calculation using your maximum assumed 4 kN leg force, an 8 mm pin and hypothetical 2 mm tube walls.

Average double-shear stress in the pin:

\[
\tau=\frac{F}{2(\pi d^2/4)}
\]

\[
\tau=\frac{4000}{2(\pi \times 8^2/4)}
=39.8\text{ MPa}
\]

Average projected bearing stress across two aluminum walls, assuming equal load sharing:

\[
\sigma_b=\frac{F}{2td}
\]

\[
\sigma_b=\frac{4000}{2(2)(8)}
=125\text{ MPa}
\]

The nominal bearing stress is already substantial. Hole elongation, local bending, unequal loading, edge tear-out and fatigue all need separate checks.

The 2 mm thickness is an illustrative assumption. The calculation does not validate a particular tube or pin.

### Can one action unlock several joints?

Yes. Telesteps demonstrates that coordinated release is mechanically possible.

For your station, I would explore one guarded release per leg, with sequential retraction and controlled descent. A single exposed release controlling all four legs creates an unnecessary common failure mode.

**Runner-up:** Tethered ball-lock pins at every telescoping interface. Easier to prototype and inspect, although slower to deploy.

---

## Problem 2 — Knee and hub hinges

### Best precedent — articulated multiposition ladders

[US4566150](https://patents.google.com/patent/US4566150) describes a hinge containing rotating plates, a central pivot, spring-loaded locking pins and a mechanism that allows the pins to re-engage when the plates reach the next aligned position.

This is closely related to what your folding knees need.

The [Werner ALMP-16IAA](https://cms.wernerco.com/us/products/ladders/multi-ladders/ALMPSeries/ALMP-16IAA) is a commercial example of a multiposition ladder with a 375 lb complete-product duty rating.

### Proposed knee arrangement

```text
         Upper leg
            │
       ┌────┴────┐
       │    ●    │  Main retained pivot
       │         │
       │    ●    │  Independent locking pin
       └────┬────┘
            │
         Lower leg
```

I would retain four separate functions in the knee.

1. A pivot that permits rotation.
2. A structural stop that establishes the deployed position.
3. A positive mechanical lock that prevents folding.
4. A captive retention system that prevents the pivot from migrating out.

The same principle applies to the orange hubs at the top of your CAD model.

### Pivot retention comparison

| Method | Advantages | Concern |
|---|---|---|
| Shoulder bolt and prevailing-torque locknut | Serviceable, defined bearing surface | Requires retention and wear inspection |
| Clevis pin and retaining clip | Simple, inexpensive | Exposed clip can snag or disappear |
| Permanently riveted pivot | Captive and compact | Difficult to service |
| Flanged pivot with bushings and retained end | Replaceable wear surfaces | More custom manufacturing |

**My recommendation:** A retained shoulder-type pivot with replaceable bushings and an independent locking mechanism.

### Can you buy a hinge rated for 3,650 N?

I could not verify a commercially available ladder hinge with a standalone published rating matching your particular loading arrangement.

The hinge also needs a moment rating. For example, if the stated 3,650 N force acts with an assumed 30 mm eccentricity:

\[
M=Fe
\]

\[
M=3650(0.030)=109.5\text{ N·m}
\]

Changing the offset changes the hinge demand substantially.

A custom hinge is likely justified here.

**Runner-up:** A locking sleeve that slides over a straightened knee. This could be mechanically simple, but requires another sliding component and careful control of accidental retraction.

---

## Problem 3 — Feet spreading

Your orange foot straps are a good starting concept. Their attachment method needs to change.

### Best precedent — rescue tripods

The [MSA Workman Tripod instruction manual, page 21](https://s7d9.scene7.com/is/content/minesafetyappliances/10103973%20Workman%20Tripod%20Instruction%20Manual%20-%20EN#page=21) shows the restraint strap passing through the tripod feet and being tightened using a buckle.

The [FallTech 7510](https://www.falltech.com/product/7510/) includes a leg safety chain.

The [Reliance 1820001-1 tripod](https://relsafe.com/Products/DownloadProductDocument/1145?documentType=SpecSheet#page=2) uses telescoping aluminum legs and locking detents.

### My recommendation for your CAD

Replace the open strap posts with enclosed, radiused slots integrated into the feet.

```text
Current concept           Proposed concept

      │                         │
      │                         │
      ●── strap             ┌───┴───┐
                            │ [===] │
                            └───┬───┘
                                │
                         Captured strap
```

Use permanently attached, fixed-length webbing assemblies with verified sewn terminations. The straps can remain connected while the frame folds.

### Preliminary spreading-force calculation

Assume the 2.1 m dimension is the span of each A-frame, the bar is 2.2 m high, and the 3,830 N vertical load is distributed equally among four feet.

Half-span:

\[
a=\frac{2.1}{2}=1.05\text{ m}
\]

Vertical reaction per foot:

\[
V=\frac{3830}{4}=957.5\text{ N}
\]

Horizontal spreading force per foot in an idealized pin-jointed A-frame:

\[
H=V\frac{a}{h}
\]

\[
H=957.5\frac{1.05}{2.2}
=457\text{ N}
\]

A direct tie across that A-frame would experience approximately 457 N under these assumptions.

This excludes asymmetric loading, slack take-up, dynamic effects, lateral exercise forces and connection deformation.

### Commercial strap benchmark

[US Cargo Control 1615FE-BLK](https://www.fastenersplus.com/products/1-x-15-black-endless-ratchet-strap)

- Width of 1 inch.
- Length of 15 feet.
- Endless configuration.
- Published cargo working load limit of 500 lb, approximately 2.22 kN.
- Listed price of $6.99.

This provides a useful webbing-capacity and price benchmark. Its cargo rating does not establish suitability for supporting a human exercise structure.

I would specify a custom restraint assembly through a webbing manufacturer once the maximum tie forces have been established.

**Runner-up:** Captive rated chain with closed connections. It offers good visual inspectability, although it adds noise, weight and potential floor damage.

---

## Problem 4 — Dip bars that lift off

Your dip bars currently appear to rest on four projecting support arms. I would change the interfaces so that each attachment automatically captures the bar as it seats.

### Best precedent — rotary slam latches

The [Southco R4 rotary latch family](https://media.southco.com/media/static/Literature/R4r.en.pdf) is particularly interesting.

These mechanisms operate similarly to a vehicle door latch. A striker enters the latch, rotates the catch and becomes mechanically captured.

A candidate for investigation is:

| Specification | Value |
|---|---|
| Latch | R4-50-42-101-10 |
| Striker | R4-90-441-10 |
| Type | Heavy-duty, two-stage |
| Mounting | M6 |
| Material | Zinc-plated steel |
| Listed latch price | [$37.28](https://shop.southco.com/en_us/latches/push-to-close-latches/remote-actuated/r4-rotary-latches) |
| Verified exercise-equipment rating | Unavailable |

### Proposed arrangement

```text
          Dip handle
       ═══════════════
             │
          Striker
             ▼
        ┌────●────┐
        │ Rotary  │
        │  catch  │
        └─────────┘
        Structural
          saddle
```

The structural saddle should carry the downward exercise load. The latch provides capture against lift-off, with the side restraints handling horizontal movement.

This separation allows each component to be evaluated against its actual load direction.

### Gym-equipment precedent

The [Rogue Monster Matador installation instructions](https://assets.roguefitness.com/instructions/IS0141/IS0141_CUST_INSTR_V1#page=2) show a channel-shaped mounting bracket that fits around a rack upright and is secured with a detent pin.

That approach is simpler and particularly attractive for an initial prototype.

### Your dip loading

If a 1,700 N vertical load is centered between two supports:

\[
R_1=R_2=\frac{1700}{2}=850\text{ N}
\]

A user moving toward one end can substantially increase the reaction at that support. The stated 200 N sideways force also produces a moment determined by the handle and bracket geometry.

The required latch retention force cannot be established from the downward load alone.

**Runner-up:** A captive transverse detent pin through a U-shaped saddle. This is my preferred first prototype because engagement is easy to inspect.

---

## Problem 5 — Pinched fingers and uncontrolled collapse

### Applicable clearance guidance

The most relevant source here is [ISO 20957-1:2024, Section 5.3.4](https://standards.iteh.ai/catalog/standards/cen/8509fb0f-31bf-4941-85d6-265052f62155/en-iso-20957-1-2024), covering stationary training equipment.

Its requirements include the following conditions.

| Situation | Clearance guidance |
|---|---:|
| General accessible squeeze and shear areas | 60 mm minimum or guarding |
| Only fingers exposed to risk | 25 mm minimum |
| Certain constant gaps | Greater than 25 mm or less than 9.5 mm |
| Certain adjacent rotating members | Angle remains at least 50° |

The standard includes additional qualifications and exceptions. A telescoping gap that closes from a large opening to zero cannot automatically use the constant-gap exception.

The standard also addresses folding arrangements where inadvertent motion is prevented, hazards remain visible and the user can stop movement.

### What other products do

| Product | Mechanism worth adapting |
|---|---|
| [Telesteps ladders](https://telesteps.se/wp-content/uploads/2020/06/100-1563-01EN-Maintenance-Program-EN-Ver.2020.1.pdf) | Controlled closing and brake mechanisms |
| [Pop-up canopy US6575656](https://patents.google.com/patent/US6575656B2/en) | Accessible pull-pin mechanism |
| [Folding stroller GB2506250A](https://patents.google.com/patent/GB2506250A/en) | Secondary lock against accidental folding |

### Gas springs versus dampers

| Mechanism | Primary function | Suitability |
|---|---|---|
| Gas spring | Assists lifting | Worth investigating at the hubs |
| Hydraulic damper | Limits movement speed | Strong candidate for controlling collapse |
| Friction hinge | Resists rotation | Potential secondary control |
| Central push mechanism | Coordinates deployment | Promising after the individual locks work |

### Real damper candidate

[ACE Controls HBD-15-50](https://www.acecontrols.com/us/products/motion-control/hydraulic-dampers/hbd-15-to-hbd-40/hbd-15/hbd-15-50.html)

- Stroke of approximately 50 mm.
- Adjustable compression damping of approximately 36–800 N.
- Listed at $198.04.
- Manufacturer requires external positive stops before the end of travel.

This is an engineering reference component. Selecting the actual damper requires the joint velocity, lever geometry, moving mass and energy per closing cycle.

For perspective, your estimated 40 kg frame has a gravitational weight of:

\[
W=40(9.81)=392.4\text{ N}
\]

If its center of mass drops by an assumed 0.5 m during folding, the released potential energy is:

\[
E=mgh=40(9.81)(0.5)=196.2\text{ J}
\]

That energy must be controlled through the deployment mechanism, user input and damping.

**My recommendation:** Begin with guarded sliding collars, dedicated handholds and controlled retraction. Add lifting assistance once the actual operating forces are measured.

**Runner-up:** Gas springs alone. Their stored energy can complicate folding and introduce unexpected opening movement.

---

## Problem 6 — Weld strength and material selection

This is one of the most important findings for your structural analysis.

### Verified 6061-T6 strength values

[Eurocode 9, EN 1999-1-1:2007, Table 3.2b](https://www.phd.eng.br/wp-content/uploads/2014/11/en.1999.1.1.2007.pdf#page=37) gives the following characteristic values for applicable 6061-T6 extruded products under the table's stated thickness and welding conditions.

| Property | Strength |
|---|---:|
| Parent material 0.2% proof strength | 240 MPa |
| Parent material ultimate tensile strength | 260 MPa |
| Heat-affected zone proof strength | 115 MPa |
| Retained proof strength | 47.9% |

Calculation:

\[
\frac{115}{240}\times100=47.9\%
\]

Your original 60% assumption is optimistic relative to this reference.

### Effect on your existing safety factors

If the original factor against yielding was 2.1 using 60% retained strength, and the stress distribution remains unchanged:

\[
FoS_{\text{revised}}
=2.1\frac{0.479}{0.60}
\]

\[
\boxed{FoS_{\text{revised}}\approx1.68}
\]

Your alternative 40% assumption gives:

\[
2.1\frac{0.40}{0.60}=1.40
\]

Both fall below your target of 2.

This is a proportional sensitivity calculation. It does not replace a detailed welded-joint assessment.

### Recommended connection strategy

I would investigate mechanically attached collars surrounding the main tubes.

```text
          Square leg tube
             │     │
        ┌────┤     ├────┐
        │ Reinforced    │
        │    collar     │
        │ ●           ● │
        └────┤     ├────┘
             │     │
```

The collar can provide space for the hinge, locking pin, bushings and local reinforcement.

### Connection comparison

| Connection | Advantages | Main concern |
|---|---|---|
| Bolted reinforced collar | Inspectable and replaceable | Hole bearing and net-section loss |
| Split clamping collar | Avoids welding | Slip and wall crushing |
| Riveted collar | Compact permanent attachment | Fatigue and repair |
| Bonded sleeve | Distributed load transfer | Surface preparation and environmental degradation |
| Welded bracket | Compact geometry | Local strength reduction and distortion |

### Material comparison

My proposed material allocation for further analysis:

| Material | Suggested application |
|---|---|
| 6061-T6 aluminum | Main telescoping tubes |
| 6082-T6 aluminum | Alternative structural extrusions and machined collars |
| 7075-T6 aluminum | Selected machined components after corrosion and fatigue review |
| Steel | Pins, bushings, hinge plates and highly loaded small components |
| Carbon fiber | Later lightweight development after connection problems are solved |

I would investigate a hybrid aluminum-and-steel structure first. Isolate dissimilar materials appropriately and account for wear at sliding interfaces.

[Aluminum Association structural design guidance](https://www.aluminum.org/sites/default/files/2021-09/DesigningAluminumStructuresFAQs20201012_0.pdf) and [Eurocode 9](https://www.phd.eng.br/wp-content/uploads/2014/11/en.1999.1.1.2007.pdf) are relevant starting references.

**Runner-up:** Locally reinforced welded 6061-T6 connections designed using the applicable reduced material properties.

---

## Problem 7 — Tipping and muscle-ups

**This is the problem I would resolve before optimizing the other components.**

Even perfectly functioning locks cannot prevent an entire station from overturning.

### Rechecking your tipping calculation

Using your supplied dimensions:

- User mass of 130 kg.
- Frame mass of 40 kg.
- Bar height of 2.2 m.
- Narrow footprint dimension of 1.1 m.
- Combined center of gravity assumed to project onto the center of the base.
- Static vertical loading.

Total downward force:

\[
W=(130+40)(9.81)=1667.7\text{ N}
\]

Restoring moment about the narrow tipping edge:

\[
M_R=1667.7(0.55)=917.2\text{ N·m}
\]

Horizontal force required to initiate tipping:

\[
F_{\text{tip}}=\frac{917.2}{2.2}
\]

\[
\boxed{F_{\text{tip}}\approx417\text{ N}}
\]

Your estimate of 380 N is reasonably close, considering differences in assumed center-of-gravity position and effective foot contact.

### Effect of increasing the base width

The following are my static calculations using the same centered loading assumptions.

| Base width | Horizontal tipping threshold |
|---:|---:|
| 1.10 m | 417 N |
| 1.30 m | 493 N |
| 1.50 m | 569 N |
| 1.70 m | 644 N |
| 1.90 m | 720 N |
| 2.10 m | 796 N |

```text
Static horizontal tipping threshold

1.10 m   ██████████           417 N
1.30 m   ████████████         493 N
1.50 m   ██████████████       569 N
1.70 m   ████████████████     644 N
1.90 m   ██████████████████   720 N
2.10 m   ████████████████████ 796 N
```

These are theoretical onset-of-tipping values with no safety margin. Actual movement changes the vertical force, center of gravity and effective overturning moment.

### Why muscle-ups require special treatment

The user's mass cannot always be counted as a constant stabilizing weight during a dynamic movement.

For example, with only the 40 kg frame acting as stabilizing weight:

\[
F_{\text{tip}}
=\frac{40(9.81)(0.55)}{2.2}
=98.1\text{ N}
\]

That provides a useful limiting comparison during unloading. It does not represent a measured muscle-up.

### What published research establishes

I found research comparing conventional and kipping pull-ups, including [Alterations in kinematics and muscle activation patterns with the addition of a kipping action](https://pubmed.ncbi.nlm.nih.gov/29768093/).

However, I could not verify a reliable published set of simultaneous front-to-back, lateral and vertical bar reaction forces for your specified 130 kg controlled muscle-up case.

I would avoid assigning a horizontal design load based on an assumed percentage of body weight without experimental evidence.

### Applicable equipment standards

| Standard | Relevance |
|---|---|
| [ISO 20957-1:2024](https://standards.iteh.ai/catalog/standards/cen/8509fb0f-31bf-4941-85d6-265052f62155/en-iso-20957-1-2024) | General stationary training equipment requirements |
| [ISO 20957-2:2024](https://www.iso.org/standard/83392.html) | Strength equipment requirements, subject to confirming applicability to bodyweight-only equipment |
| [ASTM F2276-23](https://store.astm.org/standards/f2276) | General fitness equipment specification |
| [ASTM F2571](https://store.astm.org/f2571-15r20.html) | Fitness equipment evaluation methods |

The [ISO 20957-1 stability test, Section 6.2](https://previewnorm.com/iso/ISO%2020957-1-2024%20PDF.pdf#page=17) describes testing on a nominal 10° incline in the most unfavorable orientation, including a 100 ± 5 kg test person for relevant exercises and assessment of folded storage stability.

That standard test alone would not establish performance for your heavier user and proposed dynamic exercises.

### Recommended stability solution

I would investigate:

- Swing-out lateral outriggers.
- Automatically locking base extensions.
- Positive bracing between the two A-frames.
- Optional engineered anchoring for dynamic exercises.
- A separate stability assessment for controlled muscle-ups.

The [Gravity Fitness portable rack](https://www.gravityfitness.co.uk/products/gravity-fitness-portable-bodyweight-pull-up-rack) provides a useful example of additional support bars improving stability.

**Runner-up:** Removable ballast. Easy to understand mechanically, although inconvenient for a product designed to travel in a gym bag.

---

# 4. Is a 55 cm packed length realistic?

## Existing products compared

| Product | Extended size | Packed length | Weight |
|---|---:|---:|---:|
| Your CAD estimate | 2.2 m bar height | **54.2 cm** | 40 kg |
| [Telesteps Prime Line 72226-541](https://telesteps.se/wp-content/uploads/2019/04/Telesteps-Catalogue-2025.1-EN.pdf#page=23) | 2.6 m ladder | 72 cm | — |
| [Telesteps Prime Line 72230-581](https://telesteps.se/wp-content/uploads/2019/04/Telesteps-Catalogue-2024.1-EN-1.pdf#page=21) | 3.0 m ladder | 76 cm | 10.2 kg |
| [BULLBAR 2.0 EXT](https://bullbarfit.com/products/bullbar-2-0-portable-pull-up-bar) | 2.4 m bar height | 114.3 cm | 25.9 kg |
| [Reliance 1820001-1](https://relsafe.com/Products/DownloadProductDocument/1145?documentType=SpecSheet#page=2) | Approximately 2.3 m tripod | 162.6 cm | 22.7 kg |

I also found an [EMJ020S telescoping ladder](https://m.ec21.com/mobile/jsp/catalog/catalog_p.jsp?productId=9807861) advertised as extending to 2 m and folding to 59 cm. I could not independently confirm its person-load certification.

I did not verify an equivalent freestanding, dynamically loaded exercise station that packs within 60 cm.

## The hidden joint-count issue

Your brief describes three nested tubes above each knee and three below.

Three nested tubes create two sliding interfaces.

Therefore:

\[
2\text{ interfaces}\times2\text{ halves}\times4\text{ legs}
=16\text{ interfaces}
\]

If every interface uses two individual locking pins:

\[
16\times2=32\text{ pins}
\]

Your stated eight joints and sixteen pins may be counting locking assemblies differently. This needs to be reconciled with the CAD model.

## A geometric comparison

Assume the A-frame spans 2.1 m and has a vertical height of 2.2 m.

Each inclined leg measures approximately:

\[
L=\sqrt{2.2^2+1.05^2}
\]

\[
L=2.438\text{ m}
\]

With a centrally located folding knee:

\[
L_{\text{half}}=\frac{2.438}{2}
=1.219\text{ m}
\]

For an equal-length telescoping arrangement:

\[
L_{\text{extended}}=ns-(n-1)o
\]

Where:

- \(n\) is the number of nested tube sections.
- \(s\) is the individual section length.
- \(o\) is the overlap.

Using an illustrative 100 mm overlap and treating the packed length as the available tube length:

| Packed target | Sections per half-leg | Available extended half-length |
|---|---:|---:|
| 55 cm | 3 | 1.45 m |
| 75 cm | 2 | 1.40 m |
| 100 cm | 2 | 1.90 m |

The 100 mm overlap is purely a geometric assumption. Required structural overlap must come from buckling, bending, bearing and deflection analysis. The calculation also excludes the space taken by hinges and collars.

## 55 cm versus 75 cm versus 100 cm

The following is my conceptual comparison, assuming the existing central knee arrangement is retained.

| Parameter | 55 cm | 75 cm | 100 cm |
|---|---:|---:|---:|
| Tube sections per leg | 6 | 4 | 4 |
| Total leg tube sections | 24 | 16 | 16 |
| Telescoping interfaces | 16 | 8 | 8 |
| Knee hinges | 4 | 4 | 4 |
| Hub-to-leg pivots | 4 | 4 | 4 |
| Total listed moving interfaces | 24 | 16 | 16 |
| Minimum individual extension movements* | 16 | 8 | 8 |
| Current mass estimate | 40 kg supplied | Undetermined | Undetermined |
| Potential hardware reduction | Baseline | Significant | Significant |
| Overlap flexibility | Limited | Moderate | High |
| Packaging difficulty | Very high | Moderate | Lower |
| Relative development risk | Highest | Lower | Lowest of these concepts |

\*Assumes separately extended stages without synchronized motion. Excludes unfolding the bar, spreading the frame, deploying dip handles and inspecting locks.

I cannot responsibly assign revised weights or deployment times without tube dimensions, component masses and a deployment prototype.

### Why 75 cm is particularly attractive

Moving from three sections to two per half-leg could eliminate:

- Eight tube sections.
- Eight sliding interfaces.
- Eight locking cartridges.
- Eight sets of sliding guides.
- Multiple potential pinch locations.

That is a large reduction in mechanical complexity for an additional 20 cm of packed length.

If the gym-bag requirement is absolute, the 55 cm design remains worth investigating. It should be treated as the more demanding development version.

---

# 5. The architecture I would develop

Based on your screenshot, I would preserve the overall appearance and change what happens at the joints.

```text
              LOCKING PULL-UP BAR
           ●════════════════════●
          / \                  / \
         /   \                /   \
        /     \              /     \
       /       \            /       \
      ●         ●          ●         ●
      │         │          │         │
      │    CAPTIVE DIP HANDLES        │
      │         │          │         │
      │         │          │         │
     /           \        /           \
    ●═════════════●      ●═════════════●
    └─ Outriggers ─┘      └─ Outriggers ─┘
```

| Existing feature | Proposed revision |
|---|---|
| Three nested stages per half-leg | Investigate two stages |
| Exposed locking buttons | Enclosed automatic cartridges |
| Folding knees | Retained structural hinges with independent locks |
| Unlocked upper hubs | Automatic opening-position locks |
| Open strap posts | Captive restraint slots |
| Resting dip handles | Captured saddles with automatic catches |
| Uncontrolled retraction | Guards and controlled descent |
| Fixed narrow base | Deployable lateral extensions |
| Folding center bar | Positive structural locking and separate bending assessment |

### Desired deployment sequence

I would make the following sequence a design objective.

1. Place the folded bundle on the floor.
2. Open the two A-frames.
3. Straighten and automatically lock the pull-up bar.
4. Extend the four legs until they automatically engage.
5. Deploy the base extensions.
6. Swing the dip handles into their captured positions.
7. Inspect every locking indicator.

There should be no loose hardware to install during normal deployment.

This is a proposed workflow. Its actual setup time and required number of hand movements remain to be demonstrated.

---

# 6. Items I could not verify

| Unresolved item | Reason |
|---|---|
| Individual ladder hinge rating of 3,650 N | Manufacturers generally publish whole-ladder ratings |
| Actual working load of the KIPP pin in your assembly | Published value is theoretical breaking strength |
| MSA restraint strap working load | Individual assembly rating unavailable |
| Southco latch suitability for dip exercises | Exercise-specific loading and retention rating unverified |
| Horizontal muscle-up reaction forces | Suitable three-axis experimental data unavailable |
| Exact mass of 75 cm and 100 cm designs | Revised CAD and material inventory required |
| Structural suitability of a 100 mm tube overlap | Requires analysis of actual cross sections |
| Certified equivalent product folding below 60 cm | No directly comparable product verified |
| Complete compliance with ISO or ASTM standards | Requires full applicable editions and laboratory evaluation |
| One-person deployment time | Requires physical testing |

---

# 7. Questions to take to your professor or machine shop

## Structural analysis

1. Does each leg carry primarily axial compression, or do the knee and hub offsets create significant bending?
2. What is the buckling resistance of the smallest fully extended telescoping section?
3. What overlap is required to control deflection and local tube deformation?
4. Will the aluminum around the locking holes fail before the steel pins?
5. What fatigue cycle target should govern repeated exercise loading?
6. Can the center folding joint of the pull-up bar withstand the maximum bending moment?

## Mechanisms and manufacturing

7. Can a spring-loaded locking cartridge be integrated into a reinforced square-tube collar?
8. Can the indicator be mechanically prevented from displaying green during partial engagement?
9. What manufacturing tolerances and guide materials will prevent both binding and excessive wobble?
10. How should the pivot bushings and pins be retained and replaced?
11. Can several telescoping sections retract sequentially without permitting uncontrolled collapse?
12. Can the structural brackets be mechanically attached without weakening the tubes excessively?

## Stability and testing

13. Can the university laboratory measure three-axis bar reactions during controlled pull-ups and muscle-ups on an existing rated apparatus?
14. Which ISO and ASTM classifications apply to this particular bodyweight station?
15. How much additional footprint is needed for off-center dynamic loading?
16. What happens if one lock is incompletely engaged or one restraint fails?
17. What non-human proof-loading, fatigue and stability tests are required before a supervised human trial?

---

## 8. Recommended development order

| Priority | Development activity |
|---:|---|
| 1 | Reconcile the CAD joint count and establish all structural load cases |
| 2 | Resolve lateral stability and the muscle-up requirement |
| 3 | Build and bench-test an individual telescoping locking cartridge |
| 4 | Develop and test the knee and hub mechanisms |
| 5 | Evaluate a complete A-frame using controlled non-human loading |
| 6 | Integrate the folding pull-up bar and dip attachments |
| 7 | Measure deployment forces, time, wear and pinch hazards |
| 8 | Optimize packed length and mass |

**My strongest recommendation is to study the Telesteps locking mechanism first.** It addresses the design feature that matters most to your product — rapid deployment with automatic engagement, visible confirmation and controlled collapse.

The 75 cm version is where I would begin engineering development. Keep 55 cm as the eventual packaging objective, and require a qualified mechanical engineer to review the completed load paths, failure modes and test results before anyone hangs from the station.