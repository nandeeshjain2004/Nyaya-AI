from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from . import agent, models, schemas
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"message": "Welcome to NyayaAI!"}


@app.post("/agent", response_model=schemas.Case)
def run_agent(request: schemas.AgentRequest, db: Session = Depends(get_db)):
    case = agent.process_query_for_case_creation(db=db, query=request.query)
    if case is None:
        raise HTTPException(status_code=400, detail="Invalid query format. Please use 'case_number; description'")
    return case