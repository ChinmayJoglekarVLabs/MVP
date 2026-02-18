from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel
from app.db.session import engine
from app.api.routes import router

app = FastAPI(title="OpenLake MVP")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])


@app.on_event("startup")
def startup():
    SQLModel.metadata.create_all(engine)


app.include_router(router)


@app.get("/health")
def health():
    return {"ok": True}
