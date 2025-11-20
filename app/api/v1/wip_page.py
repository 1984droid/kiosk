# app/web/wip_page.py
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

router = APIRouter()

@router.get("/dashboard/department/{department_id}/wip", response_class=HTMLResponse)
async def wip_page(request: Request, department_id: str):
    return templates.TemplateResponse(
        "wip.html",
        {
            "request": request,
            "department_id": department_id,
            "api_key": "your-secure-api-key-change-me-123456",
        },
    )
