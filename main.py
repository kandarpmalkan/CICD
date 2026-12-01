
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "My CI/CD Application"}

@app.get("/Health")
def health():
    return {"status": "healthy"}

@app.get("/add/{a}/{b}")
def addition(a: int, b: int):
    return {"result": a + b}
