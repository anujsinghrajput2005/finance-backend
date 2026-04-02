from sqlalchemy import Column, Integer, String, Float, Boolean, Date
from app.db.session import Base

class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True)
    amount = Column(Float)
    type = Column(String)
    category = Column(String)
    record_date = Column(Date)
    notes = Column(String)
    is_deleted = Column(Boolean, default=False)
