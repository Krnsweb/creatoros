def _safe_div(numerator: float, denominator: float) -> float:
    """Divide without crashing on zero — returns 0.0 if denominator is 0."""
    return numerator / denominator if denominator else 0.0


def compute_engagement_rate(posts: list[dict], followers: int) -> float:
    """P1: average (likes + comments) per post, as a % of followers.
    The headline 'how much does this audience react' number."""
    if not posts or not followers:
        return 0.0
    rates = [
        _safe_div(p.get("like_count", 0) + p.get("comments_count", 0), followers) * 100
        for p in posts
    ]
    return round(_safe_div(sum(rates), len(rates)), 2)


def compute_avg_reach_per_post(posts: list[dict]) -> float:
    """P3: average number of unique accounts that saw each post."""
    if not posts:
        return 0.0
    reaches = [p.get("reach", 0) for p in posts]
    return round(_safe_div(sum(reaches), len(reaches)), 0)


def compute_avg_reach_rate(posts: list[dict], followers: int) -> float:
    """P4: reach as a % of followers. Over 100% means content escaped
    the follower base (the algorithm pushed it to non-followers) — a strong signal."""
    if not posts or not followers:
        return 0.0
    rates = [_safe_div(p.get("reach", 0), followers) * 100 for p in posts]
    return round(_safe_div(sum(rates), len(rates)), 2)


def compute_avg_saves_rate(posts: list[dict], followers: int) -> float:
    """P5: saves per post as a % of followers. Saves = 'I want to come back
    to this' — the strongest intent signal on Instagram."""
    if not posts or not followers:
        return 0.0
    rates = [_safe_div(p.get("saved", 0), followers) * 100 for p in posts]
    return round(_safe_div(sum(rates), len(rates)), 3)


def compute_avg_shares_rate(posts: list[dict], followers: int) -> float:
    """P6: shares per post as a % of followers. Shares = organic reach
    multiplier — content the audience spreads for you."""
    if not posts or not followers:
        return 0.0
    rates = [_safe_div(p.get("shares", 0), followers) * 100 for p in posts]
    return round(_safe_div(sum(rates), len(rates)), 3)


def compute_video_view_rate(posts: list[dict]) -> float:
    """P8: for video/reel posts, views as a % of reach.
    Measures whether people actually watch vs scroll past."""
    video_posts = [p for p in posts if p.get("media_type") in ("VIDEO", "REEL")]
    if not video_posts:
        return 0.0
    rates = [
        _safe_div(p.get("video_views", 0), p.get("reach", 0)) * 100
        for p in video_posts
    ]
    return round(_safe_div(sum(rates), len(rates)), 1)


def compute_comment_quality(posts: list[dict]) -> int:
    """P7: 0–100 score proxying comment substance via comment-to-like ratio.
    A high ratio suggests real conversation, not just passive likes.
    (Real version later uses NLP on actual comment text.)"""
    if not posts:
        return 0
    ratios = []
    for p in posts:
        likes = p.get("like_count", 0)
        comments = p.get("comments_count", 0)
        ratios.append(_safe_div(comments, likes + comments))
    avg_ratio = _safe_div(sum(ratios), len(ratios))
    # A 5% comment-to-engagement ratio is excellent → maps to ~100
    score = min(100, round(avg_ratio * 100 * 20))
    return score


def compute_performance(posts: list[dict], followers: int) -> dict:
    """Run all available performance metrics. Returns a dict matching
    the performance columns in creator_intelligence.
    (engagement_percentile and story_completion need extra data — added later.)"""
    return {
        "engagement_rate": compute_engagement_rate(posts, followers),
        "avg_reach_per_post": compute_avg_reach_per_post(posts),
        "avg_reach_rate": compute_avg_reach_rate(posts, followers),
        "avg_saves_rate": compute_avg_saves_rate(posts, followers),
        "avg_shares_rate": compute_avg_shares_rate(posts, followers),
        "comment_quality": compute_comment_quality(posts),
        "video_view_rate": compute_video_view_rate(posts),
    }