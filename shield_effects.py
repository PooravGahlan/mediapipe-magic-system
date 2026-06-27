"""
shield_effects.py

Extra cinematic shield effects.
"""

import cv2
import math
import random


class ShieldEffects:


    def __init__(self):

        self.arc_timer = 0
        self.ripple = 0



    def update(self):

        self.arc_timer += 0.15
        self.ripple += 0.08



    # -----------------------------
    # Electric shield arcs
    # -----------------------------

    def draw_energy_arcs(
            self,
            frame,
            center,
            radius
    ):

        points=[]


        for i in range(14):

            angle = (
                self.arc_timer +
                i * math.pi/7
            )


            r = radius + random.randint(
                -5,
                5
            )


            x=int(
                center[0]+
                math.cos(angle)*r
            )

            y=int(
                center[1]+
                math.sin(angle)*r
            )


            points.append(
                (x,y)
            )


        for i in range(
            len(points)-1
        ):

            cv2.line(
                frame,
                points[i],
                points[i+1],
                (255,255,100),
                1,
                cv2.LINE_AA
            )



    # -----------------------------
    # Energy ripple impact
    # -----------------------------

    def draw_ripple(
            self,
            frame,
            center,
            radius
    ):

        wave = (
            math.sin(self.ripple)
            + 1
        ) / 2


        ripple_radius = (
            radius +
            wave * 40
        )


        cv2.circle(
            frame,
            center,
            int(ripple_radius),
            (0,220,255),
            2,
            cv2.LINE_AA
        )