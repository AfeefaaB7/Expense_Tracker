from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greet():
    return "Hello from the backend"

@app.get("/products")
def products():
    return "All Products"