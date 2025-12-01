from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
import os
from ..database import get_db
from ..models import Document, User
from ..auth import get_current_user
from ..utils.docx_export import create_docx
from ..utils.pptx_export import create_pptx

router = APIRouter()

class ExportRequest(BaseModel):
    document_id: int

@router.post("/")
def export_document(request: ExportRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Get document
    document = db.query(Document).join(Project).filter(
        Document.id == request.document_id,
        Project.user_id == current_user.id
    ).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")

    # Create file path
    file_name = f"document_{document.id}"
    if document.document_type == "docx":
        file_path = f"{file_name}.docx"
        create_docx(document.content, file_path)
    elif document.document_type == "pptx":
        file_path = f"{file_name}.pptx"
        create_pptx(document.content, file_path)
    else:
        raise HTTPException(status_code=400, detail="Unsupported document type")

    # Return file
    return FileResponse(file_path, media_type='application/octet-stream', filename=file_path)
