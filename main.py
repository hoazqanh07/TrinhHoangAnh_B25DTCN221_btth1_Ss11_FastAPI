from fastapi import FastAPI, Depends, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi import HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from database import Base, engine, get_db
from schema import ParkingSlotCreate
import use_service

Base.metadata.create_all(bind=engine)

app = FastAPI()


def response(statusCode, message, error, data, path):
    return {
        "statusCode": statusCode,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now().isoformat()
    }


@app.post("/parking-slots", status_code=status.HTTP_201_CREATED)
def create_slot(
    slot: ParkingSlotCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    data = use_service.create_slot(db, slot)

    return response(
        201,
        "Thêm vị trí đỗ xe thành công",
        None,
        data,
        str(request.url.path)
    )


@app.get("/parking-slots")
def get_all_slots(
    request: Request,
    db: Session = Depends(get_db)
):
    data = use_service.get_all_slots(db)

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        data,
        str(request.url.path)
    )


@app.get("/parking-slots/{slot_id}")
def get_slot(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    data = use_service.get_slot_by_id(db, slot_id)

    return response(
        200,
        "Lấy chi tiết thành công",
        None,
        data,
        str(request.url.path)
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=response(
            exc.status_code,
            exc.detail,
            "Not Found",
            None,
            str(request.url.path)
        )
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content=response(
            422,
            "Validation Error",
            "Invalid input",
            None,
            str(request.url.path)
        )
    )