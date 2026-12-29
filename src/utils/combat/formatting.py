"""Combat Formatting Utils"""

import os

from discord import Embed

from constants.colors import ANSI_WRAPPER
from utils.combat.types import ENCOUNTER_TYPE, BINNED_ENCOUNTER_TYPE
from utils.logging import get_logger

LOGGER = get_logger(os.path.basename(__file__))

###############
# Embed Utils #
###############


def bin_encounter_by_initiative(encounter: ENCOUNTER_TYPE) -> BINNED_ENCOUNTER_TYPE:
    """Organize combat into initiative bins. e.g. { 10: [Character, Character], ... }

    Args:
        encounter (`ENCOUNTER_TYPE`): Data to organize

    Returns:
        `BINNED_ENCOUNTER_TYPE`: Binned encounter data
    """
    binned_data: BINNED_ENCOUNTER_TYPE = dict()
    for character in encounter:
        i = character.initiative
        if i not in binned_data.keys():
            binned_data[i] = list()
        binned_data[i].append(character)
    return binned_data


def sort_binned_encounter(binned_encounter: BINNED_ENCOUNTER_TYPE) -> BINNED_ENCOUNTER_TYPE:
    """Sort binned encounter by initiative, descending.
    `None` should be at the bottom of the order, representing characters without initiative

    Args:
        binned_encounter (`BINNED_ENCOUNTER_TYPE`): Encounter data binned by initiative

    Returns:
        `BINNED_ENCOUNTER_TYPE`: Encounter data sorted by initiative
    """
    # lambda treats `None` as zero for comparisons
    return dict(sorted(binned_encounter.items(), key=lambda item: item[0] if item[0] is not None else 0, reverse=True))


def get_structured_encounter(binned_encounter: BINNED_ENCOUNTER_TYPE) -> Embed:
    """Get encounter embed structured with fields

    Args:
        binned_encounter (`BINNED_ENCOUNTER_TYPE`): Encounter data binned by initiative

    Returns:
        `Embed`: Formatted embed
    """
    embed = Embed(title="Combat")
    # For each initiative bin,
    # format character strings and add embed field
    for initiative, characters in binned_encounter.items():
        body = ""
        for c in characters:
            body += c.to_string()

        value = ANSI_WRAPPER.substitute(body=body)

        embed.add_field(name=initiative, value=value, inline=False)
    return embed


def get_text_encounter(binned_encounter: BINNED_ENCOUNTER_TYPE) -> Embed:
    """Get encounter embed as text description

    Args:
        binned_encounter (`BINNED_ENCOUNTER_TYPE`): Encounter data binned by initiative

    Returns:
        `Embed`: Formatted embed
    """
    # For each initiative bin,
    # format character strings and add to embed description
    description = ""
    for initiative, characters in binned_encounter.items():
        # If character has an initiative, format them appropriately
        if initiative:
            body = f"{initiative} "
            for i, c in enumerate(characters):
                body += f"{(' ' * (2 - len(str(initiative)))) if i == 0 else (' ' * 3)}{c.to_string()}\n"
        # Otherwise, list characters without initiative at the end
        else:
            body = f"{initiative}\n"
            for c in characters:
                body += f"{c.to_string()}\n"
        description += body
    description = ANSI_WRAPPER.substitute(body=description)
    return Embed(title="Combat", description=description)


def get_encounter_embed(encounter: ENCOUNTER_TYPE, as_text: bool = False) -> Embed:
    """Format encounter data as a Discord embed

    Args:
        encounter (`ENCOUNTER_TYPE`): Encounter to format
        as_text (`bool`, optional): Should format as text. Defaults to False.

    Returns:
        `Embed`: Formatted embed
    """
    # Bin by initiative
    binned_encounter = bin_encounter_by_initiative(encounter)

    # Sort by initiative
    sorted_encounter = sort_binned_encounter(binned_encounter)

    if as_text:
        # Format initiative as a code block in the embed description
        return get_text_encounter(sorted_encounter)
    else:
        # Format initiative as a embed field for each turn
        return get_structured_encounter(sorted_encounter)
