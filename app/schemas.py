from pydantic import BaseModel


class AnalyseRequest(BaseModel):
    text: str


class AnalyseResponse(BaseModel):
    id: int
    text: str
    sentiment: str | None = None
    category: str | None = None
    summary: str | None = None

    class Config:
        orm_mode = True