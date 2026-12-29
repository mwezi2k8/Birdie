# Three balls across

[Build journal](../JOURNAL.md#journal-3-how-many-golf-balls) · [Print the layout](Birdie-Bay-Layout.pdf) · [Back to Birdie](../README.md)

The builder reports **27 balls** for both the ground test and the flight, with a side door and two MG90S servos fitted. The diagram below shows how to set up a rebuild.

## Under the wing

Say I put three golf balls in a row and open the side next to the first one. What happens to the third ball?

That’s the one I made the ramp for. The wing covered the top of [V1, the white fuselage](../images/wing-fit.jpg), and the [floor between its frames](../images/folding-the-sides.jpg) was flat. To get the third ball to roll out of the side, I needed a slope across the bay. That’s why I’ve put the ramp photos with V2, the blue rebuild.

| V2 frames on the open sheet | V2 ramp supports |
| :---: | :---: |
| [<img width="420" src="../images/bay-frames.jpg" alt="Foam frames standing on the fuselage floor before folding">](../images/bay-frames.jpg) | [<img width="420" src="../images/bay-ramp.jpg" alt="Short foam supports under the near edge of the sloping floor">](../images/bay-ramp.jpg) |

In the second photo I used those bits of Depron along the near edge to raise one side of the floor. I wanted the balls to roll **across** the plane towards the opening.

The plan gave me **136 mm across and 96 mm in height** between the bevels. I had to give up some of that height on the side where I put the supports.

## The side door

<img width="650" src="../images/under-the-wing.jpg" alt="V2, rubber bands running down the blue fuselage under the yellow wing" />

*V2, the blue rebuild. The servo under the wing moves the aileron.*

The bands run underneath the fuselage. In the rebuild, keep the front run ahead of the moving panel and the rear run behind it.

Hinge the panel at the bottom on the low side of the ramp. Put one MG90S outside each end frame. Run a short pushrod from each arm to a horn at its end of the door. This keeps the rods outside the three-ball rows. The [KiCad drawing](../Wiring/Birdie_Wiring.pdf) assigns CH5 to the front and CH6 to the rear, with CH6 reversed for the mirrored mounting. Test both on one switch.

[![Open bay render of the V2 reconstruction](../Rebuild/Bay-open.png)](../Rebuild/Bay-open.step)

*V2 reconstruction, CAD render. The frames separate the servo linkages from the nine rows of balls.*

![Rebuild drawing showing both band guides and the low hinge](../Rebuild/door.svg)

In the original CAD the opening runs from x = 102 to 526 mm and the front peg is at 222 mm. A band going straight down there would cross the door. In the [shorter rebuild](../Rebuild/README.md#4-fit-the-two-door-servos) the opening runs from 139 to 561 mm. The guide centres at 119 and 581 mm leave 20 mm on each end, or 15 mm to the edge of a 10 mm band before it shifts. That’s a calculated gap. Check it under tension with both rods connected.

| Original design, door render | Original design, linkage render |
| :---: | :---: |
| [<img width="420" src="../images/cad_side_door_open.png" alt="CAD render of the open side door">](../images/cad_side_door_open.png) | [<img width="380" src="../images/cad_door_linkage.png" alt="CAD render of the door linkage half open">](../images/cad_door_linkage.png) |

In the original design the servo turns about 91° to open the door by 100°. The pivot positions are design assumptions. For a bench test, [disconnect the battery, remove the prop and check both servos](../README.md#before-testing-the-door) before fitting the rods. Raise the fuselage on a stand and test the swing with the wing and bands in place. The open rebuild panel extends about 9 mm below the belly.

## Nine rows or ten?

I started with nine rows of three. At 43 mm per ball, three across comes to 129 mm. That leaves 7 mm for the **entire row**. If I centre the row I get just 3.5 mm on either side.

A fourth ball would take the width to 172 mm. So the only direction I could add to the layout was along the length of the plane.

| Layout | Balls | Length along the fuselage |
| --- | ---: | ---: |
| Nine rows in the model | 27 | 9 × 43 mm = **387 mm** |
| Ten rows on paper only | 30 | 10 × 43 mm = **430 mm** |

In my [CAD model](../CAD/README.md) I left 390 mm between the two end frames. Nine rows take 387 mm, so I have just 3 mm left. If I change the row count to ten, I’m short by **40 mm** even with the balls touching.

The extra row takes 43 mm. The first 3 mm were already spare, which is why the shortage comes to 40 mm. The rebuild drawing keeps the same 390 mm spacing. Measure the clear length on the finished fuselage.

The [86 cm I marked out](../JOURNAL.md#journal-4-cutting-the-fuselage) includes the nose and tail. What counts here is the space between the frames at floor level.

## How much weight does that add?

I rounded the [45.93 g maximum per ball](https://www.usga.org/equipment-standards/equipment-rules-2019/equipment-rules/part-4-rule-3.html) to 46 g per ball. If I weigh Birdie with the flight battery in and the bay empty, I can add the balls to that reading.

| Balls | Balls alone | Estimated loaded weight |
| ---: | ---: | --- |
| 27 | 27 × 46 g = 1,242 g | Empty weight + 1.24 kg |
| 30 | 30 × 46 g = 1,380 g | Empty weight + 1.38 kg |

The last row comes to the same number as the [motor’s listed 1,380 g maximum thrust](https://xyzhobby.com/product/dys-d3536-5-1450kv-brushless-outrunner-motor-1-pcs/). That figure is for 3S with a 10-inch prop. Birdie uses 4S, and thrust alone can’t tell me what the wing will lift.

For balance, the 70 mm behind the leading edge comes from the original drawing. The [measurements still to take](../README.md#not-measured-yet) include the actual balance point with the bay empty and loaded.

## Using the paper layout

I drew this [paper layout](Birdie-Bay-Layout.pdf) after the build so I could show both ideas at full size with just one cutout.

1. Print the two A4 pages on separate sheets at **100%** and check both 100 mm lines on each sheet first.
2. Cut out both rectangles and tape the backs together where row 5 meets row 6. With the edges touching and no overlap, I get a **136 × 430 mm** strip.
3. Fold the yellow row underneath for the 27-ball test layout. Open it out to see where the extra 43 mm would go on paper.

The paper lies flat and the floor slopes, so the tightest spot is over the raised edge with the wing on.

[The ramp in the journal](../JOURNAL.md#journal-5-the-ramp) · [Watch the launch](../media/hand-launch.mp4)
