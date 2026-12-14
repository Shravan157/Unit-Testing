from fastapi.testclient import TestClient
from app.main import app
from app.tests.test_database import test_engine
from app.database import Base



client = TestClient(
    app = app
)

Base.metadata.create_all(bind=test_engine)

def test_base():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message" : "welcome to the application"
    }
    
def test_user_create():
    response = client.post("/user",json={
        "name" : "Shravan",
        "age" : 20
    })
    assert response.status_code == 200
    assert response.json() == {
        "name" : "Shravan",
        "age" : 20
    }
    
def test_update_user():
    response = client.put("/update-user/550e8400-e29b-41d4-a716-446655440000")
    assert response.status_code == 200
    assert response.json() == {
        "id" : "550e8400-e29b-41d4-a716-446655440000",
        "message" : "user data updated"
    }
    
def test_delete_user():
    response = client.delete("/delete-user/550e8400-e29b-41d4-a716-446655440000")
    assert response.status_code == 200
    assert response.json() == {
        "id" : "550e8400-e29b-41d4-a716-446655440000",
        "message" : "user data deleted"
    }


def test_create_user_data():
    response = client.post("/api/user",params={
        "name" : "Shravan",
        "age" : 20
    })
    
    assert response.status_code == 200
    data = response.json()
    assert data['name'] == "Shravan"
    assert data['age'] == 20
    assert "id" in data