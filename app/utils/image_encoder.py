import cv2
import base64


def encode_image(frame):

    _, buffer = cv2.imencode(".jpg", frame)

    encoded = base64.b64encode(buffer).decode("utf-8")

    return f"data:image/jpeg;base64,{encoded}"