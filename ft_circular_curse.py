# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_circular_curse.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 10:05:07 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 10:05:08 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import alchemy.grimoire


def main():
    try:
        print("\n=== Circular Curse Breaking ===\n")
        print("Testing ingredient validation:")
        print("validate_ingredients('fire air'):",
              alchemy.grimoire.validate_ingredients("fire air"))
        print("validate_ingredients('dragon scales'):",
              alchemy.grimoire.validate_ingredients("dragon scales"))
        print("\nTesting spell recording with validation:")
        print("record_spell('Fireball', 'fire air'):",
              alchemy.grimoire.record_spell("Fireball", "fire air"))
        print("record_spell('Dark Magic', 'shadow'):",
              alchemy.grimoire.record_spell("Dark Magic", "shadow"))
        print("\nTesting late import technique:")
        print("record_spell('Lightning', 'air'):",
              alchemy.grimoire.record_spell("Lightning", "air"))
        print("\nCircular dependency curse avoided using late imports!")
        print("All spells processed safely!")
    except (ImportError, AttributeError) as e:
        print(e)


if __name__ == "__main__":
    main()
