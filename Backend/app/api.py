from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    status,
)
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import os

from .database import SessionLocal, init_db
from . import crud, schemas
from . import auth
from .pdf_extractor import extract_text_safe
from .question_eval import evaluate_question_answer

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.on_event("startup")
def startup_event():
    init_db()


@router.post("/token")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, username=form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    if not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/register", response_model=schemas.User)
def register_user(user_in: schemas.UserRegister, db: Session = Depends(get_db)):
    existing = crud.get_user_by_username(db, user_in.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed = auth.get_password_hash(user_in.password)
    user = crud.create_user(db, username=user_in.username, email=user_in.email, hashed_password=hashed, role=user_in.role)

    # create a profile for the user depending on the role
    if user_in.role:
        role_lower = user_in.role.lower()
        if role_lower == "student":
            crud.create_student(db, user_id=user.id)
        elif role_lower == "teacher":
            crud.create_teacher(db, user_id=user.id)
        elif role_lower == "parent":
            crud.create_parent(db, user_id=user.id)

    return user


@router.get("/users/me", response_model=schemas.User)
def read_own_user(current_user=Depends(auth.get_current_user)):
    return current_user


@router.post("/questions/", response_model=schemas.Question)
def create_question(question_in: schemas.QuestionCreate, current_user=Depends(auth.require_role("teacher")), db: Session = Depends(get_db)):
    # teacher profile expected
    teacher = current_user.teacher_profile
    teacher_id = teacher.id if teacher else None
    q = crud.create_question(db, text=question_in.text, teacher_id=teacher_id, difficulty=question_in.difficulty, tags=question_in.tags)
    return q


@router.get("/questions/")
def list_questions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_questions(db, skip=skip, limit=limit)


@router.post("/questions/{question_id}/answers")
def submit_answer(question_id: int, payload: schemas.AnswerCreate, current_user=Depends(auth.require_role("student")), db: Session = Depends(get_db)):
    student = current_user.student_profile
    if not student:
        raise HTTPException(status_code=400, detail="Student profile not found")
    ans = crud.create_answer(db, question_id=question_id, student_id=student.id, text=payload.text)
    # Evaluate via LLM pipeline
    q = crud.get_question(db, question_id)
    if q:
        eval_res = evaluate_question_answer(q.text, ans.text)
        crud.update_answer_evaluation(db, ans.id, score=eval_res.get("score", 50), feedback=eval_res.get("feedback", ""))
        ans = crud.get_question(db, question_id=question_id) if False else ans
    return {"answer_id": ans.id, "score": eval_res.get("score", 50), "feedback": eval_res.get("feedback", "")}


@router.post("/upload_pdf")
def upload_pdf(file: UploadFile = File(...), current_user=Depends(auth.get_current_user), db: Session = Depends(get_db)):
    uploads_dir = os.path.join(os.getcwd(), "Backend", "uploads")
    os.makedirs(uploads_dir, exist_ok=True)
    file_path = os.path.join(uploads_dir, file.filename)
    with open(file_path, "wb") as f:
        f.write(file.file.read())
    extracted = extract_text_safe(file_path)
    pdf = crud.create_pdf_resource(db, filename=file.filename, filepath=file_path, extracted_text=extracted, uploaded_by=current_user.id)
    return {"pdf_id": pdf.id, "filename": pdf.filename}


@router.get("/debug/users")
def debug_list_users(db: Session = Depends(get_db)):
    """Debug endpoint: list users and basic profiles."""
    from . import models as _models

    users = db.query(_models.User).all()
    out = []
    for u in users:
        out.append(
            {
                "id": u.id,
                "username": u.username,
                "email": u.email,
                "role": u.role.name if u.role else None,
                "student_profile": u.student_profile.id if u.student_profile else None,
                "teacher_profile": u.teacher_profile.id if u.teacher_profile else None,
                "parent_profile": u.parent_profile.id if u.parent_profile else None,
            }
        )
    return out
