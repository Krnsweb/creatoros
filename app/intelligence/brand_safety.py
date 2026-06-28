COMMERCIAL_SIGNALS = [
    "use code", "link in bio", "discount", "unboxing",
    "gifted", "shop now", "buy now", "available at",
    "new launch", "collab", "in collaboration",
]

DISCLOSURE_KEYWORDS = [
    "#ad", "#sponsored", "#paidpartnership",
    "#collab", "#gifted", "#prreview", "paid partnership",
]


def compute_asci_score(posts: list[dict]) -> dict:
    """S1: scan captions for commercial posts and check ASCI disclosure compliance.
    Returns a 0-100 score (% of brand posts properly disclosed) plus details.

    Each post needs: {'id': ..., 'caption': '...'}.
    """
    brand_posts = []
    compliant = 0
    violations = []

    for post in posts:
        caption = (post.get("caption") or "").lower()

        # Step 1: is this a commercial post?
        if not any(signal in caption for signal in COMMERCIAL_SIGNALS):
            continue  # not commercial — skip it

        brand_posts.append(post)

        # Step 2: was it disclosed near the top (first 3 lines)?
        first_lines = " ".join(caption.split("\n")[:3])
        if any(kw in first_lines for kw in DISCLOSURE_KEYWORDS):
            compliant += 1
        else:
            violations.append({
                "id": post.get("id"),
                "snippet": caption[:120],
            })

    total = len(brand_posts)
    score = round((compliant / total) * 100) if total else 100

    return {
        "score": score,
        "total_brand_posts": total,
        "compliant": compliant,
        "violations": violations,
    }


def compute_sponsorship_freq(posts: list[dict]) -> float:
    """S2: what fraction of recent posts are commercial. Too high = the
    audience is over-marketed-to (ad fatigue), which dilutes brand impact."""
    if not posts:
        return 0.0
    commercial = 0
    for post in posts:
        caption = (post.get("caption") or "").lower()
        if any(signal in caption for signal in COMMERCIAL_SIGNALS):
            commercial += 1
    return round(commercial / len(posts) * 100, 1)


def compute_brand_safety(posts: list[dict]) -> dict:
    """Run brand safety metrics. Returns a dict matching the
    brand-safety columns in creator_intelligence."""
    asci = compute_asci_score(posts)
    return {
        "asci_score": asci["score"],
        "asci_violations": len(asci["violations"]),
        "sponsorship_freq": compute_sponsorship_freq(posts),
        # keep the detailed violations available for the API to surface
        "_violation_details": asci["violations"],
    }