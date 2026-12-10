"""Pruebas de API sobre JSONPlaceholder (https://jsonplaceholder.typicode.com)."""
import pytest

from utils.api_client import ApiClient


@pytest.fixture(scope="module")
def api():
    return ApiClient()


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_post_existente(api, post_id):
    """TC-API-01 (GET): un post existente devuelve 200 y la estructura esperada."""
    response = api.get(f"/posts/{post_id}")
    assert response.status_code == 200
    body = response.json()
    assert set(body.keys()) == {"userId", "id", "title", "body"}
    assert body["id"] == post_id
    assert isinstance(body["title"], str) and body["title"]


@pytest.mark.api
@pytest.mark.negative
def test_get_post_inexistente(api):
    """TC-API-02 (GET, error): un id inexistente devuelve 404 y cuerpo vacío."""
    response = api.get("/posts/99999")
    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.api
def test_listar_posts(api):
    """TC-API-03 (GET): el listado devuelve los 100 posts."""
    response = api.get("/posts")
    assert response.status_code == 200
    assert len(response.json()) == 100


@pytest.mark.api
@pytest.mark.smoke
def test_crear_post(api):
    """TC-API-04 (POST): crear un post devuelve 201 y refleja los datos enviados."""
    payload = {"title": "Post de prueba QA", "body": "Contenido creado desde pytest", "userId": 1}
    response = api.post("/posts", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert "id" in body


@pytest.mark.api
def test_actualizar_post(api):
    """TC-API-05 (PUT): actualizar un post devuelve 200 con los nuevos datos."""
    payload = {"id": 1, "title": "Título actualizado", "body": "Cuerpo actualizado", "userId": 1}
    response = api.put("/posts/1", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == payload["title"]


@pytest.mark.api
def test_eliminar_post(api):
    """TC-API-06 (DELETE): eliminar un post devuelve 200 y cuerpo vacío."""
    response = api.delete("/posts/1")
    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.api
def test_encadenamiento_usuario_posts_comentarios(api):
    """TC-API-07 (opcional, encadenado): usuario -> sus posts -> comentarios del primer post.

    Cada petición usa un dato obtenido de la respuesta anterior.
    """
    user = api.get("/users/1")
    assert user.status_code == 200
    user_id = user.json()["id"]

    posts = api.get("/posts", params={"userId": user_id})
    assert posts.status_code == 200
    posts_data = posts.json()
    assert len(posts_data) > 0
    assert all(p["userId"] == user_id for p in posts_data)

    first_post_id = posts_data[0]["id"]
    comments = api.get(f"/posts/{first_post_id}/comments")
    assert comments.status_code == 200
    assert all(c["postId"] == first_post_id for c in comments.json())
