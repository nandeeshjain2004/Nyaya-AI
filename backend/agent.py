from sqlalchemy.orm import Session
from . import crud, schemas

def process_query_for_case_creation(db: Session, query: str):
    """
    Processes a query to create a new case.
    This is a temporary implementation and will be replaced with more sophisticated NLP logic.
    """
    try:
        case_number, description = query.split(";", 1)
        case_create = schemas.CaseCreate(case_number=case_number.strip(), description=description.strip())
        return crud.create_case(db=db, case=case_create)
    except ValueError:
        return None