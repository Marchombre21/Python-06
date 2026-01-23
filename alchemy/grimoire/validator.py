# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    validator.py                                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 10:11:16 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 10:11:17 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

def validate_ingredients(ingredients: str) -> str:
    result = 0
    for ingredient in ingredients.split():
        if ingredient in ["fire", "water", "air", "earth"]:
            result += 1
    return f"{ingredients} - VALID" if result == len(ingredients.split())\
           else f"{ingredients} - INVALID"
