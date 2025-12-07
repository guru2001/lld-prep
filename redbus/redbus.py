from dataclasses import dataclass, field
from typing import List, Dict
from threading import Lock
from datetime import datetime
from enum import Enum, auto
import itertools

# -------------------
# Enums
# -------------------

class BookingStatus(Enum):
    CONFIRMED = auto()
    CANCELLED = auto()

# -------------------
# Core Entities
# -------------------

@dataclass
class User:
    user_id: int
    name: str
    email: str
    booking_history: List[int] = field(default_factory=list)

@dataclass
class Bus:
    bus_id: int
    name: str
    total_seats: int

@dataclass
class Trip:
    trip_id: int
    bus: Bus
    source: str
    destination: str
    departure_time: datetime
    seat_map: List[bool] = field(init=False)
    lock: Lock = field(default_factory=Lock, init=False)

    def __post_init__(self):
        self.seat_map = [True] * self.bus.total_seats  # True = available

    def reserve_seats(self, seats: List[int]):
        with self.lock:
            for seat_no in seats:
                if seat_no >= self.bus.total_seats or not self.seat_map[seat_no]:
                    raise ValueError(f"Seat {seat_no} not available")
            for seat_no in seats:
                self.seat_map[seat_no] = False

    def cancel_seats(self, seats: List[int]):
        with self.lock:
            for seat_no in seats:
                if seat_no < self.bus.total_seats:
                    self.seat_map[seat_no] = True

@dataclass
class Booking:
    booking_id: int
    user_id: int
    trip_id: int
    seats: List[int]
    status: BookingStatus = BookingStatus.CONFIRMED

# -------------------
# Managers
# -------------------

class UserManager:
    def __init__(self):
        self.users: Dict[int, User] = {}

    def add_user(self, user: User):
        self.users[user.user_id] = user

    def get_user(self, user_id: int) -> User:
        return self.users.get(user_id)

class TripManager:
    def __init__(self):
        self.trips: Dict[int, Trip] = {}

    def add_trip(self, trip: Trip):
        self.trips[trip.trip_id] = trip

    def get_trip(self, trip_id: int) -> Trip:
        return self.trips.get(trip_id)

class BookingManager:
    def __init__(self):
        self.bookings: Dict[int, Booking] = {}
        self.booking_counter = itertools.count(1)  # Thread-safe counter

    def book_seats(self, user: User, trip: Trip, seats: List[int]) -> Booking:
        trip.reserve_seats(seats)  # Trip handles locking

        booking_id = next(self.booking_counter)
        booking = Booking(booking_id, user.user_id, trip.trip_id, seats)
        self.bookings[booking_id] = booking
        user.booking_history.append(booking_id)
        return booking

    def cancel_booking(self, booking_id: int, trip: Trip):
        booking = self.bookings.get(booking_id)
        if booking and booking.status == BookingStatus.CONFIRMED:
            trip.cancel_seats(booking.seats)
            booking.status = BookingStatus.CANCELLED

# -------------------
# Example Usage
# -------------------

if __name__ == "__main__":
    user_manager = UserManager()
    trip_manager = TripManager()
    booking_manager = BookingManager()

    # Add a user
    user = User(1, "Alice", "alice@example.com")
    user_manager.add_user(user)

    # Add a bus and trip
    bus = Bus(1, "Volvo AC", 40)
    trip = Trip(1, bus, "Bangalore", "Hyderabad", datetime.strptime("2025-10-27 08:00", "%Y-%m-%d %H:%M"))
    trip_manager.add_trip(trip)

    # Book seats
    booking = booking_manager.book_seats(user_manager.get_user(1), trip_manager.get_trip(1), [0, 1, 2])
    print(f"Booking Confirmed: {booking.booking_id}, Seats: {booking.seats}")
    print(f"User Booking History: {user_manager.get_user(1).booking_history}")

    # Cancel booking example
    booking_manager.cancel_booking(booking.booking_id, trip)
    print(f"Booking Status after cancellation: {booking.status}")
