"""
spell_engine.py

Spell management system for Mystic Dual-Hand Spell Shield.
"""

from dataclasses import dataclass
import time


@dataclass
class Spell:

    name: str
    description: str
    color: tuple
    cooldown: float
    power: int



class SpellEngine:


    def __init__(self):

        self.spells = {

            1: Spell(
                "Arcane Shield",
                "Dual hand protection barrier",
                (255,0,255),
                1.0,
                100
            ),


            2: Spell(
                "Energy Blast",
                "Concentrated palm attack",
                (0,255,255),
                2.0,
                90
            ),


            3: Spell(
                "Portal Gate",
                "Dimensional energy circle",
                (255,100,0),
                5.0,
                80
            ),


            4: Spell(
                "Lightning Field",
                "Electric storm energy",
                (255,255,0),
                3.0,
                95
            ),


            5: Spell(
                "Healing Aura",
                "Regeneration field",
                (0,255,100),
                4.0,
                70
            ),


            6: Spell(
                "Gravity Pulse",
                "Force shockwave",
                (100,0,255),
                3.5,
                85
            ),


            7: Spell(
                "Phoenix Flame",
                "Fire energy",
                (0,120,255),
                3.0,
                90
            ),


            8: Spell(
                "Void Sphere",
                "Dark energy field",
                (50,0,100),
                6.0,
                100
            ),


            9: Spell(
                "Ultimate Nova",
                "Maximum energy release",
                (255,255,255),
                10.0,
                100
            )

        }


        self.active_spell = self.spells[1]


        self.last_cast = 0


        self.mana = 100



    def select_spell(self,key):

        if key in self.spells:

            self.active_spell = self.spells[key]

            return True

        return False



    def can_cast(self):

        current=time.time()

        return (
            current-self.last_cast
            >
            self.active_spell.cooldown
        )



    def cast(self):

        if self.can_cast():

            self.last_cast=time.time()

            self.mana-=5

            if self.mana < 0:
                self.mana=0

            return True


        return False



    def recharge(self):

        if self.mana < 100:

            self.mana += 0.05



    def get_name(self):

        return self.active_spell.name



    def get_power(self):

        return self.active_spell.power