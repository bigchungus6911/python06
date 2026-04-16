from elements import create_fire  # absolute: root-level module
from alchemy.potions import strength_potion  # absolute: package module
from ..elements import create_air  # relative: up to alchemy, then elements


def lead_to_gold() -> str:
    return (
        f"Recipe transmuting Lead to Gold:"
        f" brew '{create_air()}'"
        f" and '{strength_potion()}'"
        f" mixed with '{create_fire()}'"
    )
