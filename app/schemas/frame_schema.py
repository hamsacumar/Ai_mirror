from pydantic import BaseModel

class FrameRequest(BaseModel):
    image: str