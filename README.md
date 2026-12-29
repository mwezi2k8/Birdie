# Birdie

I built Birdie, a one-metre RC plane, to carry golf balls and roll them out through a door. My first idea was to load them from the top. Then I put the wing on.

<img width="680" src="media/birdie-launch.gif" alt="Hand launch and flight over the field" />

[Watch the launch](media/hand-launch.mp4) · [Build journal](JOURNAL.md) · [Parts and prices](BOM.csv) · [Wiring](Wiring/Birdie_Wiring.pdf)

The wing covered the spot I’d picked for the opening. On the white fuselage the floor was flat, so a ball on the far side had no reason to roll towards the exit. On the blue rebuild I raised one edge of the floor.

| V1 · White fuselage | V2 · Blue fuselage |
| :---: | :---: |
| [<img width="380" src="images/birdie.jpg" alt="White fuselage and yellow wing on the bench">](images/birdie.jpg) | [<img width="380" src="images/blue-fuselage.jpg" alt="Blue fuselage with bands crossed over the yellow wing">](images/blue-fuselage.jpg) |
| [Flat floor between the frames](images/folding-the-sides.jpg) | [Ramp before folding](images/bay-ramp.jpg) · [At the field](media/on-the-grass.mp4) |

**To build a copy**, start with the [assembly guide](Rebuild/README.md), [foam patterns](Rebuild/Birdie-V2.dxf) and [STEP assembly](Rebuild/Birdie-V2.step). They reconstruct the planned 860 mm body around the 1000 × 300 mm folded wing. Dry fit the parts first. The [original design](CAD/README.md) has a 1000 mm body, a 990 × 280 mm wing with endplates and skids.

**Project credits.** The build notes, photos, videos, original CAD and KiCad files came from the builder. ChatGPT helped edit this README and the journal, check specifications and prepare the rebuild budget. ChatGPT generated the separate `Rebuild/` model, drawings, renders, assembly instructions and BOM sync tool. The reconstruction has no flight test of its own.

## Where do I put the door?

<img width="700" src="images/wing-fit.jpg" alt="V1 wing covering the top of the white fuselage" />

*V1, trying the wing on the white fuselage.*

Right under that yellow wing is where I wanted to cut the opening! So I changed the plan to load from the side.

Now if I put 3 balls in a row, the one next to the door can roll out, but what about the one at the other end?

<img width="700" src="images/bay-ramp.jpg" alt="Small depron pieces holding up one long edge of the floor" />

*V2, the ramp before folding.* Those little pieces of Depron hold up one long edge of the floor. I kept the door on the lower side and hinged it at the bottom. Then I connected one MG90S servo to each end of the door.

<img width="650" src="images/under-the-wing.jpg" alt="Wing bands on V2 and the aileron pushrod under the wing" />

*V2, wing mount. The visible servo drives the aileron.* The bands run right around the fuselage.

