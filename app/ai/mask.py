import numpy as np
import cv2

def create_mask(face_landmarks, w, h):

    mask = np.zeros((h, w), dtype=np.uint8)

    # hair region approximation (forehead + top face)
    points = [10, 338, 297, 67, 109, 10]

    pts = []

    for i in points:
        lm = face_landmarks.landmark[i]
        pts.append([int(lm.x * w), int(lm.y * h)])

    pts = np.array([pts], np.int32)

    cv2.fillPoly(mask, [pts], 255)

    return mask