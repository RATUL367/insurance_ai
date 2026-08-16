from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def index():
    return {"message": "Hello, World!"}


products_list = [
    Product(id=1, name="Product 1", description="Description 1", price=10.99, quantity=5),
    Product(id=2, name="Product 2", description="Description 2", price=19.99, quantity=3),
    Product(id=3, name="Product 3", description="Description 3", price=29.99, quantity=2),
    Product(id=4, name="Product 4", description="Description 4", price=39.99, quantity=1),
    Product(id=5, name="Product 5", description="Description 5", price=49.99, quantity=0),
    Product(id=9, name="Product 5", description="Description 5", price=49.99, quantity=0),
]
@app.get("/products")
def get_product_list():
    return products_list

@app.get("/product/{product_id}")
def product(product_id: int):
    for product in products_list:
        if product.id == product_id:
            return product

    return {"message": "Product not found"}

@app.post("/product")
def add_product(product: Product):
    products_list.append(product)
    return product

@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products_list)):
       if products_list[i].id == id:
            products_list[i] = Product
            return {"message": "Product updated successfully"}
    return {"message": "Product not found"}

@app.delete("/product")
def delete_product(id: int):
    for i in range(len(products_list)):
        if products_list[i].id == id:
            products_list.pop(i)
            return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}
       