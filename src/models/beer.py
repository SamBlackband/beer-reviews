from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class Beer(Base):
    __tablename__ = "beers"

    id = Column(Integer, primary_key=True)
    name = Column(String(200), nullable=False)
    brewery = Column(String(200), nullable=False)
    style = Column(String(100), nullable=True)
    rating = Column(Float, nullable=False)  # 1.0 – 5.0
    notes = Column(Text, nullable=True)
    date_added = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<Beer {self.name} by {self.brewery} ({self.rating}/5)>"
