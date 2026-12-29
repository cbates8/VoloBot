"""Character string templates"""

from string import Template
from dataclasses import dataclass
from constants.colors import NORMAL_WRAPPER, RED_WRAPPER, GREY_WRAPPER

PC_TEMPLATE = Template("- $name $hp [$ac AC] $conditions\n")
NPC_TEMPLATE = Template("- $name $hp $conditions\n")
CONDITION_TEMPLATE = Template("$name $duration")
PC_HP_TEMPLATE = Template("<$current/$max HP>")


@dataclass
class HpConfig:
    display: str
    wrapper: Template


NPC_HP_CONFIG = {
    "healthy": HpConfig(display="<😁>", wrapper=NORMAL_WRAPPER),
    "bloodied": HpConfig(display="<🥵>", wrapper=RED_WRAPPER),
    "dead": HpConfig(display="<💀>", wrapper=GREY_WRAPPER),
    None: HpConfig(display="", wrapper=NORMAL_WRAPPER),
}
