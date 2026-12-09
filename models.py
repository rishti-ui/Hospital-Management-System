from sqlalchemy import (
    Column, Integer, String, Boolean, Date, DateTime, Text, Numeric, ForeignKey
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, nullable=False)  # admin, doctor, patient, receptionist
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # one user has at most one profile (uselist=False makes it 1:1)
    patient = relationship("Patients", back_populates="user", uselist=False)
    doctor = relationship("Doctors", back_populates="user", uselist=False)
    staff = relationship("Staff", back_populates="user", uselist=False)


class Departments(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text)

    doctors = relationship("Doctors", back_populates="department")


class Patients(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    date_of_birth = Column(Date)
    gender = Column(String)
    phone = Column(String)
    address = Column(String)
    blood_group = Column(String)  # A+, O-, etc.
    emergency_contact = Column(String)
    profile_picture = Column(String)  # file path or URL, not the image itself

    user = relationship("Users", back_populates="patient")


class Doctors(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    specialization = Column(String)
    qualification = Column(String)
    experience_years = Column(Integer)
    phone = Column(String)
    consultation_fee = Column(Numeric(10, 2))
    bio = Column(Text)
    profile_picture = Column(String)

    user = relationship("Users", back_populates="doctor")
    department = relationship("Departments", back_populates="doctors")


class Staff(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    phone = Column(String)
    designation = Column(String)  # e.g. Receptionist

    user = relationship("Users", back_populates="staff")