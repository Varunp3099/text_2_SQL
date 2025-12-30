from fastapi import FastAPI
from app.routes import query

app = FastAPI(title="Explainable Text-to-SQL API")
app.include_router(query.router)

@app.get("/")
def home():
    return {"message": "Text-to-SQL API running 🚀"}
