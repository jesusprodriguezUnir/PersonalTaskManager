from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Stash API",
    description="Backend for Personal Knowledge Manager",
    version="1.0.0"
)

# CORS Configuration
origins = [
    "http://localhost:4200",  # Angular default port
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to Stash API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

from app.routers import items
app.include_router(items.router)
