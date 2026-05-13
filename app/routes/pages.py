from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates


TEMPLATES_DIR = Path(__file__).resolve().parents[1] / "templates"

router = APIRouter()
templates = Jinja2Templates(directory=TEMPLATES_DIR)


@router.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "page_title": "Lumi Beauty Studio",
            "errors": {},
            "form_data": {},
            "success_message": "",
        },
    )