In the [rebuild drawing](Rebuild/door.svg), each MG90S drives its own horn through a short rod. The guides put one band run ahead of the opening and the other behind it. A centred 10 mm band leaves 15 mm at each end on the drawing. [Check the actual swing with the wing strapped on](#before-testing-the-door).

[![V2 reconstruction render with 27 balls and both door linkages](Rebuild/Bay-open.png)](Rebuild/Bay-open.step)

*V2 reconstruction, CAD render with the wing and shell hidden. [Inspect the two linkages](Rebuild/Bay-open.step).*

### How many balls fit?

The builder reports **27 balls in the ground test and 27 in flight**. The [launch video](media/hand-launch.mp4) shows the flight. The [ground clip](media/on-the-grass.mp4) opens with the balls already on the grass. Neither clip shows the ball count or the door opening and closing.

| Layout | Count | Space between the frames |
| --- | ---: | --- |
| Original CAD and rebuild model | 27 | 9 × 43 mm = 387 mm. The 390 mm bay leaves 3 mm. |
| Extra row on paper | 30 | 10 × 43 mm = 430 mm. That’s 40 mm longer than the CAD bay. |

I planned for a bay 136 mm wide. Three 43 mm balls take up 129 mm, so I had just 7 mm left across the whole row.

[How I made the ramp](JOURNAL.md#journal-5-the-ramp) · [My bay calculations](docs/payload-bay.md) · [Full-size paper layout](docs/Birdie-Bay-Layout.pdf)

## How much do the balls weigh?

At about [46 g a ball](https://www.usga.org/equipment-standards/equipment-rules-2019/equipment-rules/part-4-rule-3.html), 27 balls come to **1,242 g (1.24 kg)** and 30 come to **1,380 g (1.38 kg)**. That’s just the balls. Add either figure to Birdie’s weight with the battery in and the bay empty to get the corresponding loaded weight.

[XYZ Hobby](https://xyzhobby.com/product/dys-d3536-5-1450kv-brushless-outrunner-motor-1-pcs/) lists **1,380 g maximum thrust** for the motor on **3S with a 10-inch prop**. That’s a thrust figure for a different setup. The wing provides lift in flight, so the matching numbers don’t tell me how many balls Birdie can carry on 4S.

## How I built the airframe

I folded the wing around a hollow carbon tube. For the chord I counted the white strip at the back as well.

<img width="700" src="images/wing-section.jpg" alt="Side view of the folded depron wing" />

That gave me a **100 cm span and a 30 cm chord**. I fitted one servo under each half and brought both leads out through the slot in the middle.

I planned an 86 cm fuselage in 5 mm Depron, keeping the first 10 cm for the nose. Here’s [V1 with the sides folded up](images/folding-the-sides.jpg). The [V1 wing mount](images/wing-pegs.jpg) shows **four wooden peg ends** on the near side, two at the front and two at the back.

I slotted the fin into the tail, connected the rudder and elevator pushrods and mounted the motor on a wooden plate at the nose.

On [V2](images/blue-fuselage.jpg), the bands cross over the wing and wrap around the belly. Once I take the bands off and unplug the aileron lead, the whole wing comes off in one piece.

[The folds, tail and wing mount in photos](docs/airframe.md)

## The prop on 4S

**Do not copy the 10×7 on 4S.** That size comes from the original parts list and concept model. Birdie uses 4S. I don’t have the marking from the prop I flew with, so I can’t confirm its size.

The rebuild BOM includes the [Gemfan 8040 electric, GF-8040E-2P-CCW](https://fioparts.com/products/gemfan-8040-8x4-glass-fiber-nylon-electric-propeller). It’s an **8×4** two-blade fixed-wing prop with reducing rings including 5, 6 and 8 mm. Match the ring to the prop adapter’s actual spigot. The 5 mm motor shaft alone doesn’t tell you the spigot size. Verify the rotation, RPM limit, current and hub fit before flying.

[DYS](https://www.dys.hk/product/D3536.html) lists 9×6 and 8×4 for the D3536-05 1450KV (order 281405). The [motor specs from eDigitronix](https://edigitronix.com/p/dys-d3536-5-1450kv-bldc-motor) pair **9×6 with 2S** (7.4 V) and **8×4 with 4S** (14.8 V) and give **45 A max** for the motor. The [Hobbywing Skywalker 50A V2 manual](https://www.hobbywing.com/en/uploads/file/20250930/64b726be7a56c9f415385f77683cdc46.pdf#page=1) gives **50 A continuous and 70 A burst** for the ESC. The 10×7 exceeds the listed 4S size in both diameter and pitch. The motor can be over its limit while the ESC is still within its rating.

## How I wired it

I used one 4S LiPo. The two thick leads go through the XT60 to the speed controller (ESC). The three wires on the other side go to the motor.

The ESC also has a little three-wire lead. I get the throttle signal from CH3 on that lead, and the other two wires carry 5 V and ground back to the receiver. The receiver and all six servos share the ESC’s **5 V, 5 A** regulator (BEC).

[![My KiCad wiring diagram showing the battery, XT60, ESC and six channels](images/wiring_schematic.png)](Wiring/Birdie_Wiring.pdf)

[Open the KiCad project](Wiring/Birdie_Wiring.kicad_pro) · [Schematic](Wiring/Birdie_Wiring.kicad_sch) · [Printable PDF](Wiring/Birdie_Wiring.pdf)

| Channel in the wiring diagram | Connection |
| --- | --- |
| CH1 | Both ailerons, through a Y-lead |
| CH2 | Elevator |
| CH3 | Throttle, to the ESC |
| CH4 | Rudder |
| CH5 | Side door, front MG90S |
| CH6 | Side door, rear MG90S, reversed |

The drawing uses AETR order (aileron, elevator, throttle, rudder). Check the transmitter setup against the diagram before fitting the linkages.

### Before testing the door

1. **Disconnect the battery and remove the propeller.** Leave it off for all the servo tests. Disconnect both door rods. Secure the plane on a stand above a catch tray. The open panel in the rebuild model reaches about 9 mm below the belly, so leave extra room underneath.
2. Power up and check the channel order. Assign CH5 and CH6 to one switch. With the servos facing each other, reverse one channel and check that both arms would pull the door open together.
3. Disconnect the battery again. Fit the rods, wing and bands.
4. Power up again and move the door slowly, starting with small throws. Check the full travel. Stop if a band catches, the panel twists or the servos fight each other. Check the combined load against the 5 A BEC rating.

## Original design in CAD

For the build, open the separate [V2 assembly and cutting guide](Rebuild/README.md). The dimensions below explain the earlier drawings.

My original design has a **1000 mm fuselage**, a **990 × 280 mm wing with endplates** and **skids**. I planned 860 mm for the build and folded a 1000 × 300 mm wing without endplates. The skids don’t show up in the build photos.

<img width="700" src="images/cad_birdie.png" alt="Original design, CAD render with wing endplates and skids" />

*Original design, CAD render. I used my first side view to make this model after the build.*

<img width="700" src="images/cad_side_door_open.png" alt="Original design, CAD render of the door open with the wing hidden" />

*Original design, CAD render. I hid the wing so you can see the side door and all 27 balls.*

[STEP files, dimensions and what changed](CAD/README.md)

## BOM

[Jump to the totals](#budget-summary). The prices cover one rebuild in INR, including reusable tools and a transmitter bundle with the receiver. The [parts notes](docs/costs.md#parts-from-the-build) separate the hardware in the build notes from specific products selected for a new order. The list includes gear a builder may already own. Blank amounts still need pricing. Shipping uses published rates where available. The subtotal excludes unquoted charges.

[Editable CSV](BOM.csv) · [How to update both copies](docs/costs.md)

<!-- BOM START -->

### Power and controls

| Item | Need | Order | Unit ₹ | Line ₹ | Source | Details |
| --- | --- | --- | ---: | ---: | --- | --- |
| DYS D3536-5 1450KV | 1 motor | 1 × motor | 1,490.00 | 1,490.00 | [XYZ Hobby](https://xyzhobby.com/product/dys-d3536-5-1450kv-brushless-outrunner-motor-1-pcs/) | 45 A max. Includes prop adapter, X mount, screws and fitted bullets. [Specs](https://edigitronix.com/p/dys-d3536-5-1450kv-bldc-motor) |
| Skywalker 50A V2 | 1 ESC | 1 × ESC | 2,699.00 | 2,699.00 | [Fioparts](https://fioparts.com/products/hobbywing-skywalker-50a-v2-fixed-wing-esc) | 3–4S. 50 A continuous, 70 A burst. BEC 5 V / 5 A. [Specs](https://www.hobbywing.com/en/uploads/file/20250930/64b726be7a56c9f415385f77683cdc46.pdf#page=1) |
| Orange 4S 1300 mAh | 1 pack | 1 × pack | 3,201.00 | 3,201.00 | [Robu](https://robu.in/product/orange-1300mah-4s-100c-200c-14-8v-lithium-polymer-battery-packlipo/) | 14.8 V, SKU 26423. Check tray and XT60 polarity. [Specs](https://robu.in/product-category/4-cell-lipo-14-8v-16-8v/) |
| Gemfan 8040 electric | 1 prop | 1 × pair | 179.00 | 179.00 | [Fioparts](https://fioparts.com/products/gemfan-8040-8x4-glass-fiber-nylon-electric-propeller) | 8×4 CCW for the 4S rebuild. 9×6 is listed for 2S. Do not copy 10×7 on 4S. Verify hub fit and RPM limit before use. [Specs](https://edigitronix.com/p/dys-d3536-5-1450kv-bldc-motor) |
| SG90, 9 g | 4 | 4 × servo | 119.00 | 476.00 | [Probots](https://probots.co.in/mini-servo-motor-sg90-for-arduino-rc-planes-9g-9-gram.html) | Two ailerons, elevator and rudder. Rebuild selection. |
| MG90S | 2 | 2 × servo | 159.00 | 318.00 | [Robocraze](https://robocraze.com/products/mg90s-servo-motor) | Door servos. Diagram assigns front to CH5 and rear to CH6. |
| Aileron Y-lead | 1 | 1 × 150 mm | 59.00 | 59.00 | [Probots](https://probots.co.in/servo-splitter-extension-cord-cable-1jr-male-to-2-futaba-female-y-type-150mm.html) | Both wing servos on CH1. |
| Tail extensions | 2 | 2 × 600 mm | 99.99 | 199.98 | [RC Delhi](https://rcdelhi.in/product/servo-extension-60cm/) | CH2 and CH4. Route before closing the tail. |
| Servo extensions | 3 | 3 × 300 mm | 79.00 | 237.00 | [Fioparts](https://fioparts.com/products/jr-male-to-futaba-female-servo-extension-cable-30cm-100cm) | One for each wing servo and one for the rear door if needed. |
| XT60 connectors | 1 set | 1 × M/F set | 39.00 | 39.00 | [Probots](https://probots.co.in/xt60-connector-male-and-female-for-rc-lipo-battery.html) | PRO615. Mate the ESC to the pack. |
| Battery straps | 2 | 2 × 20 × 300 mm | 89.00 | 178.00 | [Fioparts](https://fioparts.com/products/lipo-battery-strap-20mm-250mm-300mm) | Secure the pack to the tray. |

### Airframe and consumables

| Item | Need | Order | Unit ₹ | Line ₹ | Source | Details |
| --- | --- | --- | ---: | ---: | --- | --- |
| 5 mm Depron | 3 sheets | 5 × sheet | 298.00 | 1,490.00 | [Flying Machines](https://flyingmachines.in/product/depron-sheets/) | 1 m sheets. Five-sheet minimum. |
| Hollow carbon spar | 1 | 1 × tube | 655.00 | 655.00 | [Vortex-RC](https://www.vortex-rc.com/product/6x4x1000mm-3k-cf-tube-carbon-fiber-fibre-tube-3k-roll-wrapped/) | 6 OD × 4 ID × 1000 mm in the rebuild. |
| 1.3 mm pushrods | 6 links | 1 × 4 × 500 mm | 225.00 | 225.00 | [Vortex-RC](https://www.vortex-rc.com/product/pushrod-4-pcs-for-linkage-connector/) | Four control links and two short door links. |
| Control horns | 6 | 1 × 10 horns | 249.00 | 249.00 | [Flying Machines](https://flyingmachines.in/product/control-horns-without-clevis/) | Use retained bends or fit matching keepers. |
| 3 mm plywood | 1 sheet | 1 × 12 × 12 in | 198.76 | 198.76 | [Aeromodelling Tutor](https://aeromodellingtutor.in/products/aero-light-plywood-sheet-3mm-x-12-x-12) | Firewall, tray, seats and doublers. |
| 5 mm wooden dowels | 2 guides | 1 × 10 dowels | 100.00 | 100.00 | [JustKraft](https://justkraft.com/product/round-wooden-dowel-rods--12-inch--5mm--pack-of-10---craft--model-making-csrw10) | Two 176 mm guides in the rebuild. V1 shows four peg ends on one side. |
| Flat wing bands | 4 runs | 1 × 8 bands | — | — | [Flying Machines](https://flyingmachines.in/product/flat-rubber-band-premium-quality/) | ₹45–110 across variants. Measure the wrap and check tension before selecting length. |
| Colour tape | 3 colours | 4 × single roll | — | — | [Seelo Bags](https://seelobags.store/products/colour-packing-tape) | Starts at ₹99 per pack. Yellow, blue, green and one spare. Confirm the selected rolls. |
| Clear Scotch BOPP | 1 roll | 1 × 50 m | 119.00 | 119.00 | [BigBasket](https://www.bigbasket.com/pd/40224974/scotch-bopp-packaging-tape-excellent-holding-power-long-lasting-clear-1-pc/) | Folds, hinges and local reinforcement. Test adhesion first. |
| Sucrecyc foam glue | 1 bottle | 1 × 118 ml | 1,920.00 | 1,920.00 | [CrowCrowCrow](https://crowcrowcrow.com/p/4oz-foam-glue-brush-cap-styrofoam-safe-adhesive-airplanes-epo-epp-eps-eva-board-quick-dry/umz7707) | Test on a scrap of the actual foam. |
| Bondtite epoxy | 1 set | 1 × 36 g | 130.00 | 130.00 | [BigBasket](https://www.bigbasket.com/pd/40358604/bondtite-fast-clear-epoxy-adhesive-part-a-rasin-part-b-hardener-2-pcs/) | Wood joints. Test compatibility on offcuts. |
| 5 mm heat shrink | 1 length | 1 × metre | 19.00 | 19.00 | [Probots](https://probots.co.in/5-mm-heat-shrink-tube.html) | Insulate solder joints individually. |
| Solder | 1 reel | 1 × 50 g | 189.00 | 189.00 | [Probots](https://probots.co.in/soldering-wire-50-gms.html) | For connector leads. |
| Fixings and retention | 1 set | 1 × set | — | — | Workshop | Tray stops, hatch latch, wire ties, servo screws, arm screws, hinge reinforcement and rod retainers as needed. |
| Motor connections | 3 phases | 1 × set | — | — | Motor kit | Match the ESC’s 3.5 mm sockets. Use the fitted motor plugs if compatible. |

### Radio and field gear

| Item | Need | Order | Unit ₹ | Line ₹ | Source | Details |
| --- | --- | --- | ---: | ---: | --- | --- |
| FlySky FS-i6 + FS-iA6B | 1 of each | 1 × radio set | 5,745.00 | 5,745.00 | [Robocraze](https://robocraze.com/products/flysky-fsi6-2-4ghz-6-channel-rc-transmitter) | Rebuild transmitter and matching six-channel receiver together. Includes the receiver used in the wiring diagram. [Specs](https://www.flysky-cn.com/fsi6) |
| Duracell AA alkaline | 4 | 1 × 4 cells | 180.00 | 180.00 | [BigBasket](https://www.bigbasket.com/pd/240100/duracell-ultra-alkaline-battery-aa-4-pcs/) | FS-i6 transmitter supply. |
| SkyRC e450 | 1 | 1 × charger | 2,699.00 | 2,699.00 | [Indian Robo Store](https://www.indianrobostore.com/product/skyrc-e450-50w-watt-smart-balance-charger-for-lipolifenimh-batteries) | AC 2–4S balance charger. Pre-order listing. Check XT60 lead and balance plug. [Specs](https://www.skyrc.com/Charger/e450_Charger) |
| Inesis 100 White | 27 balls | 27 × ball | 59.00 | 1,593.00 | [Decathlon](https://www.decathlon.in/p/8346479/golf-ball-100-white) | One load of 27. Rebuild brand selection. |
| Radio accessories | 1 set | 1 × set | — | — | Radio kit | Bind plug if required by receiver, plus servo leads and case hardware supplied with gear. |

### Bench equipment

| Item | Need | Order | Unit ₹ | Line ₹ | Source | Details |
| --- | --- | --- | ---: | ---: | --- | --- |
| 150 A wattmeter | 1 | 1 × meter | 1,690.00 | 1,690.00 | [RC Delhi](https://rcdelhi.in/product/150a-high-precision-watt-meter-and-power-analyzer-module/) | For motor input. Use inline with rated leads and matching connectors. |
| Wattmeter connectors | 1 set | 1 × M/F set | 39.00 | 39.00 | [Probots](https://probots.co.in/xt60-connector-male-and-female-for-rc-lipo-battery.html) | For the meter leads if supplied bare. |
| Nuovi 18 mm cutter | 1 | 1 × knife | 169.14 | 169.14 | [BigBasket](https://www.bigbasket.com/pd/40355870/nuovi-heavy-duty-cutter-black-18-mm-1-pc/) | For foam panels. |
| Layout and cutting | 1 set | 1 × set | — | — | Workshop | Flat board, protective mat, square, metal rule, fine marker, spare blades, sanding block and drill. |
| Assembly tools | 1 set | 1 × set | — | — | Workshop | Clamps, pliers, wire cutters, screwdrivers, soldering iron and stand, heat source and eye protection. |
| Test equipment | 1 set | 1 × set | — | — | Workshop | Scale, CG stand, prop balancer, tachometer, multimeter, BEC current logger, secure motor stand and catch tray. |
| Battery equipment | 1 set | 1 × set | — | — | Workshop | Suitable charge area, compatible charge leads and safe LiPo storage. Verify supplied charger accessories. |

### Shipping

| Item | Need | Order | Unit ₹ | Line ₹ | Source | Details |
| --- | --- | --- | ---: | ---: | --- | --- |
| Delivery | 1 order | 1 × order | — | — | [Aeromodelling Tutor](https://aeromodellingtutor.in/policies/shipping-policy) | Calculated at checkout. |
| Delivery | 1 order | 1 × order | — | — | [BigBasket](https://www.bigbasket.com/pd/240100/duracell-ultra-alkaline-battery-aa-4-pcs/) | Delivery depends on address and basket. |
| Delivery | 1 order | 1 × order | 0.00 | 0.00 | [CrowCrowCrow](https://crowcrowcrow.com/p/4oz-foam-glue-brush-cap-styrofoam-safe-adhesive-airplanes-epo-epp-eps-eva-board-quick-dry/umz7707) | Product page lists free standard shipping. |
| Delivery | 1 order | 1 × order | — | — | [Decathlon](https://www.decathlon.in/p/8346479/golf-ball-100-white) | Confirm delivery or pickup. |
| Delivery | 1 order | 1 × order | 0.00 | 0.00 | [Fioparts](https://fioparts.com/products/gemfan-8040-8x4-glass-fiber-nylon-electric-propeller) | Standard shipping free at ₹999 or more. |
| Delivery | 1 order | 1 × order | — | — | [Flying Machines](https://flyingmachines.in/shipping-delivery-policy/) | Confirm oversized foam carton. |
| Delivery | 1 order | 1 × order | — | — | [Indian Robo Store](https://www.indianrobostore.com/product/skyrc-e450-50w-watt-smart-balance-charger-for-lipolifenimh-batteries) | PIN required. Pre-order. |
| Delivery | 1 order | 1 × order | — | — | [JustKraft](https://justkraft.com/shipping-policy) | Calculated by destination and weight. |
| Delivery | 1 order | 1 × order | 99.00 | 99.00 | [Probots](https://probots.co.in/shipping-policy) | Standard flat rate below the free delivery threshold. |
| Delivery | 1 order | 1 × order | — | — | [RC Delhi](https://rcdelhi.in/shipping-and-delivery-policy/) | Calculated at checkout. |
| Delivery | 1 order | 1 × order | 0.00 | 0.00 | [Robocraze](https://robocraze.com/products/flysky-fsi6-2-4ghz-6-channel-rc-transmitter) | Free delivery above ₹999. |
| Delivery | 1 order | 1 × order | — | — | [Robu](https://robu.in/product/orange-1300mah-4s-100c-200c-14-8v-lithium-polymer-battery-packlipo/) | Confirm LiPo ground shipping. |
| Delivery | 1 order | 1 × order | — | — | [Seelo Bags](https://seelobags.store/products/colour-packing-tape) | Confirm cart meets the ₹299 free shipping threshold. |
| Delivery | 1 order | 1 × order | — | — | [Vortex-RC](https://www.vortex-rc.com/shipping-returns/) | Confirm 1 m tube shipping. |
| Delivery | 1 order | 1 × order | — | — | [XYZ Hobby](https://xyzhobby.com/about-shipping-refund/) | Shipping terms. No order quote. |

### Budget summary

| Scope | INR | Basis |
| --- | ---: | --- |
| **Power and controls** | **9,075.98** | Priced rows only |
| **Airframe and consumables** | **5,294.76** | Priced rows only |
| **Radio and field gear** | **10,217.00** | Priced rows only |
| **Bench equipment** | **1,898.14** | Priced rows only |
| **Shipping** | **99.00** | Published rates only |
| **Priced items** | **26,485.88** | All groups before freight |
| **Priced items plus known rates** | **26,584.88** | Excludes blank amounts and unquoted charges |
| **Delivered cost** | **Open** | Open until all missing prices and delivery charges are confirmed. |

<!-- BOM END -->

## Not measured yet

- Empty weight with the flight battery fitted and all-up weight with 27 balls.
- Balance point behind the wing’s leading edge, empty and loaded. The 70 mm in CAD belongs to the original design.
- As-built length between the frames and smallest gap between the bands and moving door hardware.
- Motor current on 4S and the combined receiver and servo current with the door moving. The 45 A figure is the motor limit.
