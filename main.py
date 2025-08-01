from fastapi import FastAPI
from routers import auth, todo
from database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Routers
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(todo.router, prefix="/todos", tags=["Todos"])

