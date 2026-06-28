def compute_audience_quality(engagement_rate: float, followers: int, follower_following_ratio: float = None) -> dict:
    """Q1-Q3: estimate fake followers + overall credibility.
    Heuristic: real audiences engage at expected rates for their size.
    Suspiciously low engagement for the follower count suggests inflated/fake followers."""

    expected_er = _expected_engagement_for_size(followers)
    if expected_er > 0:
        ratio = engagement_rate / expected_er
    else:
        ratio = 1.0

    # If actual engagement is far below expected, estimate higher fake %
    if ratio >= 1.0:
        fake_est = 2.0  # healthy, minimal fakes
    elif ratio >= 0.6:
        fake_est = 8.0
    elif ratio >= 0.3:
        fake_est = 20.0
    else:
        fake_est = 40.0

    credibility = round(max(0, min(100, 100 - fake_est * 1.5)))

    return {
        "fake_follower_est": round(fake_est, 1),
        "credibility_score": credibility,
    }


def _expected_engagement_for_size(followers: int) -> float:
    """Typical engagement rates decline as accounts grow.
    These are rough industry benchmarks."""
    if followers < 10_000:
        return 6.0
    elif followers < 50_000:
        return 4.5
    elif followers < 200_000:
        return 3.0
    elif followers < 1_000_000:
        return 2.0
    else:
        return 1.5