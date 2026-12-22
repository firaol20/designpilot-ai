# Design Brief — Food Delivery Restaurant Listing

> Benchmark task: *"Create a restaurant listing screen for a food delivery app."*
> Condition: **with DesignPilot skill**.

## Objective

Restaurant discovery screen for "Forkful", a food delivery app. Nearby restaurants with ratings, delivery time, cuisine, promo badges; working search + cuisine filters over mock data.

## Users

- **Primary user:** Hungry phone user deciding what to order — often distracted, time-pressured, low patience.
- **Context:** Mobile, one-handed, on wifi/data; decision in <30 seconds.
- **User goal:** Find an appealing, fast, well-rated option nearby.

## Primary Goal

Get the user to tap a restaurant. Cards must communicate appetite appeal + trust (rating, time, distance) in one glance.

## Scope

**In scope:** Location header, search input, cuisine filter chips (functional), restaurant cards (image/illustration, name, cuisine, rating, time, distance, promo badge, price tier), bottom tab nav, empty-filter state, skeleton loading simulation.

**Out of scope:** Restaurant detail pages, cart, checkout, real maps, real images.

## Key Interactions

| Action | Trigger | Feedback |
|---|---|---|
| Search | Type in field | Filters list live |
| Filter cuisine | Chip tap | List filters; active chip styled |
| Clear filters | "Clear" in empty state | Resets search+filter |
| Select restaurant | Card tap | Card press feedback (visual only) |

## Information Priority

1. Restaurant identity + cuisine (what is it)
2. Rating + delivery time + distance (can I trust it / how fast)
3. Promo badge (deal or not)
4. Price tier (affordability signal)

## Constraints

- Mobile-first phone (390px); bottom tab navigation.
- 8–12 mock restaurants with realistic variety.
- Search AND filters must actually work on mock data.
- SVG/illustrated food visuals acceptable (no external images).

## Success Criteria

- [ ] Cards scannable: name, rating, time, cuisine, price tier visible
- [ ] Search + cuisine filters work together on mock data
- [ ] Empty state when filters return nothing, with recovery path
- [ ] Promo badges present but not overwhelming
- [ ] Location context visible
- [ ] Bottom nav with active state
- [ ] Loading skeletons on initial render
- [ ] ≥44px touch targets; AA contrast; no horizontal overflow

## Assumptions

- Delivery location "Downtown" is fixed context.
- 10 restaurants across cuisines: pizza, sushi, burgers, tacos, thai, indian, salad, bakery, ramen, mediterranean.
- Ratings 3.8–4.9, times 15–45min, distances 0.5–3.2mi.
