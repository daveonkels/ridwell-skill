# What Ridwell Takes

> **Note**: Specific items accepted vary by location. This is a general reference.
> Ridwell complements curbside pickup, so availability depends on your address.

## Core Categories (Always Available)

### Plastics
- **Multi-layer plastic**: Chip bags, candy wrappers, snack pouches
- **Plastic film**: Grocery bags, bread bags, produce bags, bubble wrap
- **Bottle caps & flat lids**: All plastic bottle caps (attached or loose)
- **Plastic clamshells**: Berry containers, salad containers, takeout boxes
- **Pill bottles**: Prescription bottles (remove labels for privacy)
- **Bread tags**: The small plastic clips on bread bags

### Clothing & Textiles
- **Recyclable threads**: Worn-out clothes, linens, towels
- **Clothes & shoes**: Wearable items (donated to partners)

### Electronics
- **Small electronics**: Cables, chargers, phones, tablets
- **Batteries**: AA, AAA, C, D, 9V, button cells, rechargeable
- **Lightbulbs**: CFLs, LEDs, incandescent, halogen

### Household Items
- **Corks**: Wine corks (natural and synthetic)
- **Kitchenware**: Pots, pans, utensils, small appliances
- **Latex paint**: Leftover house paint (latex/water-based only)
- **Styrofoam**: Block styrofoam, packing peanuts, food containers
- **Glass**: Glass items not accepted in curbside recycling

## Rotating/Featured Categories

These change quarterly. Use the API to check current featured categories:
```bash
python scripts/ridwell_client.py special
```

Common rotating categories include:
- Halloween costumes (October)
- Holiday lights (December/January)
- School supplies
- Sports equipment
- Pet supplies
- Art supplies
- Office supplies

## Beyond the Bin (Add-on Services)

Extra items that don't fit in standard bags. Additional fees may apply.
- Large electronics
- Mattresses
- Furniture
- Bulky items

Check estimated costs:
```bash
python scripts/ridwell_client.py cost <event_id>
```

## Item Classification Guidelines

### Does Ridwell take it?

**YES** if:
- Hard to recycle through curbside
- Falls into one of the core categories
- Is a current rotating category item

**NO** if:
- Hazardous materials (chemicals, solvents, motor oil)
- Medical waste (needles, medications)
- Food waste
- Construction debris
- Large appliances (washers, dryers, refrigerators)

### When in doubt:
1. Check ridwell.com/what-we-take for your specific address
2. Contact help@ridwell.com
3. If it doesn't fit in the bag, consider Beyond the Bin
