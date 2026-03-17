from sqlalchemy.orm import Session
from app.models import Analysis
from app.gemini_client import analyse_input_with_llm


def create_analysis(database: Session, text: str) -> Analysis:
    llm_result = analyse_input_with_llm(text)

    analysis = Analysis(
        text=text,
        sentiment=llm_result["sentiment"],
        category=llm_result["category"],
        summary=llm_result["summary"],
    )

    database.add(analysis)
    database.commit()
    database.refresh(analysis)

    return analysis


def get_analysis_by_id(db: Session, analysis_id: int) -> Analysis | None:
    return db.query(Analysis).filter(Analysis.id == analysis_id).first()