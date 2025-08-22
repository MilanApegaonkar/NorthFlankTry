from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from FastAPI on Northflank!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}