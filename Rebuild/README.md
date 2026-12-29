# Birdie V2 assembly guide

[Back to Birdie](../README.md) · [Editable layout](layout.py) · [STEP assembly](Birdie-V2.step) · [Open bay STEP](Bay-open.step) · [1:1 DXF](Birdie-V2.dxf) · [Door drawing](door.svg) · [Wiring](../Wiring/Birdie_Wiring.pdf)

**This is a reconstruction for a dry fit.** ChatGPT generated the model and cutting patterns from the build notes, photos and [original design](../CAD/README.md). The table below separates build details from dimensions chosen to fill gaps. The reconstruction has no flight test of its own. Keep the prop off throughout assembly and control setup.

![Rebuild CAD render with folded wing envelope, side panel and tail](Birdie-V2.png)

*V2 reconstruction, CAD render. The orange panel marks the side door. The motor, bands and wiring are omitted in this view.*

## Which numbers came from where?

| Source | What the drawings use |
| --- | --- |
| Build and photos | 5 mm Depron, folded 1000 × 300 wing, carbon tube, green tail, crossed bands around the blue fuselage |
| Build notes | 860 fuselage length planned, first 100 for the nose, 136 × 96 clear bay section before adding the ramp, 240 fin height on the [sketch](../images/fin-sketch.jpg) |
| Builder’s account | Side door with two MG90S servos and 27 balls in the ground test and flight. The drawing uses three across and nine rows. |
| Original CAD reused here | 390 clear between frames, 12 ramp rise, 430 × 200 horizontal tail and the linkage geometry |
| Rebuild choices | Panel shapes, spar position, tapers, wing station, surface cuts, band guides, servo pockets and gaps below. These fill in dimensions missing from the photos. |

All dimensions below are in **mm**. Measure **x** backwards from the front face of the plywood motor plate. Measure **y** from the fuselage centre towards the door and **z** up from the flat belly. Mark the same x stations on both sides before gluing.

## 1. Lay out the sheets

Open the [DXF](Birdie-V2.dxf) in millimetres. Check both sides of the 100 × 100 square before tracing at 1:1. The parts are laid out for reading, so move them to fit your sheets. Use CUT for outlines, MARK for reference lines and DRY_FIT for oversize blanks. Hide NOTE. Keep a knife away from the MARK layer until you’ve identified each line.

| Sheet | Blanks | What to leave attached |
| --- | --- | --- |
| 1 | One 1000 × 580 wing | The leading edge fold and the ailerons until the glue sets |
| 2 | Two 880 × 106 sides and two 880 × 136 panels for roof and belly | The extra length for the taper, and the door cutout for the flap |
| 3 | Two 136 × 96 frames, one 390 × 137 ramp blank, seven 136 × 12 triangular supports, tail parts and one 40 × 16 fin pad | Two locating tabs below the fin root, marked to suit the slots |
| Plywood | 80 × 106 × 3 firewall plus offcuts for servo seats, battery tray and local reinforcement | Drill from the hardware in hand |

