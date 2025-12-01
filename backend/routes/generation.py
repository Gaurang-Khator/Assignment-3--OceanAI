from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from ..database import get_db
from ..models import Document, Project, User
from ..auth import get_current_user
from ..utils.gemini import generate_content, refine_content

router = APIRouter()

class GenerationRequest(BaseModel):
    project_id: int
    document_type: str
    topic: str
    structure: str = ""

class RefinementRequest(BaseModel):
    document_id: int
    refinement_instructions: str

@router.post("/")
def generate_document(request: GenerationRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Check if project belongs to user
    project = db.query(Project).filter(Project.id == request.project_id, Project.user_id == current_user.id).first()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Generate content using Gemini
    prompt = f"Create a {request.document_type.upper()} document about '{request.topic}'. Structure: {request.structure}"
    content = generate_content(prompt)

    # Save document
    document = Document(
        title=request.topic,
        content=content,
        document_type=request.document_type,
        project_id=request.project_id
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    return {"id": document.id, "content": content}

@router.post("/refine")
def refine_document(request: RefinementRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Get document
    document = db.query(Document).join(Project).filter(
        Document.id == request.document_id,
        Project.user_id == current_user.id
    ).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    # Refine content
    refined_content = refine_content(document.content, request.refinement_instructions)

    # Update document
    document.content = refined_content
    db.commit()

    return {"content": refined_content}
