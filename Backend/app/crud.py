from sqlalchemy.orm import Session
from . import models
from typing import List, Optional


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def create_user(db: Session, username: str, email: str, hashed_password: str, role: str = None):
    user = models.User(username=username, email=email, hashed_password=hashed_password)
    if role:
        try:
            user.role = role
        except Exception:
            pass
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def create_student(db: Session, user_id: int, grade: Optional[str] = None):
    student = models.Student(user_id=user_id, grade=grade)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def create_parent(db: Session, user_id: int):
    parent = models.Parent(user_id=user_id)
    db.add(parent)
    db.commit()
    db.refresh(parent)
    return parent


def create_teacher(db: Session, user_id: int, subject: Optional[str] = None):
    teacher = models.Teacher(user_id=user_id, subject=subject)
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher


def create_question(db: Session, text: str, teacher_id: int = None, difficulty: str = None, tags: str = None):
    q = models.Question(text=text, created_by=teacher_id, difficulty=difficulty, tags=tags)
    db.add(q)
    db.commit()
    db.refresh(q)
    return q


def get_questions(db: Session, skip: int = 0, limit: int = 100) -> List[models.Question]:
    return db.query(models.Question).offset(skip).limit(limit).all()


def get_question(db: Session, question_id: int):
    return db.query(models.Question).filter(models.Question.id == question_id).first()


def create_answer(db: Session, question_id: int, student_id: int, text: str):
    ans = models.Answer(question_id=question_id, student_id=student_id, text=text)
    db.add(ans)
    db.commit()
    db.refresh(ans)
    return ans


def update_answer_evaluation(db: Session, answer_id: int, score: int, feedback: str):
    ans = db.query(models.Answer).filter(models.Answer.id == answer_id).first()
    if not ans:
        return None
    ans.evaluated = True
    ans.score = score
    ans.feedback = feedback
    db.add(ans)
    db.commit()
    db.refresh(ans)
    return ans


def create_pdf_resource(db: Session, filename: str, filepath: str, extracted_text: str = None, uploaded_by: int = None):
    pdf = models.PDFResource(filename=filename, filepath=filepath, extracted_text=extracted_text, uploaded_by=uploaded_by)
    db.add(pdf)
    db.commit()
    db.refresh(pdf)
    return pdf
