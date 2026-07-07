from fastapi import HTTPException, status
from models import ParkingSlotModel

def create_slot(db, slot):

    old = db.query(ParkingSlotModel).filter(ParkingSlotModel.slot_code == slot.slot_code).first()

    if old:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Slot code already exists")
    try:
        new_slot = ParkingSlotModel(
            slot_code=slot.slot_code,
            zone_name=slot.zone_name,
            max_weight=slot.max_weight
        )
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return new_slot
    except:
        db.rollback()
        raise

def get_all_slots(db):
    return db.query(ParkingSlotModel).all()


def get_slot_by_id(db, slot_id):
    slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    if slot is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Parking slot not found")

    return slot