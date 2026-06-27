"""
hud.py

Futuristic HUD overlay system for
Mystic Dual-Hand Spell Shield.
"""

import cv2
import time
import psutil


class HUD:

    def __init__(self):
        self.start_time = time.time()
        self.visible = True
        self.frame_count = 0
        self.screenshot_count = 0
        self.recording = False


    def toggle(self):
        self.visible = not self.visible


    def update(self):
        self.frame_count += 1


    def draw_panel(self, frame, x1, y1, x2, y2):

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (x1, y1),
            (x2, y2),
            (20, 20, 40),
            -1
        )

        cv2.addWeighted(
            overlay,
            0.55,
            frame,
            0.45,
            0,
            frame
        )


    def draw_text(
        self,
        frame,
        text,
        position,
        color=(255,255,255)
    ):

        cv2.putText(
            frame,
            text,
            position,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            color,
            2,
            cv2.LINE_AA
        )


    def draw(
        self,
        frame,
        gesture="None",
        fps=0,
        hand_count=0,
        spell="Shield",
        shield_strength=100
    ):

        if not self.visible:
            return


        self.update()

        height, width = frame.shape[:2]


        # Main HUD panel
        self.draw_panel(
            frame,
            10,
            10,
            330,
            260
        )


        elapsed = int(
            time.time() - self.start_time
        )


        try:
            cpu = psutil.cpu_percent()
            memory = psutil.virtual_memory().percent

        except Exception:
            cpu = 0
            memory = 0


        lines = [

            f"FPS: {int(fps)}",

            f"Hands: {hand_count}",

            f"Gesture: {gesture}",

            f"Spell: {spell}",

            f"Shield: {int(shield_strength)}%",

            f"CPU: {cpu}%",

            f"RAM: {memory}%",

            f"Time: {elapsed}s",

            f"Frames: {self.frame_count}",

            f"REC: {'ON' if self.recording else 'OFF'}"

        ]


        y = 40

        for line in lines:

            self.draw_text(
                frame,
                line,
                (25,y),
                (0,255,255)
            )

            y += 22


        # Controls

        cv2.putText(
            frame,
            "Q Quit | H HUD | P Particles | S Screenshot",
            (20,height-25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.45,
            (200,200,255),
            1,
            cv2.LINE_AA
        )