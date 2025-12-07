from dataclasses import dataclass, field
from typing import List, Dict
from threading import Lock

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
class Movie:
    movie_id: int
    title: str
    duration: int  # in minutes
    genre: str
    language: str

@dataclass
class Hall:
    hall_id: int
    name: str
    rows: int
    cols: int
    seat_map: List[List[bool]] = field(init=False)
    lock: Lock = field(default_factory=Lock, init=False)

    def __post_init__(self):
        self.seat_map = [[True for _ in range(self.cols)] for _ in range(self.rows)]

@dataclass
class Theater:
    theater_id: int
    name: str
    location: str
    halls: List[Hall] = field(default_factory=list)

@dataclass
class Show:
    show_id: int
    movie: Movie
    hall: Hall
    start_time: str

@dataclass
class Booking:
    booking_id: int
    user_id: int
    show_id: int
    seats: List[tuple]  # (row, col)
    status: str = "CONFIRMED"

# -------------------
# Managers (SRP)
# -------------------

class UserManager:
    def __init__(self):
        self.users: Dict[int, User] = {}

    def add_user(self, user: User):
        self.users[user.user_id] = user

    def get_user(self, user_id: int) -> User:
        return self.users.get(user_id)

class MovieManager:
    def __init__(self):
        self.movies: Dict[int, Movie] = {}

    def add_movie(self, movie: Movie):
        self.movies[movie.movie_id] = movie

    def get_movie(self, movie_id: int) -> Movie:
        return self.movies.get(movie_id)

class TheaterManager:
    def __init__(self):
        self.theaters: Dict[int, Theater] = {}

    def add_theater(self, theater: Theater):
        self.theaters[theater.theater_id] = theater

    def get_theater(self, theater_id: int) -> Theater:
        return self.theaters.get(theater_id)

class ShowManager:
    def __init__(self):
        self.shows: Dict[int, Show] = {}

    def add_show(self, show: Show):
        self.shows[show.show_id] = show

    def get_show(self, show_id: int) -> Show:
        return self.shows.get(show_id)

class BookingManager:
    def __init__(self):
        self.bookings: Dict[int, Booking] = {}
        self.booking_counter: int = 1

    def book_seats(self, user: User, show: Show, seats: List[tuple]) -> Booking:
        hall = show.hall
        with hall.lock:
            # Check seat availability
            for row, col in seats:
                if row >= hall.rows or col >= hall.cols or not hall.seat_map[row][col]:
                    raise ValueError(f"Seat ({row},{col}) not available")
            # Mark seats as booked
            for row, col in seats:
                hall.seat_map[row][col] = False

            booking = Booking(self.booking_counter, user.user_id, show.show_id, seats)
            self.bookings[self.booking_counter] = booking
            user.booking_history.append(self.booking_counter)
            self.booking_counter += 1
            return booking

# -------------------
# Example Usage
# -------------------

if __name__ == "__main__":
    # Managers
    user_manager = UserManager()
    movie_manager = MovieManager()
    theater_manager = TheaterManager()
    show_manager = ShowManager()
    booking_manager = BookingManager()

    # Add a user
    user = User(1, "Alice", "alice@example.com")
    user_manager.add_user(user)

    # Add a movie
    movie = Movie(1, "Avatar", 180, "Sci-Fi", "English")
    movie_manager.add_movie(movie)

    # Add a theater and hall
    hall = Hall(1, "Hall 1", 5, 5)  # 5x5 seats
    theater = Theater(1, "PVR Cinemas", "Bangalore", [hall])
    theater_manager.add_theater(theater)

    # Add a show
    show = Show(1, movie, hall, "18:00")
    show_manager.add_show(show)

    # Book seats
    booking = booking_manager.book_seats(user_manager.get_user(1), show_manager.get_show(1), [(0,0), (0,1)])
    print(f"Booking Confirmed: {booking.booking_id}, Seats: {booking.seats}")
    print(f"User Booking History: {user_manager.get_user(1).booking_history}")
