from datetime import date, datetime
from pydantic import BaseModel, ConfigDict, Field

class ReportBase(BaseModel):
    agency: str
    report_type: str
    report_date: date
    status: str = "작성 중"
    item_name: str
    variety_name: str
    quantity: int = Field(gt=0)
    unit: str = "주"
    location: str = ""
    lot_no: str = ""
    customer: str = ""
    manager: str = ""
    memo: str = ""

class ReportCreate(ReportBase):
    pass

class ReportUpdate(ReportBase):
    pass

class ReportOut(ReportBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime

class CompanyBase(BaseModel):
    company_name: str = "농업회사법인 주식회사 조경마루"
    business_no: str = ""
    ceo_name: str = ""
    address: str = ""
    phone: str = ""

class CompanyOut(CompanyBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
