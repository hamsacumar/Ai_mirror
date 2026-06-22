from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.schemas.frame_schema import FrameRequest
from app.services.frame_service import process_frame

router = APIRouter()

@router.post("/frame")
def receive_frame(data: FrameRequest):
    result = process_frame(data.image)
    return result

@router.websocket("/ws/frame")
async def websocket_frame(websocket: WebSocket):

    await websocket.accept()

    print("Client connected")

    try:

        while True:

            image_base64 = await websocket.receive_text()
            # print("image_base64:",image_base64)
            result = process_frame(image_base64)
            # print("result:",result)
            await websocket.send_json(result)

    except WebSocketDisconnect:
        print("Client disconnected")

    except Exception as e:
        print("Processing error:", e)

        try:
            await websocket.send_json({
                "status": "error",
                "message": str(e)
            })
        except:
            pass
