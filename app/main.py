from fastapi import FastAPI
from app.routes import router as item_router
from app.database import engine, Base


app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"Cosmetic API": "Welcome to the Cosmetic API!"}

app.include_router(item_router, prefix="/api", tags=["items"])