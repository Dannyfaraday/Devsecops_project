import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Hello' in response.data

def test_hash(client):
    test_input = "example_password"
    response = client.get('/hash', query_string={"password": test_input})
    assert response.status_code == 200
