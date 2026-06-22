from fastapi import APIRouter
from pydantic import BaseModel

from app.services.generate_service import generate_ai_hairstyle

router = APIRouter()


class GenerateRequest(BaseModel):
    image: str
    hairstyle: str = "modern hairstyle"


@router.post("/generate-style")
async def generate_style(request: GenerateRequest):

    try:
        result = generate_ai_hairstyle(
            request.image,
            request.hairstyle
        )

        print("AI RESULT TYPE:", type(result))
        print("AI RESULT:", result)

        return {
            "status": "success",
            "ai_frame": result
        }

    except Exception as e:
        print("AI ERROR:", str(e))

        return {
            "status": "error",
            "message": str(e),
            "ai_frame": None
        }