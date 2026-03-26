from models import Product


def test_create_product_success(client, testing_session_local):
    payload = {
        "name": "Ноутбук",
        "price": 79999.99,
        "description": "15-дюймовая модель для офиса",
    }

    response = client.post("/api/v1/products", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] > 0
    assert data["name"] == payload["name"]
    assert data["price"] == payload["price"]
    assert data["description"] == payload["description"]

    with testing_session_local() as db:
        product = db.get(Product, data["id"])
        assert product is not None
        assert product.name == payload["name"]
        assert product.price == payload["price"]
        assert product.description == payload["description"]


def test_delete_product_success(client, testing_session_local):
    with testing_session_local() as db:
        product = Product(name="Смартфон", price=49999.0, description="Флагманская модель")
        db.add(product)
        db.commit()
        db.refresh(product)
        product_id = product.id

    response = client.delete(f"/api/v1/products/{product_id}")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Product deleted successfully",
        "product_id": product_id,
    }

    with testing_session_local() as db:
        deleted_product = db.get(Product, product_id)
        assert deleted_product is None


def test_delete_product_not_found_returns_404(client):
    response = client.delete("/api/v1/products/999999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Product not found"}



def test_create_product_validation_error_returns_422(client):
    response = client.post(
        "/api/v1/products",
        json={
            "name": "   ",
            "price": 0,
            "description": "Некорректный продукт",
        },
    )

    assert response.status_code == 422
    body = response.json()
    assert body["detail"]



def test_delete_product_with_invalid_path_parameter_returns_422(client):
    response = client.delete("/api/v1/products/0")

    assert response.status_code == 422
    body = response.json()
    assert body["detail"]
