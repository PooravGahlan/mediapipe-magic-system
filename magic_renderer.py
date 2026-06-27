"""
Mystic Dual-Hand Spell Shield
Advanced Magic Renderer

Part 1:
- Core renderer system
- Spell management
- Smooth animation
- Shield scaling
- Glow utilities
"""

import cv2
import math
import time
import numpy as np

from shield_effects import ShieldEffects
from spell_effects import SpellEffects


class MagicRenderer:


    def __init__(self):

        # Current selected spell

        self.current_spell = "Arcane Shield"


        self.spell_color = (
            255,
            0,
            255
        )


        # Shield size

        self.radius = 80

        self.target_radius = 80



        # Animation values

        self.rotation = 0.0

        self.pulse = 0.0



        # Hand storage

        self.hands = []



        # External effects

        self.effects = ShieldEffects()

        self.spell_fx = SpellEffects()



        self.last_time = time.time()



        # Spell energy

        self.energy = 100.0

        self.cooldown = 0.0



        # Extra animation

        self.wave_offset = 0.0

        self.flash = 0.0





    # ==================================================
    # Utility
    # ==================================================


    def lerp(
            self,
            a,
            b,
            t
    ):

        return a + (b-a)*t





    def clamp(
            self,
            value,
            minimum,
            maximum
    ):

        return max(
            minimum,
            min(
                value,
                maximum
            )
        )





    # ==================================================
    # Spell Switching
    # ==================================================


    def set_spell(
            self,
            spell
    ):


        self.current_spell = spell.name


        self.spell_color = spell.color



        self.flash = 1.0



        print(
            "MAGIC CHANGED:",
            self.current_spell
        )





    # ==================================================
    # Animation Update
    # ==================================================


    def update(
            self,
            hands
    ):


        self.hands = hands



        self.effects.update()

        self.spell_fx.update()



        self.rotation += 0.055

        self.pulse += 0.12

        self.wave_offset += 0.08



        self.flash *= 0.94



        # ----------------------------------
        # Shield size from hand distance
        # ----------------------------------


        if len(hands) == 2:


            h1 = hands[0][0]

            h2 = hands[1][0]



            distance = math.sqrt(

                (h2[0]-h1[0])**2 +

                (h2[1]-h1[1])**2

            )



            self.target_radius = (

                distance * 500

            )



            self.target_radius = self.clamp(

                self.target_radius,

                70,

                330

            )


        else:


            self.target_radius = 70





        # Smooth resize

        self.radius = self.lerp(

            self.radius,

            self.target_radius,

            0.08

        )





    # ==================================================
    # Glow Circle
    # ==================================================


    def glow_circle(
            self,
            frame,
            center,
            radius,
            color,
            thickness=2
    ):


        overlay = frame.copy()



        cv2.circle(

            overlay,

            center,

            int(radius),

            color,

            thickness,

            cv2.LINE_AA

        )



        cv2.addWeighted(

            overlay,

            0.35,

            frame,

            0.65,

            0,

            frame

        )





    # ==================================================
    # Glow Line
    # ==================================================


    def glow_line(
            self,
            frame,
            p1,
            p2,
            color,
            thickness=2
    ):


        overlay = frame.copy()



        cv2.line(

            overlay,

            p1,

            p2,

            color,

            thickness,

            cv2.LINE_AA

        )



        cv2.addWeighted(

            overlay,

            0.4,

            frame,

            0.6,

            0,

            frame

        )
        
        # ==================================================
    # Hexagonal Barrier
    # ==================================================

    def draw_hexagon(
            self,
            frame,
            center,
            radius,
            angle
    ):


        points = []


        for i in range(6):

            a = angle + i * math.pi / 3


            x = int(
                center[0] +
                math.cos(a) *
                radius
            )


            y = int(
                center[1] +
                math.sin(a) *
                radius
            )


            points.append(
                [x, y]
            )



        points = np.array(
            points,
            np.int32
        )



        cv2.polylines(

            frame,

            [points],

            True,

            (255,80,255),

            2,

            cv2.LINE_AA

        )





    # ==================================================
    # Energy Beam Between Hands
    # ==================================================

    def draw_beam(
            self,
            frame,
            p1,
            p2
    ):


        overlay = frame.copy()



        # Main beam

        cv2.line(

            overlay,

            p1,

            p2,

            (0,255,255),

            8,

            cv2.LINE_AA

        )



        # Moving energy particles

        for i in range(8):


            t = (

                (self.pulse+i)
                % 10

            ) / 10



            x = int(

                p1[0] +
                (p2[0]-p1[0])*t

            )


            y = int(

                p1[1] +
                (p2[1]-p1[1])*t

            )


            cv2.circle(

                overlay,

                (x,y),

                5,

                (255,255,255),

                -1,

                cv2.LINE_AA

            )



        cv2.addWeighted(

            overlay,

            0.45,

            frame,

            0.55,

            0,

            frame

        )





    # ==================================================
    # Shield Surface Waves
    # ==================================================

    def draw_surface_waves(
            self,
            frame,
            center,
            radius
    ):


        for i in range(7):


            wave_radius = (

                radius +

                math.sin(
                    self.pulse+i
                )*15

            )


            cv2.circle(

                frame,

                center,

                int(wave_radius),

                (50,180,255),

                1,

                cv2.LINE_AA

            )





    # ==================================================
    # Shield Core
    # ==================================================

    def draw_core(
            self,
            frame,
            center
    ):


        core = (

            14 +

            math.sin(
                self.pulse
            ) * 6

        )



        self.glow_circle(

            frame,

            center,

            core,

            (255,255,255),

            -1

        )



        cv2.circle(

            frame,

            center,

            6,

            (255,255,255),

            -1,

            cv2.LINE_AA

        )





    # ==================================================
    # Main Renderer
    # ==================================================

    def render(
            self,
            frame
    ):
    

        if len(self.hands) != 2:

            return



        height, width = frame.shape[:2]



        h1 = self.hands[0][0]

        h2 = self.hands[1][0]



        p1 = (

            int(h1[0]*width),

            int(h1[1]*height)

        )



        p2 = (

            int(h2[0]*width),

            int(h2[1]*height)

        )



        center = (

            (p1[0]+p2[0])//2,

            (p1[1]+p2[1])//2

        )

        # Spell specific rendering

        if self.current_spell != "Arcane Shield":

            self.draw_spell_scene(
                frame,
                center,
                self.radius
            )

            return

        r = self.radius





        # Hand energy beam

        self.draw_beam(

            frame,

            p1,

            p2

        )





        # Outer shield aura

        self.glow_circle(

            frame,

            center,

            r+30,

            (255,0,255),

            8

        )





        # Rotating magic rings

        for i in range(6):


            ring = r - i*18


            if ring > 0:


                self.glow_circle(

                    frame,

                    center,

                    ring,

                    self.spell_color,

                    2

                )





        # Hex barriers


        self.draw_hexagon(

            frame,

            center,

            r,

            self.rotation

        )



        self.draw_hexagon(

            frame,

            center,

            r*0.65,

            -self.rotation

        )





        # Existing effects

        self.effects.draw_energy_arcs(

            frame,

            center,

            r

        )


        self.effects.draw_ripple(

            frame,

            center,

            r

        )





        # Surface energy

        self.draw_surface_waves(

            frame,

            center,

            r

        )





        # Radial energy lines

        for i in range(16):


            angle = (

                self.rotation +

                i*math.pi/8

            )


            x = int(

                center[0] +

                math.cos(angle)*r

            )


            y = int(

                center[1] +

                math.sin(angle)*r

            )



            cv2.line(

                frame,

                center,

                (x,y),

                (0,180,255),

                1,

                cv2.LINE_AA

            )





        # Core

        self.draw_core(

            frame,

            center

        )





        # Spell effects

        self.draw_spell_effect(

            frame,

            center,

            r

        )
    def draw_spell_scene(
        self,
        frame,
        center,
        r
):

        if self.current_spell == "Energy Blast":

            for i in range(5):

                size = int(
                r*0.2+i*20
            )

            cv2.circle(
                frame,
                center,
                size,
                (0,255,255),
                3,
                cv2.LINE_AA
            )


        elif self.current_spell == "Portal Gate":

            for i in range(10):

                angle = (
                self.rotation+i
            )

            x = int(
                center[0]+
                math.cos(angle)*r
            )

            y = int(
                center[1]+
                math.sin(angle)*r
            )

            cv2.line(
                frame,
                center,
                (x,y),
                (180,0,255),
                2
            )


        elif self.current_spell == "Lightning Field":

            import random

            for i in range(20):

                x = center[0]+random.randint(-r,r)
                y = center[1]+random.randint(-r,r)

                cv2.line(
                    frame,
                    center,
                    (x,y),
                    (255,255,0),
                    2
                )
        elif self.current_spell == "Phoenix Flame":

            for i in range(30):

                angle = (
                    self.rotation+
                    i*0.2
            )

            x=int(
                center[0]+
                math.cos(angle)*r
            )

            y=int(
                center[1]+
                math.sin(angle)*r
            )

            cv2.circle(
                frame,
                (x,y),
                6,
                (0,100,255),
                -1
            )
        
        # ==================================================
    # Spell Effects Dispatcher
    # ==================================================

    def draw_spell_effect(
            self,
            frame,
            center,
            r
    ):

        if self.current_spell == "Energy Blast":

            self.draw_energy_blast(
                frame,
                center,
                r
            )


        elif self.current_spell == "Portal Gate":

            self.draw_portal(
                frame,
                center,
                r
            )


        elif self.current_spell == "Lightning Field":

            self.draw_lightning(
                frame,
                center,
                r
            )


        elif self.current_spell == "Phoenix Flame":

            self.draw_phoenix(
                frame,
                center,
                r
            )


        elif self.current_spell == "Healing Aura":

            self.draw_healing(
                frame,
                center,
                r
            )


        elif self.current_spell == "Pulse Wave":

            self.draw_pulse_wave(
                frame,
                center,
                r
            )


        elif self.current_spell == "Energy Explosion":

            self.draw_energy_explosion(
                frame,
                center,
                r
            )


    # ==================================================
    # Energy Blast Effect
    # ==================================================

    def draw_energy_blast(
            self,
            frame,
            center,
            r
    ):

        pulse = int(
            25 + math.sin(self.pulse)*10
        )


        for i in range(5):

            cv2.circle(
                frame,
                center,
                pulse + i*15,
                (0,255,255),
                2,
                cv2.LINE_AA
            )


        cv2.circle(
            frame,
            center,
            15,
            (255,255,255),
            -1,
            cv2.LINE_AA
        )


    # ==================================================
    # Portal Gate Effect
    # ==================================================

    def draw_portal(
            self,
            frame,
            center,
            r
    ):

        for i in range(8):

            radius = (
                r*0.5 + i*8 +
                math.sin(self.pulse + i)*5
            )


            cv2.circle(
                frame,
                center,
                int(radius),
                (180,0,255),
                2,
                cv2.LINE_AA
            )


        cv2.circle(
            frame,
            center,
            int(r*0.3),
            (10,10,20),
            -1
        )


    # ==================================================
    # Lightning Field Effect
    # ==================================================

    def draw_lightning(
            self,
            frame,
            center,
            r
    ):

        import random


        for i in range(12):

            x = center[0] + random.randint(
                -r,
                r
            )

            y = center[1] + random.randint(
                -r,
                r
            )


            cv2.line(
                frame,
                center,
                (x, y),
                (255,255,0),
                2,
                cv2.LINE_AA
            )


    # ==================================================
    # Phoenix Flame Effect
    # ==================================================

    def draw_phoenix(
            self,
            frame,
            center,
            r
    ):

        for i in range(20):

            angle = (
                self.rotation +
                i*math.pi/10
            )


            x = int(
                center[0] +
                math.cos(angle)*r
            )


            y = int(
                center[1] +
                math.sin(angle)*r
            )


            cv2.circle(
                frame,
                (x, y),
                5,
                (0,120,255),
                -1,
                cv2.LINE_AA
            )


    # ==================================================
    # Healing Aura Effect
    # ==================================================

    def draw_healing(
            self,
            frame,
            center,
            r
    ):

        for i in range(5):

            cv2.circle(
                frame,
                center,
                int(r*0.4 + i*15),
                (0,255,100),
                2,
                cv2.LINE_AA
            )


    # ==================================================
    # Pulse Wave Effect
    # ==================================================

    def draw_pulse_wave(
            self,
            frame,
            center,
            r
    ):

        wave = (self.pulse * 20) % r


        cv2.circle(
            frame,
            center,
            int(wave + 30),
            (255,120,0),
            3,
            cv2.LINE_AA
        )


    # ==================================================
    # Energy Explosion Effect
    # ==================================================

    def draw_energy_explosion(
            self,
            frame,
            center,
            r
    ):

        wave = (self.pulse * 25) % r

        cv2.circle(
            frame,
            center,
            int(wave + 40),
            (255, 255, 0),
            4,
            cv2.LINE_AA
        )

        cv2.circle(
            frame,
            center,
            int(wave + 60),
            (255, 150, 0),
            4,
            cv2.LINE_AA
        )

        cv2.circle(
            frame,
            center,
            int(wave + 80),
            (255, 0, 0),
            4,
            cv2.LINE_AA
        )

