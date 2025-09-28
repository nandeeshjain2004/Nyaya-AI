import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .database import Base
from .main import app, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture()
def session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture()
def client(session):
    def override_get_db():
        try:
            yield session
        finally:
            session.close()
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)


def test_create_case_via_agent(client):
    response = client.post(
        "/agent",
        json={"query": "CASE-123; This is a test case description."},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["case_number"] == "CASE-123"
    assert data["description"] == "This is a test case description."
    assert data["status"] == "pending"
    assert "id" in data


def test_create_case_invalid_query(client):
    response = client.post(
        "/agent",
        json={"query": "invalid query format"},
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid query format. Please use 'case_number; description'"}