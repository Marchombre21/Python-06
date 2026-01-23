# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_sacred_scroll.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 07:42:57 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 07:42:57 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

import alchemy


class ImportsError(Exception):
    def __init__(self, details: str | None = None) -> None:
        message = details
        super().__init__(message)


def main():
    print("\n=== Sacred Scroll Mastery ===")
    try:
        print("\nTesting direct module access:")
        print("alchemy.elements.create_water():",
              alchemy.elements.create_water())
        print("alchemy.elements.create_fire():",
              alchemy.elements.create_fire())
        print("alchemy.elements.create_air():",
              alchemy.elements.create_air())
        print("alchemy.elements.create_earth():",
              alchemy.elements.create_earth())
        print("\nTesting package-level access (controlled by __init__.py):")
        print("alchemy.create_water():", alchemy.create_water())
        print("alchemy.create_fire():", alchemy.create_fire())
        try:
            print("alchemy.create_air():", end=" ")
            print(alchemy.create_air())
        except AttributeError:
            print(ImportsError("Attribute error - not exposed"))
        try:
            print("alchemy.create_earth():", end=" ")
            print(alchemy.create_earth())
        except AttributeError:
            print(ImportsError("Attribute error - not exposed"))
    except AttributeError:
        print(ImportsError("Attribute error - not exposed"))
    print("\nPackage metadata:")
    print(f"Version: {alchemy.__version__}")
    print(f"Author: {alchemy.__author__}")


if __name__ == "__main__":
    main()
