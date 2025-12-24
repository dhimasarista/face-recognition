from fastapi import APIRouter, Depends, Request

from src.core.template import get_templates

router = APIRouter()


@router.get("/")
def face_capture(request: Request, templates=Depends(get_templates)):
    return templates.TemplateResponse("face_capture.html", {"request": request})
