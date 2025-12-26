#!/Users/onk/.claude/skills/ridwell/.venv/bin/python3
"""
Ridwell API Client wrapper for Claude Code skill.
Uses the aioridwell library to interact with Ridwell pickup service.

Environment Variables Required:
    RIDWELL_EMAIL: Your Ridwell account email
    RIDWELL_PASSWORD: Your Ridwell account password
"""

import asyncio
import json
import os
import sys
from datetime import datetime
from typing import Optional

try:
    from aioridwell import async_get_client
    from aioridwell.model import EventState
except ImportError:
    print("Error: aioridwell not installed. Run: pip install aioridwell", file=sys.stderr)
    sys.exit(1)


def get_credentials() -> tuple[str, str]:
    """Get Ridwell credentials from environment variables."""
    email = os.environ.get("RIDWELL_EMAIL")
    password = os.environ.get("RIDWELL_PASSWORD")

    if not email or not password:
        print("Error: RIDWELL_EMAIL and RIDWELL_PASSWORD environment variables required.", file=sys.stderr)
        sys.exit(1)

    return email, password


async def get_account_info() -> dict:
    """Get account information for all Ridwell accounts."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    result = []
    for account in accounts.values():
        result.append({
            "account_id": account.account_id,
            "address": {
                "street": account.address.get("street1", ""),
                "city": account.address.get("city", ""),
                "state": account.address.get("subdivision", ""),
                "postal_code": account.address.get("postalCode", ""),
            },
            "email": account.email,
            "full_name": account.full_name,
            "phone": account.phone,
            "subscription_id": account.subscription_id,
            "subscription_active": account.subscription_active,
        })

    return {"accounts": result}


async def get_upcoming_pickups(limit: int = 5) -> dict:
    """Get upcoming pickup events."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    result = []
    for account in accounts.values():
        events = await account.async_get_pickup_events()

        # Filter to future events and limit
        now = datetime.now().date()
        future_events = [e for e in events if e.pickup_date >= now][:limit]

        for event in future_events:
            items = []
            for pickup in event.pickups:
                items.append({
                    "name": pickup.name,
                    "category": pickup.category.value if pickup.category else "unknown",
                    "quantity": pickup.quantity,
                    "product_id": pickup.product_id,
                    "offer_id": pickup.offer_id,
                    "priority": pickup.priority,
                })

            result.append({
                "event_id": event.event_id,
                "pickup_date": event.pickup_date.isoformat(),
                "state": event.state.value if event.state else "unknown",
                "items": items,
                "account_id": account.account_id,
            })

    return {"upcoming_pickups": result}


async def get_next_pickup() -> dict:
    """Get the next scheduled pickup event."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    result = []
    for account in accounts.values():
        event = await account.async_get_next_pickup_event()

        if event:
            items = []
            for pickup in event.pickups:
                items.append({
                    "name": pickup.name,
                    "category": pickup.category.value if pickup.category else "unknown",
                    "quantity": pickup.quantity,
                })

            # Identify special/rotating category items
            rotating_items = [i for i in items if i["category"] == "rotating"]

            result.append({
                "event_id": event.event_id,
                "pickup_date": event.pickup_date.isoformat(),
                "state": event.state.value if event.state else "unknown",
                "items": items,
                "special_category_items": rotating_items,
                "account_id": account.account_id,
            })

    if not result:
        return {"next_pickup": None, "message": "No upcoming pickups found"}

    return {"next_pickup": result[0]}


async def opt_in(event_id: str) -> dict:
    """Opt into a specific pickup event."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    for account in accounts.values():
        events = await account.async_get_pickup_events()

        for event in events:
            if event.event_id == event_id:
                await event.async_opt_in()
                return {
                    "success": True,
                    "message": f"Successfully opted into pickup on {event.pickup_date.isoformat()}",
                    "event_id": event_id,
                    "pickup_date": event.pickup_date.isoformat(),
                }

    return {
        "success": False,
        "message": f"Event ID {event_id} not found",
        "event_id": event_id,
    }


