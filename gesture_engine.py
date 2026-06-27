class GestureEngine:

    def __init__(self):
        self.last_gesture = "None"


    def count_fingers(self, hand):
        tips = [8, 12, 16, 20]

        count = 0

        for tip in tips:
            if hand[tip][1] < hand[tip-2][1]:
                count += 1

        return count


    def detect(self, hands):

        if len(hands) == 0:
            self.last_gesture = "None"

        elif len(hands) == 2:
            self.last_gesture = "Dual Shield"

        else:
            fingers = self.count_fingers(hands[0])

            if fingers == 0:
                self.last_gesture = "Closed Fist"

            elif fingers == 5:
                self.last_gesture = "Open Palm"

            elif fingers == 2:
                self.last_gesture = "Peace Sign"

            elif fingers == 1:
                self.last_gesture = "Pointing"

            else:
                self.last_gesture = "Unknown"

        return self.last_gesture