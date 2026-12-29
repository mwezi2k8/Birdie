# Birdie’s original design in CAD

[Back to Birdie](../README.md) · [Airframe](../docs/airframe.md) · [Payload bay](../docs/payload-bay.md)

**For a reconstruction, start with the [V2 assembly guide](../Rebuild/README.md) and its [separate STEP model](../Rebuild/Birdie-V2.step).** The 10-inch prop in this folder belongs to the original concept. [Do not use the 10×7 on 4S](../README.md#the-prop-on-4s).

I modelled my **original design** in CadQuery after the build. It has a **1000 mm fuselage**, a **990 × 280 mm wing with endplates** and **skids**. I planned an 860 mm fuselage for the build and folded a 1000 × 300 mm wing without endplates. The skids aren’t visible in the build photos.

![Original design, CAD render with wing endplates and skids](../images/cad_birdie.png)

*Original design, CAD render with the side door closed.*

I kept my first layout of 9 rows. The gap between the frames is 390 mm, so I can fit 27 balls of 43 mm each in that layout.

## Opening my model

Open [the original design](Birdie.step) first and then [the door assembly](Birdie_Side_door.step) on its own to see where I put the two pushrods.

| File | What is in it |
| --- | --- |
| [Birdie.step](Birdie.step) | The whole plane, door closed |
| [Birdie_door_open.step](Birdie_door_open.step) | The whole plane, door open by 100° |
| [Birdie_Fuselage.step](Birdie_Fuselage.step) | Folded shell, nose hatch, motor plate, wing pegs |
| [Birdie_Payload_bay.step](Birdie_Payload_bay.step) | Frames, ramp floor, supports, 27 golf balls |
| [Birdie_Side_door.step](Birdie_Side_door.step) | Door, two MG90S, arms, horns, control rods |
| [Birdie_Wing.step](Birdie_Wing.step) | S1223 wing, ailerons, endplates, carbon tube |
| [Birdie_Tail.step](Birdie_Tail.step) | Stabiliser, elevator, fin, rudder |
| [Birdie_Electronics.step](Birdie_Electronics.step) | Motor, prop, ESC, battery, receiver, servos |
| [Birdie_Undercarriage.step](Birdie_Undercarriage.step) | EPP skid rails and tail skid |
| [birdie_cad.py](birdie_cad.py) | My CadQuery script with the dimensions at the top |

## Changing the dimensions

I use Python with CadQuery 2.x. From this folder the following command puts the new STEP files in a separate folder.

```bash
python birdie_cad.py exports
```

I keep [s1223.dat](s1223.dat) next to the script for the wing profile. I marked the dimensions with `[D]` for my design, `[J]` for my journal or photos and `[A]` for the ones I assumed.

If I want ten rows, changing `ROWS` alone won’t give me enough space. Ten rows need at least 430 mm between `BAY0` and `BAY1`, plus clearance. The door and servo positions depend on that length too.

## Original design and build

I kept the dimensions from my original design in the CAD. I’ve put them next to what I could check from the build.

| Part | Original design | Build notes and photos |
| --- | --- | --- |
| Wing | S1223, 990 × 280 mm, endplates | Folded Depron, 1000 × 300 mm, no endplates |
| Fuselage length | 1000 mm | 860 mm planned |
| Inside of the bay | 136 × 96 mm | 136 × 96 mm planned |
| Golf balls | 3 × 9 = 27 | Builder reports 27 for test and flight. 30 on paper only |
| Stabiliser | 430 × 200 mm | [Cut foam blank](../images/tail-blank.jpg), dimensions unrecorded |
| Fin height | 160 mm | [24 cm on my sketch](../images/fin-sketch.jpg) |
| Skids | Two EPP rails and a tail skid | None visible in the photos |
| CG | 70 mm behind the leading edge | [Empty and loaded balance points still to measure](../README.md#not-measured-yet) |

## What I assumed

These are the details I filled in to make the model.

- size of the side door, and where the two servos sit
- aileron, elevator and rudder sizes, and the shape of the stabiliser tips
- how narrow the fuselage gets at the nose and the tail
- the skid rails are 83 mm deep, so the 10 inch prop clears the ground by 9 mm
- the far edge of the ramp is raised by 12 mm
- the wing is one solid body. The real one is a folded sheet

I also had two floor doors in my side view. I left those out of the model since the ramp covers that part of the floor and both MG90S servos drive the side panel in the model. The model uses two full-width pegs. The [V1 photo](../images/wing-pegs.jpg) shows four peg ends on the near side. The [V2 bands](../docs/payload-bay.md#the-side-door) aren’t in the CAD.

### Original design renders

| Side view | Top view | Inside the bay |
| :---: | :---: | :---: |
| ![Side](../images/cad_side_view.png) | ![Top](../images/cad_top_view.png) | ![Bay](../images/cad_payload_bay.png) |
