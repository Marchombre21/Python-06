def healing_potion():
    from .elements import create_fire, create_water
    return f"Healing potion brewed with {create_fire()} and {create_water()}"


def strength_potion():
    from .elements import create_fire, create_earth
    return f"Strength potion brewed with {create_earth()} and {create_fire()}"


def invisibility_potion():
    from .elements import create_air, create_water
    return f"Invisibility potion brewed with {create_air()} and"\
           f"{create_water()}"


def wisdom_potion():
    from . import elements
    return f"Wisdom potion brewed with all elements:"\
           f"{elements.create_air()} {elements.create_water()}"\
           f"{elements.create_fire()} {elements.create_earth()}"
