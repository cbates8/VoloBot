"""Combat object Pydantic models"""

from pydantic import BaseModel
from typing import Literal
from constants.templates import CONDITION_TEMPLATE, PC_HP_TEMPLATE, PC_TEMPLATE, NPC_TEMPLATE, NPC_HP_CONFIG


class HitPoints(BaseModel):
    """Model representing character hit points"""

    current: int | None = None
    max: int | None = None
    temp: int | None = None
    hint: Literal["healthy", "bloodied", "dead"] | None = None


class Condition(BaseModel):
    """Model representing character conditions"""

    name: str | None = None
    duration: str | None = None


class Character(BaseModel):
    """Model representing a character"""

    name: str
    type: Literal["pc", "npc"]
    initiative: int | None = None
    hp: HitPoints | None = None
    ac: int | None = None
    conditions: list[Condition] | None = None

    def to_string(self: "Character") -> str:
        """Serialize the character object as a string"""
        # Conditions are the same regardless of character type
        conditions = ", ".join([CONDITION_TEMPLATE.substitute(name=cond.name, duration=cond.duration) for cond in self.conditions]) if self.conditions else None
        conditions = f"({conditions})" if conditions else ""

        # Handle HP and AC separately
        if self.type == "pc":
            hp = PC_HP_TEMPLATE.substitute(current=self.hp.current or "??", max=self.hp.max or "??") if self.hp else ""
            return PC_TEMPLATE.substitute(name=self.name, hp=hp, ac=self.ac or "??", conditions=conditions)
        else:
            hp_config = NPC_HP_CONFIG[self.hp.hint if self.hp else None]
            plain_str = NPC_TEMPLATE.substitute(name=self.name, hp=hp_config.display, conditions=conditions)
            return hp_config.wrapper.substitute(body=plain_str)
