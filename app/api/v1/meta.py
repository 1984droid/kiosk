from fastapi import APIRouter, Depends

from app.core.security import get_api_key
from app.deps import get_meta_service
from app.schemas.meta import Branch, StatusCode, Employee
from app.services.meta_service import MetaService

router = APIRouter(
    prefix="/meta",
    tags=["meta"],
    dependencies=[Depends(get_api_key)],
)


@router.get("/branches", response_model=list[Branch])
def list_branches(meta: MetaService = Depends(get_meta_service)):
    return meta.get_branches()


@router.get("/statuses", response_model=list[StatusCode])
def list_statuses(meta: MetaService = Depends(get_meta_service)):
    return meta.get_statuses()

@router.post("/employees/refresh", response_model=list[Employee])
def refresh_employees(meta: MetaService = Depends(get_meta_service)):
    return meta.refresh_employees()