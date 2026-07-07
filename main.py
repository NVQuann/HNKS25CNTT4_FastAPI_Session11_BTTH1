from datetime import datetime
from fastapi import FastAPI, Depends, Request, HTTPException
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from parking_services import create_parking_slot,get_all_parking_slots,get_parking_slot_by_id
from fastapi.responses import JSONResponse
from schemas import ParkingSlotCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Parking Slot API")

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "message": exc.detail,
            "error": "Error",
            "data": None,
            "path": request.url.path,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
    )



@app.post("/parking-slots", status_code=201)
def create(
    parking: ParkingSlotCreate,
    request: Request,
    db: Session = Depends(get_db)
):

    result = create_parking_slot(parking, db)

    return {
        "statusCode": 201,
        "message": "Thêm vị trí đỗ xe thành công",
        "error": None,
        "data": {
            "id": result.id,
            "slot_code": result.slot_code,
            "zone_name": result.zone_name,
            "max_weight": result.max_weight,
            "is_available": result.is_available
        },
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/parking-slots")
def get_all(
    request: Request,
    db: Session = Depends(get_db)
):

    parking_list = get_all_parking_slots(db)

    data = []

    for item in parking_list:
        data.append({
            "id": item.id,
            "slot_code": item.slot_code,
            "zone_name": item.zone_name,
            "max_weight": item.max_weight,
            "is_available": item.is_available
        })

    return {
        "statusCode": 200,
        "message": "Lấy danh sách vị trí đỗ xe thành công",
        "error": None,
        "data": data,
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/parking-slots/{slot_id}")
def get_by_id(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    parking = get_parking_slot_by_id(slot_id, db)

    return {
        "statusCode": 200,
        "message": "Lấy chi tiết vị trí đỗ xe thành công",
        "error": None,
        "data": {
            "id": parking.id,
            "slot_code": parking.slot_code,
            "zone_name": parking.zone_name,
            "max_weight": parking.max_weight,
            "is_available": parking.is_available
        },
        "path": request.url.path,
        "timestamp": datetime.utcnow().isoformat()
    }