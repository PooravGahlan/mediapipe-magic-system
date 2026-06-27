"""
spell_effects.py

Visual spell effects.
"""

import cv2
import math
import random


class SpellEffects:


    def __init__(self):

        self.time = 0
        self.projectiles = []



    def update(self):

        self.time += 0.08


        for p in self.projectiles:

            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["life"] -= 1



        self.projectiles = [
            p for p in self.projectiles
            if p["life"] > 0
        ]



    # ----------------------------
    # Energy blast
    # ----------------------------

    def cast_blast(
        self,
        position
    ):

        x,y = position


        self.projectiles.append({

            "x":x,
            "y":y,

            "vx":random.uniform(
                5,8
            ),

            "vy":random.uniform(
                -2,2
            ),

            "life":80

        })



    def draw_blasts(
        self,
        frame
    ):

        for p in self.projectiles:

            cv2.circle(

                frame,

                (
                    int(p["x"]),
                    int(p["y"])
                ),

                8,

                (0,255,255),

                -1,

                cv2.LINE_AA
            )


            cv2.circle(

                frame,

                (
                    int(p["x"]),
                    int(p["y"])
                ),

                16,

                (255,100,0),

                2,

                cv2.LINE_AA
            )



    # ----------------------------
    # Portal
    # ----------------------------

    def draw_portal(
        self,
        frame,
        center
    ):

        for i in range(5):

            r = (
                40+i*15+
                math.sin(
                    self.time+i
                )*5
            )

            cv2.circle(

                frame,

                center,

                int(r),

                (255,0,150),

                2,

                cv2.LINE_AA
            )



    # ----------------------------
    # Lightning
    # ----------------------------

    def draw_lightning(
        self,
        frame,
        center,
        radius
    ):

        for i in range(8):

            angle=random.random()*math.pi*2


            x=int(
                center[0]+
                math.cos(angle)*radius
            )

            y=int(
                center[1]+
                math.sin(angle)*radius
            )


            cv2.line(

                frame,

                center,

                (x,y),

                (255,255,0),

                2,

                cv2.LINE_AA
            )