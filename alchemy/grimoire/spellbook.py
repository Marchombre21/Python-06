# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    spellbook.py                                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 11:48:53 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 11:48:54 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#


def record_spell(spell_name: str, ingredients: str) -> str:
    """Central function of exercise. Normally I would put the import at the top
    of the file. But it could create an import error in case where I import
    from alchemy.grimoire directly. So, to avoid it, I import inside funciton
    so the files are loaded at the moment it is import.
    """
    from .validator import validate_ingredients
    result = validate_ingredients(ingredients)
    if result == f"{ingredients} - VALID":
        return f"Spell recorded: {spell_name} ({result})"
    elif result == f"{ingredients} - INVALID":
        return f"Spell rejected: {spell_name} ({result})"
    else:
        return "Et non!"
