from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional


# ==================== CLINIC SCHEMAS ====================
class ClinicCreate(BaseModel):
    clinic_name: str = Field(..., min_length=1, max_length=255)
    specialty: str = Field(..., min_length=1, max_length=255)


class ClinicResponse(ClinicCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


# ==================== DOCTOR SCHEMAS ====================
class DoctorCreate(BaseModel):
    doctor_code: str = Field(..., min_length=1, max_length=50)
    salary: float = Field(..., gt=0)
    clinic_id: int


class DoctorUpdate(BaseModel):
    salary: Optional[float] = Field(None, gt=0)
    clinic_id: Optional[int] = None


class DoctorResponse(BaseModel):
    id: int
    doctor_code: str
    salary: float
    clinic_id: int

    model_config = ConfigDict(from_attributes=True)


# Schema trả về chi tiết Phòng khám LỒNG NGHIỆP danh sách Bác sĩ
class ClinicDetailResponse(ClinicResponse):
    doctors: List[DoctorResponse] = []

    model_config = ConfigDict(from_attributes=True)


# ==================== LICENSE SCHEMAS ====================
class LicenseCreate(BaseModel):
    license_number: str = Field(..., min_length=1, max_length=100)
    issue_by: str = Field(..., min_length=1, max_length=255)
    doctor_id: int


class LicenseResponse(LicenseCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)