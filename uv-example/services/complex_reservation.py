# services/complex_reservation.py

from core.db.database import SessionLocal
from sqlalchemy.exc import SQLAlchemyError
# from sqlalchemy import select
from repositories.complex_reservation import ComplexReservationModel
from contextlib import contextmanager

class ComplexReservationService:
    # def __init__(self):
    #     self.db = SessionLocal()

    @contextmanager
    def getConnection(self):
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()


    # 동기 호출
    def getReservationsByAgencyCode(self, _params):
        try:
             with self.getConnection() as connection:
                return connection.query(ComplexReservationModel).filter_by(agencyCode = _params['agencyCode'], legalDongNo = _params['legalDongNo']).all()
        except SQLAlchemyError as err:
            print(f'Query Error: {err}')
            

    # 비동기 호출
    # async def getAsyncReservationsByAgencyCode(self, _params):
    #     try:
    #         stmt = select(ComplexReservationModel).filter_by(agencyCode = _params['agencyCode'], legalDongNo = _params['legalDongNo'])
    #         result = await self.db.execute(stmt)
    #         return result.scalars().all()
    #     except SQLAlchemyError as err:
    #         print(f'Query Error: {err}')
    #         return False
    #     finally:
    #         await self.db.close()

