import threading
from enum import Enum, auto
from datetime import datetime
import math, uuid
from typing import Optional, Dict, List
from dataclasses import dataclass


class SpotSize(Enum):
    SMALL = auto()
    MEDIUM = auto()
    LARGE = auto()


class VehicleType(Enum):
    MOTORCYCLE = auto()
    CAR = auto()
    BUS = auto()


VEHICLE_TO_SPOT = {
    VehicleType.MOTORCYCLE: SpotSize.SMALL,
    VehicleType.CAR: SpotSize.MEDIUM,
    VehicleType.BUS: SpotSize.LARGE,
}


@dataclass
class Vehicle:
    vehicle_id: str
    vehicle_type: VehicleType


@dataclass
class Spot:
    spot_id: str
    floor: int
    size: SpotSize
    is_free: bool = True
    vehicle: Optional[Vehicle] = None

    def park(self, v: Vehicle):
        if not self.is_free:
            raise ValueError("Spot already occupied")
        self.vehicle = v
        self.is_free = False

    def leave(self):
        self.vehicle = None
        self.is_free = True


class Floor:
    def __init__(self, floor_number: int):
        self.floor_number = floor_number
        self.spots: Dict[str, Spot] = {}
        self.free_by_size: Dict[SpotSize, List[str]] = {s: [] for s in SpotSize}
        self.lock = threading.Lock()

    def add_spot(self, spot: Spot):
        self.spots[spot.spot_id] = spot
        if spot.is_free:
            self.free_by_size[spot.size].append(spot.spot_id)

    def find_free_by_size(self, size: SpotSize) -> Optional[Spot]:
        if not self.free_by_size[size]:
            return None
        sid = self.free_by_size[size][0]
        return self.spots[sid]

    def occupy_spot(self, spot_id: str):
        spot = self.spots[spot_id]
        if spot_id in self.free_by_size[spot.size]:
            self.free_by_size[spot.size].remove(spot_id)
        spot.is_free = False

    def free_spot(self, spot_id: str):
        spot = self.spots[spot_id]
        spot.is_free = True
        self.free_by_size[spot.size].append(spot_id)


# -------- Strategy base class --------
class ParkingStrategy:
    def find_spot(self, floors: Dict[int, Floor], needed_size: SpotSize) -> Optional[tuple]:
        raise NotImplementedError


# -------- Best Fit Strategy --------
class BestFitStrategy(ParkingStrategy):
    def find_spot(self, floors: Dict[int, Floor], needed_size: SpotSize) -> Optional[tuple]:
        for fnum, floor in sorted(floors.items()):
            with floor.lock:
                for size in SpotSize:
                    if size.value < needed_size.value:
                        continue
                    spot = floor.find_free_by_size(size)
                    if spot and spot.is_free:
                        floor.occupy_spot(spot.spot_id)
                        return (floor, spot)
        return None


# -------- Fee Calculator --------
class FeeCalculator:
    RATES = {VehicleType.MOTORCYCLE: 10, VehicleType.CAR: 20, VehicleType.BUS: 50}

    @staticmethod
    def compute_fee(v_type, start, end):
        duration = end - start
        hours = math.ceil(duration.total_seconds() / 3600)
        return hours * FeeCalculator.RATES[v_type]


# -------- Ticket --------
@dataclass
class Ticket:
    ticket_id: str
    vehicle_id: str
    vehicle_type: VehicleType
    spot_id: str
    floor: int
    start_time: datetime


# -------- Parking Lot --------
class ParkingLot:
    def __init__(self, num_floors: int, spots_config: Dict[SpotSize, int], strategy=None):
        self.floors: Dict[int, Floor] = {}
        self.tickets: Dict[str, Ticket] = {}
        self.strategy = strategy or BestFitStrategy()

        for f in range(1, num_floors + 1):
            floor = Floor(f)
            for size, count in spots_config.items():
                for i in range(1, count + 1):
                    sid = f"F{f}-{size.name}-{i}"
                    floor.add_spot(Spot(sid, f, size))
            self.floors[f] = floor

    def park_vehicle(self, vehicle: Vehicle) -> Optional[Ticket]:
        needed_size = VEHICLE_TO_SPOT[vehicle.vehicle_type]
        result = self.strategy.find_spot(self.floors, needed_size)
        if not result:
            print(f"No spot for {vehicle.vehicle_id}")
            return None

        floor, spot = result
        # spot is already marked occupied
        spot.park(vehicle)
        ticket = Ticket(str(uuid.uuid4()), vehicle.vehicle_id, vehicle.vehicle_type,
                        spot.spot_id, spot.floor, datetime.now())
        self.tickets[ticket.ticket_id] = ticket
        return ticket  # removed invalid manual release

    def unpark_vehicle(self, ticket_id: str) -> Optional[int]:
        ticket = self.tickets.get(ticket_id)
        if not ticket:
            return None
        floor = self.floors[ticket.floor]
        spot = floor.spots[ticket.spot_id]
        with floor.lock:
            spot.leave()
            floor.free_spot(ticket.spot_id)
        fee = FeeCalculator.compute_fee(ticket.vehicle_type, ticket.start_time, datetime.now())
        del self.tickets[ticket_id]
        return fee


# -------- Demo with concurrency --------
import time

lot = ParkingLot(2, {SpotSize.SMALL: 2, SpotSize.MEDIUM: 2, SpotSize.LARGE: 1})
vehicles = [
    Vehicle("V1", VehicleType.CAR),
    Vehicle("V2", VehicleType.CAR),
    Vehicle("V3", VehicleType.CAR),
    Vehicle("V4", VehicleType.MOTORCYCLE)
]

def park_vehicle(v):
    t = lot.park_vehicle(v)
    if t:
        print(f"{v.vehicle_id} parked at {t.spot_id}")
        time.sleep(1)
        fee = lot.unpark_vehicle(t.ticket_id)
        print(f"{v.vehicle_id} exited with fee {fee}")
    else:
        print(f"{v.vehicle_id} couldn't find spot")

threads = [threading.Thread(target=park_vehicle, args=(v,)) for v in vehicles]
for t in threads:
    t.start()
for t in threads:
    t.join()
