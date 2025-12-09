# api/endpoints/complex_reservation.py

from fastapi import APIRouter, HTTPException, Query
from services.complex_reservation import ComplexReservationService

router = APIRouter()

@router.get('/list')
async def getComplexReservaions(agencyCode: int = Query(..., gt = 0), legalDongNo: int = Query(..., gt = 0)):
    service = ComplexReservationService()
    data = service.getReservationsByAgencyCode({ 'agencyCode': agencyCode, 'legalDongNo': legalDongNo }) # 동기 호출
    # data = await service.getAsyncReservationsByAgencyCode({ 'agencyCode': agencyCode, 'legalDongNo': legalDongNo }) # 비동기 호출

    if not data:
        raise HTTPException(status_code = 404, detail="Reservation not found")
    return data