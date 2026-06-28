from datetime import datetime


def compute_content(posts: list[dict], creator_niche: str = None) -> dict:
    """C1-C2: posting consistency + niche purity.
    posts need 'timestamp' (ISO string) and optionally 'category'."""
    return {
        "consistency_score": _consistency(posts),
        "niche_purity": _niche_purity(posts, creator_niche),
    }


def _consistency(posts: list[dict]) -> int:
    """0-100: how regularly the creator posts. Even spacing = high score."""
    if len(posts) < 2:
        return 0
    times = sorted(
        datetime.fromisoformat(p["timestamp"].replace("Z", "+00:00"))
        for p in posts if p.get("timestamp")
    )
    if len(times) < 2:
        return 0
    gaps = [(times[i] - times[i - 1]).days for i in range(1, len(times))]
    avg_gap = sum(gaps) / len(gaps)
    if avg_gap == 0:
        return 100
    # Lower variance in gaps = more consistent
    variance = sum((g - avg_gap) ** 2 for g in gaps) / len(gaps)
    std = variance ** 0.5
    # Coefficient of variation -> score (less variation = higher)
    cv = std / avg_gap if avg_gap else 1
    score = max(0, round(100 * (1 - min(cv, 1))))
    return score


def _niche_purity(posts: list[dict], creator_niche: str) -> float:
    """0-100: what % of posts match the creator's stated niche.
    Needs each post to have a 'category'. If unavailable, returns None."""
    categorized = [p for p in posts if p.get("category")]
    if not categorized or not creator_niche:
        return None
    on_niche = sum(1 for p in categorized if p["category"].lower() == creator_niche.lower())
    return round(on_niche / len(categorized) * 100, 1)