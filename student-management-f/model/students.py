from sqlalchemy import Column, Integer, String

from database import Base
class Students(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100))
    english_score = Column(Integer)
    math_score = Column(Integer)
    science_score = Column(Integer)