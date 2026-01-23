# ****************************************************************************#
#                                                                             #
#                                                         :::      ::::::::   #
#    basic.py                                           :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#    By: bfitte <bfitte@student.42lyon.fr>          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#    Created: 2026/01/23 07:50:24 by bfitte            #+#    #+#             #
#    Updated: 2026/01/23 07:50:25 by bfitte           ###   ########lyon.fr   #
#                                                                             #
# ****************************************************************************#

from alchemy.elements import create_fire, create_earth


def lead_to_gold():
    return f"Lead transmuted to gold using {create_fire()}"


def stone_to_gem():
    return f"Stone transmuted to gem using {create_earth()}"
