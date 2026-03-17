from sqlalchemy import Column, Integer, String, Text, DateTime, null
from app.database import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    sentiment = Column(String(50), nullable=True)
    category = Column(String(100), nullable=True)
    summary = Column(Text, nullable=True)