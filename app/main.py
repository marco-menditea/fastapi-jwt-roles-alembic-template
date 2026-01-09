from fastapi import FastAPI, Depends
from app.core.config import settings
from app.modules.security.routes import router as security_router
from app.core.security import require_roles

app = FastAPI(title=settings.app_name)

app.include_router(security_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/admin-only")
def only_admin(user=Depends(require_roles("ADMIN"))):
    return {"msg": "solo admin ve esto"}