from fastapi.testclient import TestClient
from testapi import app

client=TestClient(app)

# test home api 

def test_home():
    response=client.get("/")
    # status code check 
    assert response.status_code == 200
    # response data check 
    assert response.json() == {"message":"api working"}

# test add api 

def test_addapi():
    response=client.get("/add?a=5&b=10")

    assert response.status_code ==200
    assert response.json()=={"result": 15}
