"""FastAPI application entry point."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import engine, Base
from app.routes import feedback


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager - creates database tables on startup."""
    # Startup: create database tables
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown: cleanup if needed


# Create FastAPI application instance
app = FastAPI(
    title="Community Feedback API",
    description="REST API for collecting and managing community feedback",
    version="1.0.0",
    lifespan=lifespan
)

# Register routers
app.include_router(feedback.router)
