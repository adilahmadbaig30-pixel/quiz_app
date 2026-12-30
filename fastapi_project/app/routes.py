from fastapi import APIRouter

router = APIRouter()

@router.get("/products")
def get_products():
    return {
        "products": [
            {"id": 1, "name": "Laptop"},
            {"id": 2, "name": "Mobile"}
        ]
    }