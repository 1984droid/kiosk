# app/web/wip_page.py
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

router = APIRouter()

@router.get("/dashboard/department/{department_id}/dwip", response_class=HTMLResponse)
async def dwip_page(request: Request, department_id: str):
    """
    DWIP (Digital Work In Progress) Dashboard Page

    Digital version of WIP reports with real-time updates.
    For print version, use /api/v1/wip/generate or /api/v1/wip/download endpoints.
    """
    return templates.TemplateResponse(
        "dwip.html",
        {
            "request": request,
            "department_id": department_id,
            "api_key": "your-secure-api-key-change-me-123456",
        },
    )
