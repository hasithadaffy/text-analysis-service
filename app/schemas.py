from pydantic import BaseModel, Field


class AnalyseRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)


class AnalyseResponse(BaseModel):
    id: int
    text: str
    sentiment: str | None = None
    category: str | None = None
    summary: str | None = None

    class Config:
        orm_mode = True