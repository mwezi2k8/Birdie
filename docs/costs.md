# Birdie rebuild costs

[Bill of materials](../BOM.csv) · [The same rows in the README](../README.md#bom) · [Assembly guide](../Rebuild/README.md)

The budget uses pack prices in INR for one rebuild. The links are a snapshot from 30 December 2026. Stock, taxes and delivery charges can change. One 8×4 pair supplies the rebuild prop and a spare. The transmitter bundle includes the receiver, so it appears only once.

The list covers a load of 27 balls, reusable equipment and workshop supplies. Prices are replacement costs. Leave out gear you already own when planning an order.

**Before ordering**, measure the band path on the assembled fuselage and select the tape colours and pack sizes. Check the kit contents and workshop stock against the other blank rows. The [subtotal](../README.md#budget-summary) includes only the lines with prices.

## Parts from the build

| Assembly | From the build notes | Choices for a new order |
| --- | --- | --- |
| Power | DYS D3536-5 1450KV, Hobbywing Skywalker 50A V2, 4S 1300 mAh LiPo and XT60 | Orange pack and [8×4 electric prop](../README.md#the-prop-on-4s). Check the adapter and load before use. |
| Radio | FlySky FS-iA6B receiver, aileron Y-lead and two tail extensions | FS-i6 bundle with one FS-iA6B. Extra extensions depend on the wire runs. |
| Controls | Four 9 g flight servos, two MG90S door servos, six rods and six horns | SG90 for the four flight controls. Verify horn holes and travel before trimming wire. |
| Structure | 5 mm Depron, hollow carbon tube, plywood nose plate, wood pegs, bands and coloured tape | Two 5 mm guide dowels are for the [rebuild pattern](../Rebuild/door.svg). Check the band path before choosing a size. |
| Payload | Golf balls, 27 per load as reported by the builder | Inesis 100 White is the price reference. |

The charger, bench instruments and consumables are listed for planning. Check the packs and connectors supplied with each kit before ordering extras.

## Reading the prices

- **Need** gives the use on one plane or at the bench. **Order** gives the number of packs to price. For example, the supplier sells the foam in a minimum of five sheets.
- A dash means a blank amount in the CSV. A band size, a tape variant, hardware supplied in a kit and a workshop tool can each depend on the actual build. A blank contributes nothing to the priced subtotal and keeps the delivered cost open.
- The shipping table groups purchases into one order per seller. Each rate links to the shop’s published terms or its product page. A zero means the seller advertises free delivery under the stated conditions. A blank means the delivery price still needs a quote. There were no address-specific shipping quotations in the build records.
- Recheck free delivery if you leave out gear you own. A smaller cart, an oversized foam carton and a LiPo shipment can all change the freight. Use a written quote or a checkout summary for the actual destination before submitting a reimbursement total.

## Updating both copies

Edit the item rows in [BOM.csv](../BOM.csv). Keep the column headings, order quantities and group names. Use plain numbers in INR for unit prices. For a shipping quote enter the charge once in the corresponding Shipping row, add the quote date and reference in Details and keep personal information out of the public repository.

From the repository root run the two commands below with Python 3.9 or later.

```bash
python tools/sync_bom.py
python tools/sync_bom.py --check
```

The [script](../tools/sync_bom.py) multiplies order quantity by unit price, checks the vendor list against the shipping rows, replaces the summary rows and updates the tables between the BOM markers in the README. It leaves all other text alone. Review both files together before committing.
