from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    username: str
    email: str


class UserCreate(UserBase):
    pass


class UserRegister(UserBase):
    password: str
    role: Optional[str] = None


class User(UserBase):
    id: int

    class Config:
        orm_mode = True


class QuestionCreate(BaseModel):
    text: str
    difficulty: Optional[str] = None
    tags: Optional[str] = None


class Question(BaseModel):
    id: int
    text: str
    created_at: Optional[datetime]

    class Config:
        orm_mode = True


class AnswerCreate(BaseModel):
    text: str


class Answer(BaseModel):
    id: int
    question_id: int
    student_id: int
    text: str
    score: Optional[int] = None
    feedback: Optional[str] = None
    created_at: Optional[datetime]

    class Config:
        orm_mode = True


class PDFResource(BaseModel):
    id: int
    filename: str
    filepath: str
    extracted_text: Optional[str]

    class Config:
        orm_mode = True
