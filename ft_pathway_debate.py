# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    ft_pathway_debate.py                               :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 07:42:46 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 07:42:47 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

from alchemy.transmutation import (
    lead_to_gold,
    stone_to_gem,
    philosophers_stone,
    elixir_of_life
    )
import alchemy.transmutation


class ImportsError(Exception):
    def __init__(self, details: str | None = None) -> None:
        message = details
        super().__init__(message)


def main():
    try:
        print("=== Pathway Debate Mastery ===\n")
        print("Testing Absolute Imports (from basic.py):")
        try:
            print(f"lead_to_gold(): {lead_to_gold()}")
            print(f"stone_to_gem(): {stone_to_gem()}")
        except (AttributeError, ImportError):
            raise ImportsError("There is a problem with absolute imports")
        print("\nTesting Relative Imports (from advanced.py):")
        try:
            print(f"philosophers_stone(): {philosophers_stone()}")
            print(f"elixir_of_life(): {elixir_of_life()}")
        except (AttributeError, ImportError):
            raise ImportsError("There is a problem with relative imports")
        print("\nTesting Package Access:")
        try:
            print(f"alchemy.transmutation.lead_to_gold():"
                  f"{alchemy.transmutation.lead_to_gold()}")
            print(f"alchemy.transmutation.philosophers_stone():"
                  f"{alchemy.transmutation.philosophers_stone()}")
            print("\nBoth pathways work! Absolute: clear, Relative: concise")
        except (AttributeError, ImportError):
            raise ImportsError("There is a problem with package imports")
    except ImportsError as e:
        print(e)


if __name__ == "__main__":
    main()
