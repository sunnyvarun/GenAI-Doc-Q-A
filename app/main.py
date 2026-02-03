from fastapi import FastAPI
from app.routes import upload, query

app = FastAPI(title="GenAI Document Q&A")

app.include_router(upload.router)
app.include_router(query.router)

@app.get("/")
def health_check():
    return {"status": "running"}
