from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.models import Analysis
from app.gemini_client import analyse_input_with_llm


def create_analysis(db: Session, text: str) -> Analysis:
    try:
        llm_result = analyse_input_with_llm(text)

        analysis = Analysis(
            text=text,
            sentiment=llm_result["sentiment"],
            category=llm_result["category"],
            summary=llm_result["summary"],
        )

        db.add(analysis)
        db.commit()
        db.refresh(analysis)

        return analysis

    except SQLAlchemyError as e:
        db.rollback()
        raise RuntimeError(f"Database error: {str(e)}")

    except Exception:
        db.rollback()
        raise
    

def get_analysis_by_id(db: Session, analysis_id: int) -> Analysis | None:
    return db.query(Analysis).filter(Analysis.id == analysis_id).first()