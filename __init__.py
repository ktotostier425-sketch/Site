from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from .database import engine, Base
from .routers import auth, products, pages, orders, admin
import os

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Fishing Gear Store")

# Ensure static folder exists
os.makedirs("app/static", exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Include routers
app.include_router(pages.router)
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(admin.router)

@app.on_event("startup")
def startup_event():
    # Initial data seeding logic could go here
    from .database import SessionLocal
    from .models import User
    from .auth_utils import get_password_hash
    from dotenv import load_dotenv

    load_dotenv()
    admin_email = os.getenv("ADMIN_USER")
    admin_pass = os.getenv("ADMIN_PASS")

    if admin_email and admin_pass:
        db = SessionLocal()
        admin_user = db.query(User).filter(User.email == admin_email).first()
        if not admin_user:
            new_admin = User(
                email=admin_email,
                hashed_password=get_password_hash(admin_pass),
                is_admin=1
            )
            db.add(new_admin)
            db.commit()
        db.close()
