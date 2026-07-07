from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from schemas import ParkingSlotCreate
from model import ParkingModel



def create_parking_slot(parking: ParkingSlotCreate,db: Session):

    new_slot = ParkingModel(
        slot_code=parking.slot_code,
        zone_name=parking.zone_name,
        max_weight=parking.max_weight
    )

    try:
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return new_slot

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Slot code already exists"
        )

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database Error"
        )


def get_all_parking_slots(db: Session):
    return db.query(ParkingModel).all()


def get_parking_slot_by_id(slot_id: int,db: Session):

    parking = db.query(ParkingModel).filter(ParkingModel.id == slot_id).first()

    if parking is None:
        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )

    return parking