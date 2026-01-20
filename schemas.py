from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class StudentInfo(BaseModel):
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_admission: Optional[int]=None
    teacher: Optional[int]=None


class ReadStudentInfo(BaseModel):
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_admission: Optional[int]=None
    teacher: Optional[int]=None
    class Config:
        from_attributes = True


class TeacherInfo(BaseModel):
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_experience: Optional[int]=None
    salary: Optional[int]=None


class ReadTeacherInfo(BaseModel):
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_experience: Optional[int]=None
    salary: Optional[int]=None
    class Config:
        from_attributes = True




class PutStudentInfoId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_admission: Optional[int]=None
    teacher: Optional[int]=None

    class Config:
        from_attributes = True



class PostStudentInfo(BaseModel):
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_admission: Optional[int]=None
    teacher: Optional[int]=None

    class Config:
        from_attributes = True



class PostTeacherInfo(BaseModel):
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_experience: Optional[int]=None
    salary: Optional[int]=None

    class Config:
        from_attributes = True



class PutTeacherInfoId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    subject: Optional[str]=None
    year_of_experience: Optional[int]=None
    salary: Optional[int]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteStudentInfoIdQueryParams(BaseModel):
    """Query parameter validation for delete_student_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTeacherInfoIdQueryParams(BaseModel):
    """Query parameter validation for delete_teacher_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStudentInfoIdQueryParams(BaseModel):
    """Query parameter validation for get_student_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTeacherInfoIdQueryParams(BaseModel):
    """Query parameter validation for get_teacher_info_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
