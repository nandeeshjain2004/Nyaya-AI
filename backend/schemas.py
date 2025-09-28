from pydantic import BaseModel, ConfigDict

class AgentRequest(BaseModel):
    query: str

class CaseBase(BaseModel):
    case_number: str
    description: str | None = None

class CaseCreate(CaseBase):
    pass

class Case(CaseBase):
    id: int
    status: str

    model_config = ConfigDict(from_attributes=True)