from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)
    repo_name = Column(String, index=True, nullable=False)
    owner = Column(String, index=True, nullable=False)
    stars = Column(Integer, default=0)
    description = Column(Text)