Use a straightedge, square, fresh blades and a flat board. Try the adhesive on scrap Depron first. Reject a joint if it softens the foam or peels away. Build both sides together so the station marks line up. The [photos](../JOURNAL.md#journal-4-cutting-the-fuselage) show a folded sheet. The separate blanks above give the same centre box with simpler cuts.

## 2. Fold the wing

1. Mark a line across the full span 300 from the trailing edge. Tape the outside, score the inside and ease the foam over the line without cutting through the tape. The 280 flap forms the upper skin.
2. Mark the spar 75 behind the fold. Bed the 1000 long tube on a straight foam web. In the reference section the wing is 26 thick at the spar. Allow 5 for each skin, leaving 16 between them. With a 6 OD tube that leaves 10 for the web. Dry fit and trim so the top skin sits on the tube without a hump.
3. Bring the upper skin down to the bottom skin 260 behind the leading edge. Bevel the overlap, trim excess and bond it on the flat board. Sight along both ends for twist. The last 40 of the lower skin forms the white trailing strip. Compare the [wingtip](../images/wing-section.jpg).
4. Mark one 340 × 40 aileron opening per side starting 50 in from each tip. Bevel the moving leading edge, leave about 1 clearance at each end and tape the hinge. Fit one centred 9 g servo per side just ahead of its horn. Keep both pockets behind the spar. Feed the leads to the centre slot and label the Y-lead CH1.

## 3. Build the box and ramp

Use the 136-wide floor **between** the side walls. The outside width in the straight section is 146. The floor and roof take 5 each out of the 106 outside height.

| x | Fit at this station |
| ---: | --- |
| 0–3 | Motor plate. Centre the motor at y = 0, z = 53 in this layout. |
| 3–100 | Bring the sides from 80 outside at the plate to 146. Keep the roof level. |
| 100–600 | Straight box for the ramp and wing. Dry fit both frames before closing the sides. |
| 150–155 and 545–550 | 5 thick frames. The faces towards the balls are at 155 and 545. |
| 600–860 | Taper to 50 outside width and raise the underside to z = 50. Keep the top at z = 106. |

1. Set the two frame faces **390 apart** using a spacer. Check the diagonals of the centre box, then glue the frames square. Mark the top and bottom panels against the bent sides and trim to fit. Leave the roof loose.
2. Face the tall end of each wedge away from the door. Space the seven wedges along the bay from just inside one frame to just inside the other. Trim the ramp to span the slope. The top of the ramp sits at z = 22 on the high side and z = 10 at the exit.
3. Glue the ramp without a lip at the exit. Roll a ball across each end and the middle before closing the box. Keep glue beads, wire runs and the horns out of the rolling path. The [paper gauge](../docs/Birdie-Bay-Layout.pdf) folds down to nine rows.
4. Leave access to the battery and receiver ahead of the bay. Support the hatch on scrap ledges and latch it securely. Route the wires along a protected side channel above the balls, away from the hinge and bands. Reinforce the fixed strip above the opening and the guide holes with plywood offcuts.

## 4. Fit the two door servos

[![CAD cutaway of the open door showing all nine rows of balls](Bay-open.png)](Bay-open.step)

*V2 reconstruction, CAD render. The orange panel is open. The guide dowels show where to route the bands.*

![Reconstructed side and end views showing the band guides, door, frames and linkage](door.svg)

Open the [bay cutaway](Bay-open.step) to see the two linkages with the shell and wing hidden. The cutaway keeps the 27 balls at their starting positions to show the spacing between frames.

Place one MG90S at each end of the bay. Each arm has its own pushrod and door horn. The [original linkage render](../images/cad_door_linkage.png) is useful for seeing how the parts move. The drawing above gives a way to lay them out on the shorter fuselage.

1. On the low side mark the opening from **x = 139 to 561**, **z = 5 to 86**. Cut the panel out and trim to 420 × 79 for about 1 clearance on each edge. Bevel the bottom and make a flexible tape hinge along the lower edge. Swing it by hand. Leave the ramp edge slightly above the hinge.
2. Mount each servo on a small plywood seat bonded to the **outside face of its end frame**, clear of the balls. Use the servo mounting ears and screws. Align the output shafts parallel to the length of the plane with the front arm facing aft and the rear arm facing forward. Keep access to the arm screws.
3. For a first dry fit, use arm planes at **x = 145 and 555**. With the door shut the model places each shaft centre at **y = 46, z = 26** and the matching door horn hole at **y = 62, z = 14**. Its arm radius is 16 and its rod length is 24.07 **between pivots**. Bend the wire only after checking the supplied arm holes. Allow extra wire for the bends. Adjust to your hardware if these holes are unavailable.
4. Put CH5 and CH6 on one switch. Start with the rods off and small travel. Reverse CH6 for the mirrored arrangement, then watch both arms. Disconnect power, fit both rods without forcing the panel and secure the ends. Follow the [prop-off checks](../README.md#before-testing-the-door). Stop short of either mechanical stop. The model’s 100° opening describes its geometry only.
5. **Keep the band runs outside the panel.** On this layout use reinforced 5 mm guides through the fixed strip at x = 119 and 581, z = 96. Cut each dowel to 176. Smooth and retain the ends. Route the bands over the wing in a cross, out to the guides above the opening, down the sides and around the belly. A centred 10-wide band leaves 15 at each end of the opening. The original photos show the wrap. These guide positions are specific to this drawing.
6. Secure the fuselage on a raised stand with the door side clear. In the open STEP the outer edge reaches about **9 mm below the belly** at 100°. Leave extra room underneath and keep the tray clear of the swing. Check the clearance with the bands tensioned, including the edges of both horns. Cycle slowly and push each band towards the door to check for creep. Reject any setup that shifts across the opening, dents the foam, lets the wing move or makes the servos buzz. Select longer bands if needed. Don’t force short loops around the fuselage.

## 5. Fit the tail, wing and motor

1. Cut the 430 × 200 tailplane. Hinge the last 50 as the elevator. Put the fixed part over x = 710–860. Keep the hinge just aft of the fuselage so the elevator clears it. Bond the fin pad at x = 670–710 to bring the root up to the level of the tailplane.
2. The DXF uses a 190 root, 70 tip and 240 height for the fixed fin. Leave two tabs about 15 wide and 5 deep at the root over the fixed tailplane. Transfer their positions directly to the foam and cut snug slots. Set the fin square to the stabiliser. Bevel and hinge the rudder. Check that full rudder and up elevator clear one another.
3. Put the wing leading edge at x = 265 for this dry fit. Centre the span and compare each tip’s distance to the same point on the tail. Keep the wing underside and stabiliser parallel in the jig. Check the wing seat for rocking and the boom for twist before final bonding.
4. Fit the rudder and elevator servos near their hinges as in the [tail photo](../images/tail-linkages.jpg). Centre each servo, put its horn hole over the hinge line and fit a short, retained pushrod. Trim the links with the controls neutral. Secure both extension plugs.
5. Use the X mount as the firewall drill template. Check screw length against the motor windings. Reinforce the plate joint with fitted corner blocks and use fasteners that cannot pull through the plate. Keep motor wires away from the bell. Mount the ESC with airflow, secure the receiver and strap the pack to a reinforced tray. Keep the pack out of the ball bay.

## 6. Checks before a flight

- With the prop off, follow the [KiCad diagram](../Wiring/Birdie_Wiring.pdf). Verify polarity and continuity before connecting the battery. CH3 carries throttle plus the shared BEC supply. The wing Y-lead goes to CH1, elevator to CH2 and rudder to CH4. Secure wiring clear of all arms.
- Look from behind. Right roll gives right aileron up and left down. Pull back for elevator up. Right rudder moves the trailing edge right. Set throttle cut and verify signal-loss failsafe with the motor disabled and the door closed. Range test according to the radio manual.
- Restrain the model on a stand. Use a catch tray and start with an empty bay. Check the structure and balance before adding weight. Increase the load one row at a time, up to the nine-row design limit only if each check passes. Count the balls going in and out. Stop for a snag, a receiver reset or a stalled servo. Check the combined servo and receiver current against the 5 A BEC limit. Keep all release tests on the ground.
- Weigh the complete model with the pack fitted. Check the balance point from the leading edge empty and loaded and make sure the payload cannot shift in flight. **The original 70 mm CG belongs to a different wing.** Establish a safe CG range, structural capacity and control throws for the finished build with an experienced RC builder before flight. Start unloaded. The reported flight count is no guarantee for another airframe.
- Use the [4S prop notes](../README.md#the-prop-on-4s). Check motor direction with the prop off. Disconnect power before fitting a balanced prop with the correct adapter, washer and nut. Check the prop maker’s RPM limit. For power checks use a secure test stand, a suitably rated inline wattmeter and a clear prop arc. Stop before the lowest applicable limit. Never run a prop on a loose model.

[Build photos](../docs/airframe.md) · [Bay calculations](../docs/payload-bay.md) · [Preflight checklist](https://www.flitetest.com/articles/preflight-checklist-for-rc-airplanes-free-file)

## Editing the drawings

Run this command from this directory in a Python environment with the [listed package versions](requirements.txt) installed.

```bash
python layout.py exports
```

Open Birdie-V2.step for the closed assembly, Bay-open.step for the open cutaway and the DXF for the flat outlines. The script checks the arm geometry every 0.1° through the modelled swing. It doesn’t simulate flexible bands, servo loads or flight. The wing and servo bodies are envelopes. The 1:1 pattern is a blank layout. Trace the taper against the assembled frames and allow for bend length before trimming. The STEP omits the electrics, prop, small fixings, bands, tape and access cuts. The editable [SVG](door.svg) is a separate drawing. Recheck the stations in it and the foam patterns if you change the layout.
