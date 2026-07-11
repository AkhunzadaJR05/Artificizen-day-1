"""Day 5 - routers + middleware + CORS + global error handler."""
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from routers import users, auth

app = FastAPI(title="Day 5 - Structure")

# Q1: one router per file, registered with prefix + tags
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])

# Q3: CORS - only the local frontend origin
app.add_middleware(CORSMiddleware,
                   allow_origins=["http://localhost:3000"],
                   allow_methods=["*"], allow_headers=["*"])


# Q2: log every request
@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    print(f"{request.method} {request.url.path} -> {response.status_code}")
    return response


# Q4: consistent error shape everywhere
@app.exception_handler(HTTPException)
async def http_exc_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code,
                        content={"error": True, "detail": exc.detail,
                                 "status": exc.status_code})
