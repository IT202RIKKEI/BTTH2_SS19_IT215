from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from app.database import engine, Base, get_db
from app.schemas import (
    ClinicCreate,
    ClinicResponse,
    ClinicDetailResponse,
    DoctorUpdate,
    DoctorResponse
)
from app.service import (
    create_clinic_service,
    get_clinic_detail_service,
    update_doctor_service,
    delete_license_service
)

# Tự động tạo cấu trúc bảng trong MySQL khi chạy Server
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hệ Thống Quản Lý Y Tế")


# 1. API Tạo mới Phòng khám
@app.post("/clinics", response_model=ClinicResponse, status_code=status.HTTP_201_CREATED, tags=["QUẢN LÝ PHÒNG KHÁM"])
def create_clinic_endpoint(payload: ClinicCreate, db: Session = Depends(get_db)):
    return create_clinic_service(db=db, payload=payload)


# 2. API Lấy chi tiết Phòng khám chứa danh sách Bác sĩ (1-N)
@app.get("/clinics/{clinic_id}", response_model=ClinicDetailResponse, status_code=status.HTTP_200_OK, tags=["QUẢN LÝ PHÒNG KHÁM"])
def get_clinic_detail_endpoint(clinic_id: int, db: Session = Depends(get_db)):
    return get_clinic_detail_service(db=db, clinic_id=clinic_id)


# 3. API Cập nhật động Bác sĩ (PATCH)
@app.patch("/doctors/{doctor_id}", response_model=DoctorResponse, status_code=status.HTTP_200_OK, tags=["QUẢN LÝ BÁC SĨ"])
def update_doctor_endpoint(doctor_id: int, payload: DoctorUpdate, db: Session = Depends(get_db)):
    return update_doctor_service(db=db, doctor_id=doctor_id, payload=payload)


# 4. API Xóa vĩnh viễn Chứng chỉ hành nghề (DELETE)
@app.delete("/licenses/{license_id}", status_code=status.HTTP_200_OK, tags=["QUẢN LÝ CHỨNG CHỈ"])
def delete_license_endpoint(license_id: int, db: Session = Depends(get_db)):
    delete_license_service(db=db, license_id=license_id)
    return {
        "message": f"Xóa vĩnh viễn chứng chỉ hành nghề ID {license_id} thành công"
    }