def compute_growth(snapshots: list[dict]) -> dict:
    """T1-T2: follower growth + trend from historical snapshots.
    snapshots = [{'snapshot_date': '2026-05-01', 'followers': 98000}, ...]
    ordered oldest -> newest. Needs at least 2 to compute anything."""
    if len(snapshots) < 2:
        return {"weekly_growth_rate": 0.0, "trend_status": "Stable", "trend_velocity": 0.0}

    ordered = sorted(snapshots, key=lambda s: s["snapshot_date"])
    first = ordered[0]["followers"]
    last = ordered[-1]["followers"]
    weeks = max(1, len(ordered) - 1)  # assume ~1 snapshot/week

    total_growth_pct = ((last - first) / first * 100) if first else 0.0
    weekly_rate = total_growth_pct / weeks

    # Trend velocity: slope of a simple linear regression over the series
    velocity = _linear_slope([s["followers"] for s in ordered])

    if weekly_rate > 2.0:
        status = "Rising"
    elif weekly_rate > 0.2:
        status = "Stable"
    elif weekly_rate > -1.0:
        status = "Slowing"
    else:
        status = "Declining"

    return {
        "weekly_growth_rate": round(weekly_rate, 2),
        "trend_status": status,
        "trend_velocity": round(velocity, 1),
    }


def _linear_slope(values: list[float]) -> float:
    """Slope of best-fit line through the values (least squares).
    Positive = growing, negative = shrinking."""
    n = len(values)
    if n < 2:
        return 0.0
    xs = list(range(n))
    mean_x = sum(xs) / n
    mean_y = sum(values) / n
    num = sum((xs[i] - mean_x) * (values[i] - mean_y) for i in range(n))
    den = sum((xs[i] - mean_x) ** 2 for i in range(n))
    return num / den if den else 0.0