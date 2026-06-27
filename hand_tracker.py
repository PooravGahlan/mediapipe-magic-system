import cv2
import mediapipe as mp


class HandTracker:
    def __init__(self):
        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.mp_draw = mp.solutions.drawing_utils


    def process(self, frame):
        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        result = self.hands.process(rgb)

        hands = []

        if result.multi_hand_landmarks:
            for hand in result.multi_hand_landmarks:
                points = []

                for lm in hand.landmark:
                    points.append(
                        (lm.x, lm.y, lm.z)
                    )

                hands.append(points)

        return result, hands


    def draw(self, frame, result):

        if result.multi_hand_landmarks:
            for hand in result.multi_hand_landmarks:

                self.mp_draw.draw_landmarks(
                    frame,
                    hand,
                    self.mp_hands.HAND_CONNECTIONS
                )