# app.py
from fastapi import FastAPI, HTTPException, Body
from dataclasses import dataclass, field
from typing import Dict
from datetime import datetime
import threading
import itertools

app = FastAPI()

# Auto-increment class IDs
_id_gen = itertools.count(1)

# In-memory store
@dataclass
class FitnessClass:
    id: int
    title: str
    start_time: str
    duration_minutes: int
    capacity: int
    seats_reserved: int = 0
    bookings: Dict[str, dict] = field(default_factory=dict)   # user_id -> booking
    lock: threading.Lock = field(default_factory=threading.Lock)

CLASSES: Dict[int, FitnessClass] = {}

# ---------------- APIs ----------------

@app.post("/classes")
def create_class(data: dict = Body(...)):
    """
    Create a fitness class.
    Expected JSON:
    {
        "title": "Yoga",
        "start_time": "2025-12-01T07:00:00",
        "duration_minutes": 60,
        "capacity": 10
    }
    """
    cid = next(_id_gen)
    fc = FitnessClass(
        id=cid,
        title=data["title"],
        start_time=data["start_time"],
        duration_minutes=data["duration_minutes"],
        capacity=data["capacity"]
    )
    CLASSES[cid] = fc

    return {
        "id": fc.id,
        "title": fc.title,
        "start_time": fc.start_time,
        "duration_minutes": fc.duration_minutes,
        "capacity": fc.capacity,
        "seats_reserved": fc.seats_reserved,
        "available_seats": fc.capacity - fc.seats_reserved
    }


@app.get("/classes")
def list_classes():
    """List all classes."""
    return [
        {
            "id": fc.id,
            "title": fc.title,
            "start_time": fc.start_time,
            "duration_minutes": fc.duration_minutes,
            "capacity": fc.capacity,
            "seats_reserved": fc.seats_reserved,
            "available_seats": fc.capacity - fc.seats_reserved
        }
        for fc in CLASSES.values()
    ]


@app.post("/classes/{class_id}/book")
def book_class(class_id: int, data: dict = Body(...)):
    """Book a seat in a class."""
    user_id = data["user_id"]
    fc = CLASSES.get(class_id)
    if not fc:
        raise HTTPException(404, "class not found")

    with fc.lock:
        # Already booked
        if user_id in fc.bookings and not fc.bookings[user_id]["canceled"]:
            raise HTTPException(409, "already booked")

        # Capacity full
        if fc.seats_reserved >= fc.capacity:
            raise HTTPException(409, "class full")

        # Create booking
        fc.bookings[user_id] = {
            "user_id": user_id,
            "created_at": datetime.utcnow().isoformat(),
            "canceled": False
        }
        fc.seats_reserved += 1

    return {"status": "booked", "class_id": class_id, "user_id": user_id}


@app.post("/classes/{class_id}/cancel")
def cancel_booking(class_id: int, data: dict = Body(...)):
    """Cancel a booking."""
    user_id = data["user_id"]
    fc = CLASSES.get(class_id)
    if not fc:
        raise HTTPException(404, "class not found")

    with fc.lock:
        b = fc.bookings.get(user_id)
        if not b or b["canceled"]:
            raise HTTPException(404, "booking not found")

        b["canceled"] = True
        fc.seats_reserved -= 1

    return {"status": "canceled", "class_id": class_id, "user_id": user_id}

