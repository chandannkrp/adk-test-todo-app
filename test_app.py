import pytest
from fastapi.testclient import TestClient
from app import app, todos_db

@pytest.fixture(autouse=True)
def clear_db():
    # Clear database before/after each test
    todos_db.clear()
    import app as app_module
    app_module.current_id = 1

client = TestClient(app)

def test_create_todo():
    response = client.post("/todos/", json={"title": "Test Todo", "description": "This is a test"})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Test Todo"
    assert data["description"] == "This is a test"
    assert data["completed"] is False

def test_list_todos():
    # Create two items
    client.post("/todos/", json={"title": "Todo 1"})
    client.post("/todos/", json={"title": "Todo 2", "completed": True})

    response = client.get("/todos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    # Test query filter
    response_completed = client.get("/todos/?completed=true")
    assert response_completed.status_code == 200
    assert len(response_completed.json()) == 1
    assert response_completed.json()[0]["title"] == "Todo 2"

def test_get_todo_by_id():
    client.post("/todos/", json={"title": "Todo 1"})
    response = client.get("/todos/1")
    assert response.status_code == 200
    assert response.json()["title"] == "Todo 1"

    response_not_found = client.get("/todos/99")
    assert response_not_found.status_code == 404

def test_update_todo():
    client.post("/todos/", json={"title": "Original Title", "description": "Original Desc"})
    
    # Partial update
    response = client.put("/todos/1", json={"title": "Updated Title"})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Original Desc" # stayed the same

    # Complete update
    response = client.put("/todos/1", json={"title": "New Title", "description": "New Desc", "completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New Title"
    assert data["description"] == "New Desc"
    assert data["completed"] is True

    # Try updating non-existing
    response_not_found = client.put("/todos/99", json={"title": "No"})
    assert response_not_found.status_code == 404

def test_delete_todo():
    client.post("/todos/", json={"title": "Todo to delete"})
    
    # Delete
    response = client.delete("/todos/1")
    assert response.status_code == 204

    # Verify deleted
    response_get = client.get("/todos/1")
    assert response_get.status_code == 404

    # Delete non-existing
    response_not_found = client.delete("/todos/1")
    assert response_not_found.status_code == 404
