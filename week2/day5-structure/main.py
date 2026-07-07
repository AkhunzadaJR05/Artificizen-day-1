"""
Day 5 — app assembly: routers + middleware + CORS + error handler. Fill the TODOs.
"""
from fastapi import FastAPI  # , Request, HTTPException
# from fastapi.responses import JSONResponse
# from fastapi.middleware.cors import CORSMiddleware
# from routers import users, auth

app = FastAPI(title="Day 5 — Structure")

# Q1: register routers
# app.include_router(auth.router, prefix="/auth", tags=["auth"])
# app.include_router(users.router, prefix="/users", tags=["users"])

# Q2: request logging middleware
# @app.middleware("http")
# async def log_requests(request: Request, call_next):
#     response = await call_next(request)
#     print(f"{request.method} {request.url.path} -> {response.status_code}")
#     return response

# Q3: CORS
# app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"],
#                    allow_methods=["*"], allow_headers=["*"])

# Q4: global exception handler
# @app.exception_handler(HTTPException)
# async def http_exc_handler(request: Request, exc: HTTPException):
#     return JSONResponse(status_code=exc.status_code,
#                         content={"error": True, "detail": exc.detail, "status": exc.status_code})
