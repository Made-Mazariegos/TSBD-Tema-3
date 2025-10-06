from sqlalchemy import Column, Integer, String
from db import Base  # Importa el Base correcto

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True, nullable=False)
    description = Column(String(255))
    author = Column(String(255))
    year = Column(Integer)