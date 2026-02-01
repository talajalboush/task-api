from fastapi import FastAPI
from fastapi import APIRouter

from app.api.users import router as users_router
from app.api.auth import router as auth_router
from app.api.tasks import router as tasks_router
from app.api.programs import router as programs_router
from app.api.projects import router as projects_router
from app.api.risks import router as risks_router

app = FastAPI(title="Task Management API")
router = APIRouter(prefix="/tasks", tags=["Tasks"])



@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(users_router)
app.include_router(auth_router)
app.include_router(tasks_router)
app.include_router(programs_router)
app.include_router(projects_router)
app.include_router(risks_router)