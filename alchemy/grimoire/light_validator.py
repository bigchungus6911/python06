def validate_ingredients(ingredients: str) -> str:
    # Lazy import inside function breaks the circular dependency
    from alchemy.grimoire.light_spellbook import (
        light_spell_allowed_ingredients,
    )
    allowed = light_spell_allowed_ingredients()
    ing_lower = ingredients.lower()
    for item in allowed:
        if item in ing_lower:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
