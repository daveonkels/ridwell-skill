# Ridwell Pickup FAQs

## Scheduling & Timing

### How often does Ridwell pick up?
Ridwell picks up every two weeks on your scheduled pickup day.

### When is the opt-in deadline?
You must opt in before the deadline (typically a few days before pickup). Check your next pickup for the exact deadline:
```bash
python scripts/ridwell_client.py next
```

### How do I opt in or out?
```bash
# Opt into a pickup
python scripts/ridwell_client.py opt-in <event_id>

# Opt out of a pickup
python scripts/ridwell_client.py opt-out <event_id>
```

### What happens if I miss a pickup?
Contact help@ridwell.com. They may be able to arrange a late pickup or credit your account.

### Are there holiday adjustments?
Yes, pickup dates may shift around major holidays. Check your upcoming pickups:
```bash
python scripts/ridwell_client.py pickups
```

## Bins & Bags

### What are the bin dimensions?
Standard Ridwell bin is approximately 18" x 13" x 10".

### What bag sizes are available?
Bags are provided for each category and fit inside the bin. Different categories have different bag sizes based on typical item volume.

### What if I don't have space for a bin?
Contact Ridwell - they offer alternatives for customers with space constraints.

### Are the bags waterproof?
The bin should be kept in a covered area. If items get wet, they may not be recyclable.

### Can I get extra bags?
Yes, you can request additional bags for frequently-used categories through your Ridwell account or by contacting support.

## Special Circumstances

### What if items don't fit in the bag?
- For standard categories: Contact Ridwell about larger quantities
- For featured categories: Often still accepted even if they exceed bag size
- Consider "Beyond the Bin" add-on service for large items

### How does Beyond the Bin work?
Request large-item pickup through your account. Additional fees apply based on item type and size.

### Can I change my bin location on pickup day?
Leave your bin in the usual spot. If you need a permanent location change, update your account settings.

### I'm traveling - what do I do?
Opt out of pickups while you're away. You won't be charged for skipped pickups:
```bash
python scripts/ridwell_client.py opt-out <event_id>
```

### Can I delay my start date?
New subscribers can request a delayed start date. Contact support.

## Issues & Support

### My bin was stolen/lost/damaged
Contact help@ridwell.com for a replacement.

### I received the wrong bags
Report via your account or email help@ridwell.com.

### Driver left items behind
Contact support - items may have been non-compliant or there may have been an error.

### How do I contact support?
- Email: help@ridwell.com
- Website: ridwell.com (chat support available)
- App: In-app support messaging

## Account Management

### How do I check my account status?
```bash
python scripts/ridwell_client.py account
```

### Can I have multiple addresses?
Yes, you can have multiple Ridwell subscriptions under one account.

### How do I pause or cancel?
Manage through your Ridwell account settings or contact support.
