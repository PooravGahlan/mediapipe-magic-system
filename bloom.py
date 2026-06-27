"""
bloom.py

Cinematic bloom and glow effects.
"""

import cv2
import numpy as np


class BloomEffect:

    def __init__(self):
        self.strength = 0.35


    def apply(self, frame):

        # Extract bright areas
        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        _, mask = cv2.threshold(
            gray,
            120,
            255,
            cv2.THRESH_BINARY
        )


        bright = cv2.bitwise_and(
            frame,
            frame,
            mask=mask
        )


        # Blur for glow

        blur = cv2.GaussianBlur(
            bright,
            (31,31),
            0
        )


        # Add glow

        result = cv2.addWeighted(
            frame,
            1.0,
            blur,
            self.strength,
            0
        )


        return result