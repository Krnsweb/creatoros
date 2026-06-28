def compute_demographics(audience_age: dict, audience_gender: dict, online_hours: dict) -> dict:
    """D1-D3: normalize the demographic data Instagram returns.
    audience_age = {'18-24': 38.1, '25-34': 41.2, ...}
    audience_gender = {'male': 42.0, 'female': 58.0}
    online_hours = {'Mon': {20: 0.9, 21: 0.8}, ...}  (relative activity by day/hour)
    """
    peak = _find_peak_hour(online_hours)
    return {
        "age_distribution": {k: round(v, 1) for k, v in audience_age.items()},
        "gender_split": {k: round(v, 1) for k, v in audience_gender.items()},
        "peak_hours": peak,
    }


def _find_peak_hour(online_hours: dict) -> dict:
    """Find the single day+hour with the highest audience activity."""
    best_day, best_hour, best_val = None, None, -1.0
    for day, hours in online_hours.items():
        for hour, activity in hours.items():
            if activity > best_val:
                best_day, best_hour, best_val = day, hour, activity
    if best_day is None:
        return {}
    return {"day": best_day, "hour": best_hour}