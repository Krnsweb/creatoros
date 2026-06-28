def compute_psychographic(audience_age: dict, content_categories: dict = None) -> dict:
    """PSY1-PSY4: infer generation, values, lifestyle, purchase intent
    from audience age + the creator's content mix."""
    generation = _generation_from_age(audience_age)
    return {
        "generation_profile": generation,
        "value_orientation": _value_orientation(generation),
        "lifestyle_clusters": content_categories or {},
        "purchase_intent": _purchase_intent(generation),
    }


def _generation_from_age(audience_age: dict) -> dict:
    """Map age brackets to generations."""
    gen_z = audience_age.get("13-17", 0) + audience_age.get("18-24", 0)
    millennial = audience_age.get("25-34", 0) + audience_age.get("35-44", 0)
    gen_x = audience_age.get("45-54", 0) + audience_age.get("55-64", 0)
    return {
        "gen_z": round(gen_z, 1),
        "millennial": round(millennial, 1),
        "gen_x": round(gen_x, 1),
    }


def _value_orientation(generation: dict) -> dict:
    """Rough inference: younger audiences skew progressive in surveys.
    A transparent placeholder until real signal data exists."""
    gen_z = generation.get("gen_z", 0)
    progressive = round(min(100, 30 + gen_z * 0.5), 1)
    return {
        "progressive": progressive,
        "traditional": round(100 - progressive, 1),
    }


def _purchase_intent(generation: dict) -> int:
    """0-100: millennials tend to have highest disposable-income purchase intent."""
    millennial = generation.get("millennial", 0)
    gen_z = generation.get("gen_z", 0)
    score = round(millennial * 0.7 + gen_z * 0.4)
    return min(100, score)