from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import router

app = FastAPI(title="TeacherMachine Backend")

# Allow local frontend to access the API during development
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://127.0.0.1",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# include router for API endpoints under /api
app.include_router(router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Backend running!"}
