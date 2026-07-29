from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Product
from .auth import get_current_user, get_current_admin

router = APIRouter(tags=["Pages"])
templates = Jinja2Templates(directory="app/templates")

@router.get("/")
def read_index(request: Request, user = Depends(get_current_user)):
    return templates.TemplateResponse("index.html", {"request": request, "user": user})

@router.get("/catalog")
def read_catalog(request: Request, db: Session = Depends(get_db), user = Depends(get_current_user)):
    return templates.TemplateResponse("catalog.html", {"request": request, "user": user})

@router.get("/cart")
def read_cart(request: Request, user = Depends(get_current_user)):
    return templates.TemplateResponse("cart.html", {"request": request, "user": user})

@router.get("/auth")
def read_auth(request: Request, user = Depends(get_current_user)):
    if user:
        # Redirect or just show already logged in
        pass
    return templates.TemplateResponse("auth.html", {"request": request, "user": user})

@router.get("/admin")
def read_admin(request: Request, admin_user = Depends(get_current_admin)):
    return templates.TemplateResponse("admin.html", {"request": request, "user": admin_user})
