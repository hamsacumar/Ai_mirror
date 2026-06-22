## extract face size#####

class FacePositionExtractor:

    @staticmethod
    def extract(face_landmarks, frame_width, frame_height):

        points = []

        for landmark in face_landmarks.landmark:

            x = int(landmark.x * frame_width)
            y = int(landmark.y * frame_height)

            points.append((x, y))

        xs = [p[0] for p in points]
        ys = [p[1] for p in points]

        left = min(xs)
        right = max(xs)

        top = min(ys)
        bottom = max(ys)

        return {
            "left": left,
            "right": right,
            "top": top,
            "bottom": bottom,
            "width": right - left,
            "height": bottom - top,
            "points": points
        }