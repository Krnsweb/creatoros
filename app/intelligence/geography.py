from app.intelligence.india_cities import TIER_1_CITIES, TIER_2_CITIES, CITY_TO_STATE


def compute_tier_breakdown(audience_city: dict) -> dict:
    """G1: split audience into Tier 1 / 2 / 3 by city."""
    t1 = sum(pct for city, pct in audience_city.items() if city in TIER_1_CITIES)
    t2 = sum(pct for city, pct in audience_city.items() if city in TIER_2_CITIES)
    t3 = max(0.0, 100.0 - t1 - t2)
    return {"tier1": round(t1, 1), "tier2": round(t2, 1), "tier3": round(t3, 1)}


def compute_top_cities(audience_city: dict, n: int = 5) -> dict:
    """G2: the top N cities by audience share."""
    ranked = sorted(audience_city.items(), key=lambda kv: kv[1], reverse=True)
    return {city: round(pct, 1) for city, pct in ranked[:n]}


def compute_top_states(audience_city: dict, n: int = 5) -> dict:
    """G3: roll cities up into states."""
    state_totals: dict[str, float] = {}
    for city, pct in audience_city.items():
        state = CITY_TO_STATE.get(city)
        if state:
            state_totals[state] = state_totals.get(state, 0.0) + pct
    ranked = sorted(state_totals.items(), key=lambda kv: kv[1], reverse=True)
    return {state: round(pct, 1) for state, pct in ranked[:n]}


def compute_urban_index(audience_city: dict) -> float:
    """G4: 0–100 score of how metro-concentrated the audience is.
    Tier 1 fully urban, Tier 2 half-weight, Tier 3 contributes nothing."""
    tiers = compute_tier_breakdown(audience_city)
    index = tiers["tier1"] * 1.0 + tiers["tier2"] * 0.5
    return round(min(100.0, index), 1)


def compute_purchasing_power(audience_city: dict) -> dict:
    """G5: purchasing-power index (100 = national average) + a label.
    Metro-heavy audiences index higher."""
    tiers = compute_tier_breakdown(audience_city)
    # Tier 1 audiences have ~1.6x national avg spend power, tier 2 ~1.1x, tier 3 ~0.8x
    index = (tiers["tier1"] * 1.6 + tiers["tier2"] * 1.1 + tiers["tier3"] * 0.8) / 100 * 100
    index = round(index)

    if index >= 130:
        label = "Premium"
    elif index >= 105:
        label = "Above Average"
    elif index >= 90:
        label = "Average"
    else:
        label = "Value"

    return {"index": index, "label": label}


def compute_geography(audience_city: dict) -> dict:
    """Run all geography metrics at once. Returns a dict matching
    the geography columns in creator_intelligence."""
    tiers = compute_tier_breakdown(audience_city)
    pp = compute_purchasing_power(audience_city)
    return {
        "tier1_pct": tiers["tier1"],
        "tier2_pct": tiers["tier2"],
        "tier3_pct": tiers["tier3"],
        "top_cities": compute_top_cities(audience_city),
        "top_states": compute_top_states(audience_city),
        "urban_index": compute_urban_index(audience_city),
        "purchasing_power": pp["index"],
        "purchasing_label": pp["label"],
    }