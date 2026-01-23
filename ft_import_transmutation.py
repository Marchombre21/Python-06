# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_import_transmutation.py                         :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 07:43:09 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 07:43:09 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import alchemy


class ImportsError(Exception):
    def __init__(self, details: str | None = None) -> None:
        message = details
        super().__init__(message)


def main():
    print("\n=== Import Transmutation Mastery ===")
    try:
        print("\nMethod 1 - Full module import:")
        print("alchemy.elements.create_fire():",
              alchemy.elements.create_fire())
        print("\nMethod 2 - Specific function import:")
        from alchemy.elements import create_air
        print("alchemy.elements.create_air():", create_air())
        print("\nMethod 3 - Aliased import:")
        from alchemy.potions import healing_potion as heal
        print("heal():", heal())
        print("\nMethod 4 - Multiple imports:")
        from alchemy.elements import create_fire, create_earth
        from alchemy.potions import strength_potion
        print("create_earth():", create_earth())
        print("create_fire():", create_fire())
        print("strength_potion():", strength_potion())
    except AttributeError:
        print(ImportsError("Attribute error - not exposed"))
    print("\nAll import transmutation methods mastered!")
    print("\nPackage metadata:")
    print(f"Version: {alchemy.__version__}")
    print(f"Author: {alchemy.__author__}")


if __name__ == "__main__":
    main()
