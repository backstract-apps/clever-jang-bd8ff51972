from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_teacher_info_by_student_id(db: Session):
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def put_student_info_id(db: Session, raw_data: schemas.PutStudentInfoId):
    id: int = raw_data.id
    name: str = raw_data.name
    subject: str = raw_data.subject
    year_of_admission: int = raw_data.year_of_admission
    teacher: int = raw_data.teacher

    query = db.query(models.StudentInfo)
    query = query.filter(and_(models.StudentInfo.id == id))
    Student_Info_edited_record = query.first()

    if Student_Info_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "subject": subject,
            "teacher": teacher,
            "year_of_admission": year_of_admission,
        }.items():
            setattr(Student_Info_edited_record, key, value)

        db.commit()

        db.refresh(Student_Info_edited_record)

        Student_Info_edited_record = (
            Student_Info_edited_record.to_dict()
            if hasattr(Student_Info_edited_record, "to_dict")
            else vars(Student_Info_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Student_Info_edited_record": Student_Info_edited_record},
    }
    return res


async def get_teacher_info(db: Session):

    query = db.query(models.TeacherInfo)

    Teacher_Info_all = query.all()
    Teacher_Info_all = (
        [new_data.to_dict() for new_data in Teacher_Info_all]
        if Teacher_Info_all
        else Teacher_Info_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Teacher_Info_all": Teacher_Info_all},
    }
    return res


async def post_student_info(db: Session, raw_data: schemas.PostStudentInfo):
    name: str = raw_data.name
    subject: str = raw_data.subject
    year_of_admission: int = raw_data.year_of_admission
    teacher: int = raw_data.teacher

    record_to_be_added = {
        "name": name,
        "subject": subject,
        "teacher": teacher,
        "year_of_admission": year_of_admission,
    }
    new_Student_Info = models.StudentInfo(**record_to_be_added)
    db.add(new_Student_Info)
    db.commit()
    db.refresh(new_Student_Info)
    Student_Info_inserted_record = new_Student_Info.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Student_Info_inserted_record": Student_Info_inserted_record},
    }
    return res


async def delete_student_info_id(db: Session, id: int):

    query = db.query(models.StudentInfo)
    query = query.filter(and_(models.StudentInfo.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        Student_Info_deleted = record_to_delete.to_dict()
    else:
        Student_Info_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Student_Info_deleted": Student_Info_deleted},
    }
    return res


async def get_student_info(db: Session):

    query = db.query(models.StudentInfo)

    Student_Info_all = query.all()
    Student_Info_all = (
        [new_data.to_dict() for new_data in Student_Info_all]
        if Student_Info_all
        else Student_Info_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Student_Info_all": Student_Info_all},
    }
    return res


async def post_teacher_info(db: Session, raw_data: schemas.PostTeacherInfo):
    name: str = raw_data.name
    subject: str = raw_data.subject
    year_of_experience: int = raw_data.year_of_experience
    salary: int = raw_data.salary

    record_to_be_added = {
        "name": name,
        "salary": salary,
        "subject": subject,
        "year_of_experience": year_of_experience,
    }
    new_Teacher_Info = models.TeacherInfo(**record_to_be_added)
    db.add(new_Teacher_Info)
    db.commit()
    db.refresh(new_Teacher_Info)
    Teacher_Info_inserted_record = new_Teacher_Info.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Teacher_Info_inserted_record": Teacher_Info_inserted_record},
    }
    return res


async def delete_teacher_info_id(db: Session, id: int):

    query = db.query(models.TeacherInfo)
    query = query.filter(and_(models.TeacherInfo.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        Teacher_Info_deleted = record_to_delete.to_dict()
    else:
        Teacher_Info_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Teacher_Info_deleted": Teacher_Info_deleted},
    }
    return res


async def get_student_info_id(db: Session, id: int):

    query = db.query(models.StudentInfo)
    query = query.filter(and_(models.StudentInfo.id == id))

    Student_Info_one = query.first()

    Student_Info_one = (
        (
            Student_Info_one.to_dict()
            if hasattr(Student_Info_one, "to_dict")
            else vars(Student_Info_one)
        )
        if Student_Info_one
        else Student_Info_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Student_Info_one": Student_Info_one},
    }
    return res


async def put_teacher_info_id(db: Session, raw_data: schemas.PutTeacherInfoId):
    id: int = raw_data.id
    name: str = raw_data.name
    subject: str = raw_data.subject
    year_of_experience: int = raw_data.year_of_experience
    salary: int = raw_data.salary

    query = db.query(models.TeacherInfo)
    query = query.filter(and_(models.TeacherInfo.id == id))
    Teacher_Info_edited_record = query.first()

    if Teacher_Info_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "salary": salary,
            "subject": subject,
            "year_of_experience": year_of_experience,
        }.items():
            setattr(Teacher_Info_edited_record, key, value)

        db.commit()

        db.refresh(Teacher_Info_edited_record)

        Teacher_Info_edited_record = (
            Teacher_Info_edited_record.to_dict()
            if hasattr(Teacher_Info_edited_record, "to_dict")
            else vars(Teacher_Info_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Teacher_Info_edited_record": Teacher_Info_edited_record},
    }
    return res


async def get_teacher_info_id(db: Session, id: int):

    query = db.query(models.TeacherInfo)
    query = query.filter(and_(models.TeacherInfo.id == id))

    Teacher_Info_one = query.first()

    Teacher_Info_one = (
        (
            Teacher_Info_one.to_dict()
            if hasattr(Teacher_Info_one, "to_dict")
            else vars(Teacher_Info_one)
        )
        if Teacher_Info_one
        else Teacher_Info_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"Teacher_Info_one": Teacher_Info_one},
    }
    return res
