# If I decide to build it

This is my plan for turning the design into metal, starting small. The first goal isn't a pull-up station. It's **one leg that I can load and learn from**.

**My rule:** I don't buy metal until an engineer has looked at the design, and nobody hangs on anything until every test in [NEXT_STEPS.md](NEXT_STEPS.md) has passed.

- [The order I'd build in](#the-order-id-build-in)
- [Fix these before ordering](#fix-these-before-ordering)
- [Who makes what](#who-makes-what)
- [Where I can make it](#where-i-can-make-it)
- [Getting quotes](#getting-quotes)
- [Welding the hubs](#welding-the-hubs)
- [Checking parts when they arrive](#checking-parts-when-they-arrive)

## The order I'd build in

Each step answers one question. If the answer is no, I stop and fix the design while it's still cheap.

| Step | What I make | The question | Move on when |
|---|---|---|---|
| 1 | Nothing yet | Does the design hold up on paper? | Tests 1 to 6 are done and an engineer has agreed I can build a test leg |
| 2 | 3D-printed joints and a PVC or wood mock-up | Does it fit, fold and set up quickly? | Test 8 passes. These parts never carry weight |
| 3 | A few spring locks in scrap tube | Are the pins strong enough? | Test 9 passes |
| 4 | One real leg | Does real metal match my simulation? | Test 10 passes |
| 5 | Two hubs welded to the bar | Can it be welded straight and sound? | The welds are inspected and the hinge holes line up |
| 6 | The other three legs, then the dip parts | Does it all work together? | Tests 11 to 13 pass |

**Why one leg first?** It has the parts I trust least: the sliding joints and the spring pins. It also needs no welding. My rough guess is $300 for the tube and locks if I can buy short lengths, compared with about $2,000 in parts for the whole thing.

- [ ] Step 1
- [ ] Step 2
- [ ] Step 3
- [ ] Step 4
- [ ] Step 5
- [ ] Step 6

## Fix these before ordering

- [ ] **Match the hub plates to sizes I can buy.** I drew them 3, 4, 5 and 6 mm thick. SendCutSend, a US laser cutting shop, [lists 4130 steel](https://sendcutsend.com/laser-cut-4130-chromoly) at 3.18, 4.83 and 6.35 mm. Going from 4 to 4.83 mm on the four biggest plates adds about 0.4 kg. I can accept that, or find a supplier with metric plate. Either way, I have to update the model and run the hub test again.
- [ ] **Pick the real spring lock.** Its screw holes and pin length decide the holes in every tube, so I can't drill anything until I have one in my hand.
- [ ] **Decide the weld sizes.** They aren't on the drawings yet.
- [ ] **Round the inside corners.** A milling cutter is round, so it can't cut a sharp inside corner. The collars and dip arms still have a few.
- [ ] **Agree on the safety factor.** I aimed for 2 at twice body weight. Some guides ask for 3 at three times body weight, and this design doesn't reach that: at that load the bar is around 2. I want the reviewing engineer to tell me which target is right.

## Who makes what

Cutting tube is cheap. Milling a shape out of a solid block isn't. So I'd do the simple cutting myself and pay for as little milling as possible.

| Part | How it's made | Who I'd ask first |
|---|---|---|
| Leg tubes | Saw to length, then drill | Me, in the campus metal shop |
| Pull-up bar and dip bars | Saw to length. The dip bars also get drilled | Me, in the campus metal shop |
| Hub plates | Cut from flat steel sheet | Campus waterjet, or a laser cutting shop |
| Hub welding | TIG weld in a jig | A certified welder, not me |
| Hinge holes in the hubs | Bored after welding | The campus shop or a machine shop |
| Arm collars and dip arms | Milled from solid aluminum | Get a quote, then ask the campus shop |
| Foot fittings and dip bar plugs | Milled or turned on a lathe | Campus shop, with help |
| Slings and foot strap | Sewn by a company that makes and tests them | A lifting or rigging supplier. **Never homemade** |
| Bolts, locks, rubber feet | Bought | A hardware supplier such as McMaster-Carr |

Ways to keep the cost down:

- **Buy full lengths of tube when I build all four legs.** One 8 ft piece of each of the four bigger sizes is enough for all four legs. The smallest tube needs 2440 mm plus saw cuts, so it just misses fitting in 8 ft.
- **Check the fit before cutting.** Slide each tube into the next size up as soon as it arrives.
- **Make one pair of collars and arms first.** If they're wrong, I've wasted two parts instead of eight.
- **Ask how to make the expensive parts simpler.** The dip arms are milled from solid bar, so they're the first ones to rethink.

I won't use 3D-printed plastic for anything that carries weight. It's great for checking the fit, for drilling guides and for end caps.

## Where I can make it

I need to confirm all of this with the staff. Shop rules change, and a frame that holds a person isn't a normal student project.

| Place | What's there | What I'd use it for |
|---|---|---|
| [Lehigh Design Labs, Mountaintop](https://designlabs.lehigh.edu/design-labs-mountaintop/metalshop) (Building C) | Cold saw, vertical mill, lathe, welders, tubing notcher, CNC plasma cutter | Cutting and drilling tubes, simple machining |
| [Lehigh Design Labs, Wilbur](https://designlabs.lehigh.edu/design-labs-wilbur/makerspace) (12 E Packer Ave) | Waterjet, laser cutter, CNC mill, 3D printers | Hub plates, mock-ups, drilling guides |
| [Materials Store](https://designlabs.lehigh.edu/design-labs-wilbur/materials-store) (Wilbur, room 101) | Metal rod and sheet, plywood, plastic, cardboard | Scrap for practice and mock-ups |
| [NCC Fab Lab](https://northampton.edu/fablab) (511 E 3rd St) | Metalworking, welding, paid membership | Backup if campus says no |

**What I'll ask the Design Labs staff:**

1. Can I make a personal project here if it will hold a person's weight?
2. Which training do I need for the cold saw, mill, lathe and waterjet?
3. Can the waterjet cut 4130 steel plate up to 6.35 mm?
4. Does anyone here do certified TIG welding, or can you suggest a shop?
5. Is there a machine on campus that can pull on a part until it breaks, and someone to run it?
6. Where could I do a 325 kg weight test, and who has to be there?

They have a [help request form](https://forms.gle/8cWgxQd19RFjR8aR7) that covers personal projects, and you can book time with staff from their [main page](https://designlabs.lehigh.edu/).

## Getting quotes

A quote is free, so I'd get them early. They also show me which part is too hard to make.

1. **Send one part at a time, not the whole assembly.** The files are in [model/parts](model/parts).
2. **Send a 3D file (STEP) and a drawing (PDF).** The drawing says which sizes really matter. Without it, a shop uses its own standard tolerances. I still need drawings for the collars, arms and foot fittings.
3. **For flat plates, send a DXF.** That's a flat 2D outline. I'll make them after I settle the plate thickness.
4. **Ask for prices on 1, 2 and 4 pieces.** Setup is a big part of the cost, so extra pieces are often much cheaper.
5. **Compare at least three quotes**, with shipping and any import tax included.

| What I need | Where to get a price |
|---|---|
| Flat steel plates | [SendCutSend](https://sendcutsend.com/) or [OSH Cut](https://www.oshcut.com/) |
| Milled aluminum parts | [Xometry](https://www.xometry.com/capabilities/cnc-machining-service/), [eMachineShop](https://www.emachineshop.com/), [PCBWay](https://www.pcbway.com/rapid-prototyping/cnc-machining/) or [Craftcloud](https://craftcloud3d.com/) |
| Tube, bolts and pins | A metal supplier, or McMaster-Carr, which also has 3D models of many parts |

The collar and dip arm files show one hand only. Each needs two like the file and two mirrored, so I have to say that in the order.

## Welding the hubs

The hubs are the only welded part, and every load goes through them. This is the one job I'd pay a certified welder for, even after I learn to weld.

- **Ask about preheating.** Lincoln Electric says [thin 4130 tube, under 0.120 in, usually doesn't need it](https://prodcd.lincolnelectric.com/en/Welding-and-Cutting-Resource-Center/Welding-How-Tos/TIG-Welding-Chrome-Moly-Tubing). My bar is thinner than that, but the hub plates are at or above it. The welder should decide.
- **Agree on the filler metal.** The same guide suggests ER80S-D2, with ER70S-2 as a slightly weaker option.
- **Hold both hubs in a jig.** The heat pulls the metal out of shape. If the hinges twist, the legs won't fold flat.
- **Bore the hinge holes after welding**, so they line up.
- **Practice first.** Have the same welder join a scrap tube to a scrap plate, then cut through the weld and look inside.
- **Get the real welds inspected** before anything is loaded.

## Checking parts when they arrive

- [ ] The metal has a **mill certificate**, a paper that shows its measured strength. I need at least 435 MPa yield for the 4130 steel and 276 MPa for the 6061-T6 aluminum.
- [ ] Every tube slides freely in the next one, with no big wobble.
- [ ] Every spring pin drops in by itself and goes all the way through the inner tube's wall.
- [ ] No sharp edges near hands, slings or straps.
- [ ] Hinge holes measure 10.1 mm. I won't drill them bigger to make a bolt fit. Loose hinges make the whole frame wobble.
- [ ] The main bolts are high strength (class 10.9), with locknuts and smooth shanks where they carry the load.
- [ ] I write down every measured size next to the drawing size, and weigh every part.

Then I go to the [workshop tests](NEXT_STEPS.md#part-2-tests-in-the-workshop), starting with test 9.

**About load testing:** I'll only use dead weights, added slowly, close to the floor, with nobody on or under the frame. Bouncing on it or "just trying it" with a person isn't a test. If something breaks, someone gets hurt.
