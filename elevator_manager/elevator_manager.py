from enum import Enum
import heapq


# ------------------------------
# ENUMS
# ------------------------------

class Direction(Enum):
    UP = 1
    DOWN = -1
    IDLE = 0

class ElevatorState(Enum):
    MOVING = 1
    IDLE = 2
    MAINTENANCE = 3


# ------------------------------
# REQUEST CLASSES
# ------------------------------

class Request:
    def __init__(self, floor):
        self.floor = floor


class ExternalRequest(Request):
    def __init__(self, floor, direction: Direction):
        super().__init__(floor)
        self.direction = direction


class InternalRequest(Request):
    def __init__(self, floor):
        super().__init__(floor)


# ------------------------------
# ELEVATOR CLASS
# ------------------------------

class Elevator:
    def __init__(self, elevator_id, capacity=10):
        self.id = elevator_id
        self.current_floor = 0
        self.direction = Direction.IDLE
        self.state = ElevatorState.IDLE
        self.capacity = capacity
        self.current_load = 0

        # min-heap, but we'll push positive/negative floor numbers depending on direction
        self.request_queue = []

    def is_full(self):
        return self.current_load >= self.capacity

    def add_request(self, floor):
        heapq.heappush(self.request_queue, floor)

    def update_direction(self):
        if not self.request_queue:
            self.direction = Direction.IDLE
            return

        next_floor = self.request_queue[0]
        if next_floor > self.current_floor:
            self.direction = Direction.UP
        elif next_floor < self.current_floor:
            self.direction = Direction.DOWN
        else:
            self.direction = Direction.IDLE

    def move(self):
        if not self.request_queue:
            self.state = ElevatorState.IDLE
            return

        self.update_direction()
        self.state = ElevatorState.MOVING

        if self.direction == Direction.UP:
            self.current_floor += 1
        elif self.direction == Direction.DOWN:
            self.current_floor -= 1

        # If reached the target floor
        if self.request_queue and self.current_floor == self.request_queue[0]:
            heapq.heappop(self.request_queue)
            self.open_door()

    def open_door(self):
        print(f"Elevator {self.id}: Opening doors at floor {self.current_floor}")

    def __repr__(self):
        return (f"Elevator(id={self.id}, floor={self.current_floor}, "
                f"dir={self.direction}, state={self.state}, "
                f"queue={self.request_queue})")


# ------------------------------
# ELEVATOR MANAGER / SCHEDULER
# ------------------------------

class ElevatorManager:
    def __init__(self):
        self.elevators = []

    def add_elevator(self, elevator):
        self.elevators.append(elevator)

    def handle_external_request(self, req: ExternalRequest):
        elevator = self.select_best_elevator(req)
        elevator.add_request(req.floor)

    def handle_internal_request(self, elevator_id, req: InternalRequest):
        elevator = self.elevators[elevator_id]
        elevator.add_request(req.floor)

    def select_best_elevator(self, req: ExternalRequest):
        # Very simple strategy: Nearest available elevator
        best = None
        best_distance = float('inf')

        for e in self.elevators:
            if e.state == ElevatorState.MAINTENANCE:
                continue

            distance = abs(e.current_floor - req.floor)
            if distance < best_distance:
                best_distance = distance
                best = e

        return best

    def step(self):
        """Simulates one time step: move all elevators."""
        for e in self.elevators:
            e.move()


# ------------------------------
# BUILDING CLASS
# ------------------------------

class Building:
    def __init__(self, floors):
        self.total_floors = floors
        self.manager = ElevatorManager()

    def add_elevator(self, elevator):
        self.manager.add_elevator(elevator)

b = Building(10)
b.add_elevator(Elevator(0))
b.add_elevator(Elevator(1))

b.manager.handle_external_request(ExternalRequest(5, Direction.UP))
b.manager.handle_external_request(ExternalRequest(2, Direction.DOWN))
b.manager.handle_internal_request(0, InternalRequest(7))

for _ in range(12):
    b.manager.step()
    print(b.manager.elevators)
