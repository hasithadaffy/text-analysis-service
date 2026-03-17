from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_database
from app.schemas import AnalyseRequest, AnalyseResponse
from app.services import create_analysis, get_analysis_by_id

router = APIRouter()


@router.post("/analyse", response_model=AnalyseResponse)
def analyse(request: AnalyseRequest, database: Session = Depends(get_database)):
    return create_analysis(database, request.text)


@router.get("/analyses/{id}", response_model=AnalyseResponse)
def get_analysis(id: int, database: Session = Depends(get_database)):
    analysis = get_analysis_by_id(database, id)

    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return analysis