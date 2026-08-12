from sqlalchemy import String, Integer, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class ClinicModel(Base):
    __tablename__ = "clinics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    clinic_name: Mapped[str] = mapped_column(String(255), nullable=False)
    specialty: Mapped[str] = mapped_column(String(255), nullable=False)

    # Mối quan hệ 1-N với DoctorModel
    doctors: Mapped[list["DoctorModel"]] = relationship(
        "DoctorModel", back_populates="clinic"
    )


class DoctorModel(Base):
    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    doctor_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    salary: Mapped[float] = mapped_column(Float, nullable=False)
    clinic_id: Mapped[int] = mapped_column(Integer, ForeignKey("clinics.id"), nullable=False)

    # Mối quan hệ N-1 với ClinicModel
    clinic: Mapped["ClinicModel"] = relationship("ClinicModel", back_populates="doctors")

    # Mối quan hệ 1-1 với LicenseModel (Bắt buộc dùng uselist=False)
    license: Mapped["LicenseModel"] = relationship(
        "LicenseModel", back_populates="doctor", uselist=False
    )


class LicenseModel(Base):
    __tablename__ = "licenses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    license_number: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    issue_by: Mapped[str] = mapped_column(String(255), nullable=False)

    # Khóa ngoại 1-1 bắt buộc có unique=True
    doctor_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("doctors.id"), unique=True, nullable=False
    )

    # Mối quan hệ 1-1 với DoctorModel
    doctor: Mapped["DoctorModel"] = relationship("DoctorModel", back_populates="license")