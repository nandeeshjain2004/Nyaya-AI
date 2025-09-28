from sqlalchemy.orm import Session

from . import models, schemas

def create_case(db: Session, case: schemas.CaseCreate):
    db_case = models.Case(case_number=case.case_number, description=case.description)
    db.add(db_case)
    db.commit()
    db.refresh(db_case)
    return db_case