from pydantic import BaseModel
from datetime import datetime

class UserRead(BaseModel):
    nAgencyCD: int
    nLegalDongNo: int
    nComplexCd: int
    dtCreate: datetime

