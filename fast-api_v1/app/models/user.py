from sqlalchemy import Column, Integer, DateTime
from sqlalchemy.sql import func
from app.db.base_class import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    nAgencyCD = Column(Integer, nullable=False)
    nLegalDongNo = Column(Integer, nullable=False)
    nComplexCd = Column(Integer, nullable=False)
    dtCreate = Column(DateTime(timezone=True), server_default=func.now(), nullable=False) 