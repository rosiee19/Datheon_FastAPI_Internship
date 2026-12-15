from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import seed_admin
from app.routers import auth, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    seed_admin()
    yield


app = FastAPI(
    title="User Authentication & RBAC with JWT",
    description="Secure FastAPI endpoints using JWT, bcrypt hashing and role-based access control.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(users.router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "Auth API is running. Visit /docs"}