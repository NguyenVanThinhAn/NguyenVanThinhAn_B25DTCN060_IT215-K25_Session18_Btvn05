from fastapi import FastAPI,HTTPException,status,Request
from fastapi.responses import JSONResponse
from app.database import Base,engine
from app.routers import student, workshop, registration
from app.schemas import default

app = FastAPI()

base_response = default.BaseResponse

Base.metadata.create_all(bind=engine)

app.include_router(student.router)
app.include_router(workshop.router)
app.include_router(registration.router)

@app.exception_handler(HTTPException)
def excp_handler(request: Request, exc: HTTPException):
    response = base_response.create(
        exc.status_code,
        "Failed",
        None,
        exc.detail,
        None,
        request.url.path
    )

    return JSONResponse(
        status_code=response["status_code"],
        content=response
    )


@app.exception_handler(Exception)
def excp_handler(request: Request, exc: Exception):
    response = base_response.create(
        status.HTTP_500_INTERNAL_SERVER_ERROR,
        None,
        None,
        str(exc),
        None,
        request.url.path
    )

    return JSONResponse(
        status_code=response["status_code"],
        content=response
    )