async def opt_out(event_id: str) -> dict:
    """Opt out of a specific pickup event."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    for account in accounts.values():
        events = await account.async_get_pickup_events()

        for event in events:
            if event.event_id == event_id:
                await event.async_opt_out()
                return {
                    "success": True,
                    "message": f"Successfully opted out of pickup on {event.pickup_date.isoformat()}",
                    "event_id": event_id,
                    "pickup_date": event.pickup_date.isoformat(),
                }

    return {
        "success": False,
        "message": f"Event ID {event_id} not found",
        "event_id": event_id,
    }


async def get_special_categories() -> dict:
    """Get featured categories from upcoming pickups via direct GraphQL query."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    query = """
    query upcomingSubscriptionPickups($subscriptionId: ID!) {
      upcomingSubscriptionPickups(subscriptionId: $subscriptionId) {
        id
        pickupOn
        state
        selectedFeaturedOffer {
          id
          sanityId
        }
        pickupOffers {
          id
          sanityId
          type
          category {
            slug
            name
          }
        }
      }
    }
    """

    pickups_with_featured = []

    for account in accounts.values():
        result = await client.async_request(
            json={
                "query": query,
                "variables": {"subscriptionId": account.subscription_id}
            }
        )

        if "data" not in result or "upcomingSubscriptionPickups" not in result["data"]:
            continue

        for pickup in result["data"]["upcomingSubscriptionPickups"]:
            # Find the featured primary (what's selected)
            selected_id = pickup.get("selectedFeaturedOffer", {}).get("id") if pickup.get("selectedFeaturedOffer") else None

            featured_primary = None
            alternatives = []

            for offer in pickup.get("pickupOffers", []):
                if offer["type"] == "FEATURED_PRIMARY":
                    featured_primary = {
                        "id": offer["id"],
                        "name": offer["category"]["name"],
                        "slug": offer["category"]["slug"],
                        "selected": offer["id"] == selected_id
                    }
                elif offer["type"] == "FEATURED_ALTERNATIVE":
                    alternatives.append({
                        "id": offer["id"],
                        "name": offer["category"]["name"],
                        "slug": offer["category"]["slug"],
                        "selected": offer["id"] == selected_id
                    })

            if featured_primary:
                pickups_with_featured.append({
                    "event_id": pickup["id"],
                    "pickup_date": pickup["pickupOn"],
                    "state": pickup["state"],
                    "featured_category": featured_primary,
                    "alternatives": alternatives
                })

    return {
        "featured_pickups": pickups_with_featured,
        "count": len(pickups_with_featured)
    }


async def get_estimated_cost(event_id: str) -> dict:
    """Get estimated addon cost for a pickup event."""
    email, password = get_credentials()

    client = await async_get_client(email, password)
    accounts = await client.async_get_accounts()

    for account in accounts.values():
        events = await account.async_get_pickup_events()

        for event in events:
            if event.event_id == event_id:
                cost = await event.async_get_estimated_addon_cost()
                return {
                    "event_id": event_id,
                    "pickup_date": event.pickup_date.isoformat(),
                    "estimated_cost_usd": cost,
                }

    return {
        "success": False,
        "message": f"Event ID {event_id} not found",
    }


def print_json(data: dict) -> None:
    """Print data as formatted JSON."""
    print(json.dumps(data, indent=2, default=str))


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: ridwell_client.py <command> [args]")
        print("")
        print("Commands:")
        print("  account           Get account information")
        print("  pickups [limit]   Get upcoming pickups (default limit: 5)")
        print("  next              Get next scheduled pickup")
        print("  opt-in <id>       Opt into a pickup event")
        print("  opt-out <id>      Opt out of a pickup event")
        print("  featured          Get featured categories for upcoming pickups")
        print("  cost <id>         Get estimated addon cost for event")
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "account":
        result = asyncio.run(get_account_info())
    elif command == "pickups":
        limit = int(sys.argv[2]) if len(sys.argv) > 2 else 5
        result = asyncio.run(get_upcoming_pickups(limit))
    elif command == "next":
        result = asyncio.run(get_next_pickup())
    elif command == "opt-in":
        if len(sys.argv) < 3:
            print("Error: event_id required", file=sys.stderr)
            sys.exit(1)
        result = asyncio.run(opt_in(sys.argv[2]))
    elif command == "opt-out":
        if len(sys.argv) < 3:
            print("Error: event_id required", file=sys.stderr)
            sys.exit(1)
        result = asyncio.run(opt_out(sys.argv[2]))
    elif command in ("special", "featured"):
        result = asyncio.run(get_special_categories())
    elif command == "cost":
        if len(sys.argv) < 3:
            print("Error: event_id required", file=sys.stderr)
            sys.exit(1)
        result = asyncio.run(get_estimated_cost(sys.argv[2]))
    else:
        print(f"Unknown command: {command}", file=sys.stderr)
        sys.exit(1)

    print_json(result)


if __name__ == "__main__":
    main()
