####  Face Bounding Box +  Landmark Points
import cv2

class DebugOverlay:

    @staticmethod
    def draw_face_box(frame, face_data):

        left = face_data["left"]
        right = face_data["right"]
        top = face_data["top"]
        bottom = face_data["bottom"]

        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )

        return frame

    @staticmethod
    def draw_landmarks(frame, points):

        for x, y in points:

            cv2.circle(
                frame,
                (x, y),
                1,
                (0, 0, 255),
                -1
            )

        return frame