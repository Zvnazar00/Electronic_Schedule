from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from BusinessLogicLayer.exceptions.business_exceptions import (
    EntityNotFoundError,
    InsufficientPermissionsError,
    ValidationError,
    ConflictError
)
from .routers import schedule_router, user_router

app = FastAPI(
    title="Електронний розклад",
    description="Web-застосунок для управління розкладом занять",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(EntityNotFoundError)
async def entity_not_found_handler(request, exc):
    return HTTPException(status_code=404, detail=exc.message)


@app.exception_handler(InsufficientPermissionsError)
async def insufficient_permissions_handler(request, exc):
    return HTTPException(status_code=403, detail=exc.message)


@app.exception_handler(ValidationError)
async def validation_error_handler(request, exc):
    return HTTPException(status_code=400, detail=exc.message)


@app.exception_handler(ConflictError)
async def conflict_error_handler(request, exc):
    return HTTPException(status_code=409, detail=exc.message)


app.include_router(schedule_router.router, prefix="/api/schedule", tags=["schedule"])
app.include_router(user_router.router, prefix="/api/users", tags=["users"])


@app.get("/")
async def root():
    return {"message": "Електронний розклад API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
