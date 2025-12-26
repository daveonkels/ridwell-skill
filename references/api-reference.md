# aioridwell API Reference

Quick reference for the aioridwell Python library used by this skill.

## Authentication

The library uses email/password authentication:

```python
from aioridwell import async_get_client

client = await async_get_client(email, password)
```

Credentials are read from environment variables:
- `RIDWELL_EMAIL`
- `RIDWELL_PASSWORD`

## Available Commands

### Account Information
```bash
python scripts/ridwell_client.py account
```

Returns:
- Account ID
- Address (street, city, state, postal code)
- Email
- Full name
- Phone
- Subscription ID
- Subscription status (active/inactive)

### Upcoming Pickups
```bash
python scripts/ridwell_client.py pickups [limit]
```

Returns list of upcoming pickup events with:
- Event ID
- Pickup date
- State (initialized, scheduled, skipped, notified)
- Items list (name, category, quantity)

### Next Pickup
```bash
python scripts/ridwell_client.py next
```

Returns the next scheduled pickup with:
- Event ID
- Pickup date
- State
- All items
- Special/rotating category items highlighted

### Opt Into Pickup
```bash
python scripts/ridwell_client.py opt-in <event_id>
```

Confirms participation in the specified pickup event.

### Opt Out of Pickup
```bash
python scripts/ridwell_client.py opt-out <event_id>
```

Declines participation in the specified pickup event.

### Featured Categories
```bash
python scripts/ridwell_client.py featured
```

Returns featured categories for each upcoming pickup with:
- Event ID and pickup date
- State (scheduled, initialized)
- Featured category (name, slug, whether selected)
- Alternative categories available to swap

Example output:
```json
{
  "featured_pickups": [
    {
      "event_id": "sPJ8DEYr",
      "pickup_date": "2026-01-06",
      "state": "scheduled",
      "featured_category": {
        "name": "Essential hygiene items",
        "slug": "toiletries-and-menstrual-products",
        "selected": true
      },
      "alternatives": [
        {"name": "Loose plastic bottle caps", "selected": false},
        {"name": "Cords, chargers, and printer cartridges", "selected": false},
        ...
      ]
    }
  ]
}
```

### Estimated Cost
```bash
python scripts/ridwell_client.py cost <event_id>
```

Returns estimated addon cost in USD for the specified event.

## Data Models

### PickupCategory Enum
- `standard`: Regular recurring categories
- `add_on`: Extra-cost add-on items
- `rotating`: Special featured categories that change

### EventState Enum
- `initialized`: Event created but not yet scheduled
- `scheduled`: Pickup is scheduled
- `skipped`: User opted out
- `notified`: User has been notified about upcoming pickup
- `unknown`: State not recognized

## API Limitations

The aioridwell library does NOT support:
- Changing individual category selections
- Selecting which rotating category to receive
- Modifying item quantities
- Creating new pickup events

These actions must be done via the Ridwell website or app.

## Error Handling

Common errors:
- **Missing credentials**: Set RIDWELL_EMAIL and RIDWELL_PASSWORD
- **Authentication failed**: Check email/password
- **Event not found**: Verify event_id from `pickups` command
- **Network error**: Check internet connection

## Library Source

GitHub: https://github.com/bachya/aioridwell

Requires Python 3.10+
