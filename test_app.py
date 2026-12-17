from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_add_task():
    response = client.post("/task", json={
        "id": 1,
        "title": "Study DevOps",
        "status": "pending"
    })
    assert response.status_code == 201

def test_get_tasks():
    response = client.get("/task")
    assert response.status_code == 200

def test_task_not_found():
    response = client.get("/task/999")
    assert response.status_code == 404