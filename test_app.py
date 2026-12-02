
from app import app

def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Welcome to Azure App Service!" in response.data

def test_about_page():
    client = app.test_client()
    response = client.get("/about")
    assert response.status_code == 200
