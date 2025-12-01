from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routes import auth, projects, generation, export

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Document Authoring API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(generation.router, prefix="/generate", tags=["generation"])
app.include_router(export.router, prefix="/export", tags=["export"])

@app.get("/")
def read_root():
    return {"message": "AI Document Authoring API"}
