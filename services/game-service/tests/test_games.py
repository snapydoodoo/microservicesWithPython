import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

SQLALCHEMY_TEST_URL = "sqlite:///./test_games.db"

engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

GAME_PAYLOAD = {
    "title": "Hollow Knight",
    "genre": "Metroidvania",
    "platform": "PC",
    "release_year": 2017,
    "cover_url": "https://example.com/hollow_knight.jpg",
}


def test_create_game_returns_201():
    response = client.post("/v1/games/", json=GAME_PAYLOAD)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Hollow Knight"
    assert "id" in body


def test_get_game_by_id():
    created = client.post("/v1/games/", json=GAME_PAYLOAD).json()
    response = client.get(f"/v1/games/{created['id']}")
    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


def test_get_game_unknown_id_returns_404():
    response = client.get("/v1/games/nonexistent-id")
    assert response.status_code == 404


def test_list_games_returns_game_list():
    client.post("/v1/games/", json=GAME_PAYLOAD)
    response = client.get("/v1/games/")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert len(body["items"]) == 1


def test_search_games_returns_matching():
    client.post("/v1/games/", json=GAME_PAYLOAD)
    client.post("/v1/games/", json={**GAME_PAYLOAD, "title": "Celeste"})
    response = client.get("/v1/games/search?q=hollow")
    assert response.status_code == 200
    body = response.json()
    assert body["total"] == 1
    assert body["items"][0]["title"] == "Hollow Knight"
