import base64
import numpy as np
import cv2

def decode_image(img_str: str):
    try:
        img_bytes = base64.b64decode(img_str)
        np_arr = np.frombuffer(img_bytes, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if frame is None:
            raise ValueError("Decoded frame is None")
        # print("decoded frame:",frame)
        return frame

    except Exception as e:
        # print("IMAGE DECODE ERROR:", e)
        return None