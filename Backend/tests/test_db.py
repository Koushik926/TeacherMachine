from app.database import init_db, SessionLocal
from app import models


def test_db_init_and_session():
    # Initialize DB (creates sqlite file in repo root of Backend)
    init_db()
    db = SessionLocal()
    try:
        # basic smoke: tables are present and we can run a query
        _ = db.query(models.User).all()
    finally:
        db.close()
