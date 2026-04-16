from .dark_spellbook import dark_spell_allowed_ingredients  # circular!


def validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    ing_lower = ingredients.lower()
    for item in allowed:
        if item in ing_lower:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
