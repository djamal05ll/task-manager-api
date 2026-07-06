from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import auth, tasks

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/")
async def root():
    return {"message": "Task Manager API работает!"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}