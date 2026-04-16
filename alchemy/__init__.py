# Expose create_air but NOT create_earth (pedagogical: partial interface)
from alchemy.elements import create_air  # noqa: F401

# Expose potions (distillation_1 uses these)
from alchemy.potions import healing_potion as heal  # noqa: F401
from alchemy.potions import strength_potion  # noqa: F401

# Expose transmutation (transmutation_2 uses this)
from alchemy.transmutation.recipes import lead_to_gold  # noqa: F401
