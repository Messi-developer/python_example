# repositories/complex_reservation.py

from sqlalchemy import Column, Integer, DateTime
from core import config
from core.db.database import Base

class ComplexReservationModel(Base):
    __tablename__ = 'tAptiComplexReservation'
    __table_args__ = {'schema': config.DEFAULT_DATABASE}

    agencyCode = Column("nAgencyCD", Integer, primary_key=True)
    legalDongNo = Column("nLegalDongNo", Integer, primary_key=True)
    complexCode = Column("nComplexCD", Integer, primary_key=True)
    dtCreate = Column("dtCreate", DateTime)