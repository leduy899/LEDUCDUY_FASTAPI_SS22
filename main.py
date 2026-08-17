import time
import uuid
import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware

from routers import auth, users, resources

app = FastAPI(title="API Quản lý Tài nguyên (MySQL)")

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api_logger")

class LogTimingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = uuid.uuid4().hex
        start_time = time.time()
        
        response = await call_next(request)
        
        process_time = time.time() - start_time
        process_time_ms = round(process_time * 1000, 2)
        
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = f"{process_time_ms} ms"
        
        logger.info(
            f"ReqID: {request_id} | {request.method} {request.url.path} | "
            f"Status: {response.status_code} | Time: {process_time_ms}ms"
        )
        
        return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],  
)

app.add_middleware(LogTimingMiddleware)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(resources.router)

@app.get("/health", tags=["Hệ thống"])
def health_check():
    return {"trang_thai": "hoạt động bình thường", "ma_loi": 0}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)