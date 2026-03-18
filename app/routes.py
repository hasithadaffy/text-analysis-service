from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_database
from app.schemas import AnalyseRequest, AnalyseResponse
from app.services import create_analysis, get_analysis_by_id

router = APIRouter(prefix="/api/v1")


@router.post("/analyse", response_model=AnalyseResponse)
def analyse(request: AnalyseRequest, database: Session = Depends(get_database)):
    try:
        return create_analysis(database, request.text)

    except ValueError as e:
        raise HTTPException(status_code=502, detail=str(e))

    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    except Exception:
        raise HTTPException(status_code=500, detail="Unexpected server error")


@router.get("/analyses/{id}", response_model=AnalyseResponse)
def get_analysis(id: int, database: Session = Depends(get_database)):
    try:
        analysis = get_analysis_by_id(database, id)

        if not analysis:
            raise HTTPException(status_code=404, detail="Analysis not found")

        return analysis

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(status_code=500, detail="Unexpected server error")