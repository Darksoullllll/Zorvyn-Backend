from fastapi import FastAPI
from api.user_routes import router as user_router
from api.record_routes import router as record_router
from api.dashboard_routes import router as dashboard_router
from fastapi.responses import RedirectResponse

from db.tables import metadata
from db.engine import engine

metadata.create_all(engine)

app = FastAPI(
    title = "Finance Backend",
    description = "Finance Backend API",
    version = "1.0.0"
)

@app.get("/")
def root():
    return RedirectResponse(url="/docs")

@app.get("/health")
def health_check():
    return {"message": "OK"}

app.include_router(user_router,prefix="/users",tags=["Users"])
app.include_router(record_router,prefix="/records",tags=["Records"])
app.include_router(dashboard_router,prefix="/dashboard",tags=["Dashboard"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8080, reload=True)