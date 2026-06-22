from app.utils.image_utils import decode_image
from app.utils.image_encoder import encode_image
from app.ai.hair_gen import generate_hair_image
from app.ai.face_mesh import FaceMeshDetector
from app.ai.mask import create_mask   # move mask logic here

face_detector = FaceMeshDetector()

def generate_ai_hairstyle(image_base64: str, hairstyle: str):

    frame = decode_image(image_base64)

    if frame is None:
        raise ValueError("Image decoding failed")

    results = face_detector.detect(frame)

    if not results.multi_face_landmarks:
        raise ValueError("No face detected")

    face_landmarks = results.multi_face_landmarks[0]

    h, w, _ = frame.shape

    mask = create_mask(face_landmarks, w, h)

    result = generate_hair_image(frame, mask, hairstyle)

    return encode_image(result)