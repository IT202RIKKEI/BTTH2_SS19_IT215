from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models import ClinicModel, DoctorModel, LicenseModel
from app.schemas import ClinicCreate, DoctorUpdate


# 1. API Tạo mới Phòng khám
def create_clinic_service(db: Session, payload: ClinicCreate):
    try:
        new_clinic = ClinicModel(**payload.model_dump())
        db.add(new_clinic)
        db.commit()
        db.refresh(new_clinic)
        return new_clinic
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi tạo phòng khám: {str(e)}"
        )


# 2. API Lấy chi tiết Phòng khám chứa liên kết 1-N
def get_clinic_detail_service(db: Session, clinic_id: int):
    clinic = db.query(ClinicModel).filter(ClinicModel.id == clinic_id).first()
    if not clinic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Thất bại: Không tìm thấy phòng khám có ID {clinic_id}"
        )
    return clinic


# 3. API Cập nhật động thông tin Bác sĩ (PATCH)
def update_doctor_service(db: Session, doctor_id: int, payload: DoctorUpdate):
    doctor = db.query(DoctorModel).filter(DoctorModel.id == doctor_id).first()
    if not doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Thất bại: Không tìm thấy bác sĩ có ID {doctor_id}"
        )

    # Sử dụng exclude_unset=True để chỉ lấy các trường truyền lên
    update_data = payload.model_dump(exclude_unset=True)
    if not update_data:
        return doctor

    try:
        for key, value in update_data.items():
            setattr(doctor, key, value)
            
        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi cập nhật thông tin bác sĩ: {str(e)}"
        )


# 4. API Xóa vĩnh viễn Chứng chỉ hành nghề (Hard Delete)
def delete_license_service(db: Session, license_id: int):
    license_obj = db.query(LicenseModel).filter(LicenseModel.id == license_id).first()
    if not license_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Thất bại: Không tìm thấy chứng chỉ hành nghề có ID {license_id}"
        )

    try:
        db.delete(license_obj)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lỗi hệ thống khi xóa chứng chỉ hành nghề: {str(e)}"
        )