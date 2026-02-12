from sqlalchemy import Column, Integer, String
from database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    doctor_name = Column(String, nullable=True)
    interaction_date = Column(String, nullable=True)
    product_discussed = Column(String, nullable=True)
    sentiment = Column(String, nullable=True)
    materials_shared = Column(String, nullable=True)
    follow_up_date = Column(String, nullable=True)
    summary = Column(String, nullable=True)
