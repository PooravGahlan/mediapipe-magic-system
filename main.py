import cv2
import time
import os
from datetime import datetime

from hand_tracker import HandTracker
from gesture_engine import GestureEngine
from magic_renderer import MagicRenderer
from particle_system import ParticleSystem
from hud import HUD
from spell_engine import SpellEngine
from bloom import BloomEffect
from shield_effects import ShieldEffects


class App:
    """
    Main application controller.

    Handles:
    - webcam
    - hand tracking
    - gestures
    - magic rendering
    - particles
    - HUD
    - keyboard controls
    """


    def __init__(self):

        # Webcam

        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            raise RuntimeError(
                "Could not open webcam"
            )


        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            1280
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            720
        )


        # Modules

        self.tracker = HandTracker()

        self.gesture = GestureEngine()

        self.magic = MagicRenderer()

        self.particles = ParticleSystem()

        self.hud = HUD()

        self.spells = SpellEngine()

        self.bloom = BloomEffect()

        self.effects = ShieldEffects()



        # Runtime data

        self.prev_time = time.time()

        self.frame_number = 0

        self.fullscreen = False

        self.show_hud = True

        self.show_particles = True

        self.recording = False


        os.makedirs(
            "screenshots",
            exist_ok=True
        )


    # ---------------------------------
    # Screenshot
    # ---------------------------------

    def save_screenshot(
        self,
        frame
    ):

        name = datetime.now().strftime(
            "screenshots/shot_%Y%m%d_%H%M%S.png"
        )

        cv2.imwrite(
            name,
            frame
        )

        print(
            "Saved:",
            name
        )



    # ---------------------------------
    # Keyboard controls
    # ---------------------------------

    def handle_keyboard(
        self,
        key
    ):

        # quit

        if key == ord('q'):

            return False



        # fullscreen

        elif key == ord('f'):

            self.fullscreen = not self.fullscreen

            if self.fullscreen:

                cv2.setWindowProperty(
                    "Mystic Shield",
                    cv2.WND_PROP_FULLSCREEN,
                    cv2.WINDOW_FULLSCREEN
                )

            else:

                cv2.setWindowProperty(
                    "Mystic Shield",
                    cv2.WND_PROP_FULLSCREEN,
                    cv2.WINDOW_NORMAL
                )



        # screenshot

        elif key == ord('s'):

            self.save_screenshot(
                self.current_frame
            )



        # HUD toggle

        elif key == ord('h'):

            self.show_hud = not self.show_hud



        # particles toggle

        elif key == ord('p'):

            self.show_particles = not self.show_particles



        # reset

        elif key == ord('r'):

            self.frame_number = 0

            print(
                "Counters reset"
            )



        # spell switching 1-9

        elif ord('1') <= key <= ord('9'):

            spell_number = int(
                chr(key)
            )


            changed = self.spells.select_spell(
                spell_number
            )


            if changed:

                self.magic.set_spell(
                    self.spells.active_spell
                )


                print(
                    "Active Spell:",
                    self.spells.get_name()
                )



        return True



    # ---------------------------------
    # Main loop
    # ---------------------------------

    def run(self):

        print(
            "Application started"
        )


        cv2.namedWindow(
            "Mystic Shield",
            cv2.WINDOW_NORMAL
        )


        running = True


        while running:


            ret, frame = self.cap.read()


            if not ret:

                print(
                    "Camera frame failed"
                )

                break



            self.frame_number += 1


            frame = cv2.flip(
                frame,
                1
            )


            self.current_frame = frame.copy()



            # Hand tracking

            result, hands = self.tracker.process(
                frame
            )



            # Gesture detection

            gesture = self.gesture.detect(
                hands
            )



            # Magic update

            self.magic.update(
                hands
            )


            self.magic.render(
                frame
            )



            # Particles

            if self.show_particles:


                if len(hands) > 0:

                    point = hands[0][0]


                    x = int(
                        point[0] *
                        frame.shape[1]
                    )


                    y = int(
                        point[1] *
                        frame.shape[0]
                    )


                    self.particles.emit(
                        x,
                        y
                    )



                self.particles.update()

                self.particles.draw(
                    frame
                )



            # Landmarks

            self.tracker.draw(
                frame,
                result
            )



            # Bloom

            frame = self.bloom.apply(
                frame
            )



            # FPS

            now = time.time()

            fps = 1 / max(
                now - self.prev_time,
                0.001
            )

            self.prev_time = now



            # HUD

            if self.show_hud:

                self.hud.draw(

                    frame,

                    gesture,

                    fps,

                    len(hands),

                    self.spells.get_name(),

                    self.spells.get_power()

                )



            cv2.imshow(
                "Mystic Shield",
                frame
            )



            key = cv2.waitKey(1) & 0xff


            running = self.handle_keyboard(
                key
            )



        self.shutdown()



    # ---------------------------------
    # Cleanup
    # ---------------------------------

    def shutdown(self):

        print(
            "Closing application"
        )


        self.cap.release()

        cv2.destroyAllWindows()



if __name__ == "__main__":

    App().run()