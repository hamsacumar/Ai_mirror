import cv2
import numpy as np


class HairOverlay:

    def __init__(self):

        self.hair = cv2.imread(
            "app/assets/hair.png",
            cv2.IMREAD_UNCHANGED
        )

    def apply(self, frame, face_landmarks):

        if self.hair is None:
            return frame

        h, w, _ = frame.shape

        left = face_landmarks.landmark[127]
        right = face_landmarks.landmark[356]
        forehead = face_landmarks.landmark[10]

        x_left = int(left.x * w)
        x_right = int(right.x * w)
        y_forehead = int(forehead.y * h)

        face_width = x_right - x_left

        hair_width = int(face_width * 2)

        scale = hair_width / self.hair.shape[1]

        hair_resized = cv2.resize(
            self.hair,
            None,
            fx=scale,
            fy=scale
        )

        hair_h, hair_w = hair_resized.shape[:2]

        x = x_left - int(face_width * 0.25)
        y = y_forehead - int(hair_h * 0.8)

        return self.overlay_png(
            frame,
            hair_resized,
            x,
            y
        )

    def overlay_png(
        self,
        background,
        overlay,
        x,
        y
    ):

        bh, bw = background.shape[:2]
        oh, ow = overlay.shape[:2]

        if x < 0:
            overlay = overlay[:, -x:]
            ow = overlay.shape[1]
            x = 0

        if y < 0:
            overlay = overlay[-y:, :]
            oh = overlay.shape[0]
            y = 0

        if x + ow > bw:
            overlay = overlay[:, :bw - x]

        if y + oh > bh:
            overlay = overlay[:bh - y, :]

        if overlay.size == 0:
            return background

        alpha = overlay[:, :, 3] / 255.0

        for c in range(3):
            background[
                y:y + overlay.shape[0],
                x:x + overlay.shape[1],
                c
            ] = (
                alpha * overlay[:, :, c]
                +
                (1 - alpha)
                * background[
                    y:y + overlay.shape[0],
                    x:x + overlay.shape[1],
                    c
                ]
            )

        return background

