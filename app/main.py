import time
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from app.routes.upload import router as upload_router
from app.routes.train import router as train_router
from app.routes.predict import router as predict_router
from app.routes.monitoring import router as monitor_router
from app.routes.model_mgmt import router as model_mgmt_router
from app.config import settings

app = FastAPI(title=settings.APP_NAME)

templates = Jinja2Templates(directory="templates")

# Middleware for production logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    print(f"METHOD: {request.method} PATH: {request.url.path} STATUS: {response.status_code} TIME: {process_time:.2f}ms")
    return response

app.include_router(upload_router)
app.include_router(train_router)
app.include_router(predict_router)
app.include_router(monitor_router)
app.include_router(model_mgmt_router)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.API_PORT)
