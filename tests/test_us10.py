from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_entrar_partida():
    response = client.post("/poker/1/entrar?idJogador=10")
    assert response.status_code == 200
    data = response.json()
    assert data["idPartida"] == 1
    assert data["idJogador"] == 10