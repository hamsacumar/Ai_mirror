from app.utils.image_utils import decode_image
from app.ai.face_mesh import FaceMeshDetector
from app.ai.face_position import FacePositionExtractor
from app.ai.overlay_engine import DebugOverlay
from app.utils.image_encoder import encode_image
from app.ai.hair_overlay import HairOverlay
# from app.ai.hair_gen import generate_hair, create_mask

hair_overlay = HairOverlay()
face_detector = FaceMeshDetector()

def process_frame(image_base64: str):

    # STEP 1: Face detection
    frame = decode_image(image_base64)

    if frame is None:
        return {"status": "invalid_frame"}

    results = face_detector.detect(frame)

    if not results.multi_face_landmarks:
        return {
            "status": "no_face"
        }

    face_landmarks = results.multi_face_landmarks[0]

    h, w, _ = frame.shape

    # step 2: face size
    face_data = FacePositionExtractor.extract(
        face_landmarks,
        w,
        h
    )

    #step 3: face outline and inner points and send to frontend

    frame = DebugOverlay.draw_face_box(
        frame,
        face_data
    )

    frame = DebugOverlay.draw_landmarks(
        frame,
        face_data["points"]
    )

    frame = hair_overlay.apply(
        frame,
        face_landmarks
    )

    # # STEP 1: create AI mask
    # mask = create_mask(face_landmarks, w, h)
    #
    # # STEP 2: GENERATIVE AI HAIR
    # frame = generate_hair(frame, mask)

    encoded_frame = encode_image(frame)

    return {
        "status": "face_detected",
        "preview_frame": encoded_frame
    }

    # STEP 2: Hand detection (later)
    # STEP 3: Gesture logic (later)
    # STEP 4: Overlay hairstyle (later)

    return {
        "status": "received",
        "message": "Frame processed (pipeline not added yet)"
    }