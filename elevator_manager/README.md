# 🚀 Elevator Management System (EMS)

A clean, object-oriented design and Python implementation of an Elevator Management System (EMS) used to manage multiple elevators inside a building.  
This project demonstrates proper system design principles, scheduling logic, request handling, and elevator movement simulation.

---

## 📚 Table of Contents
- [Introduction](#introduction)
- [Functional Requirements](#functional-requirements)
- [Non-Functional Requirements](#non-functional-requirements)
- [System Architecture](#system-architecture)
- [Class Design](#class-design)
- [Scheduling Algorithm](#scheduling-algorithm)
- [Python Implementation](#python-implementation)
- [How to Run](#how-to-run)
- [Sample Simulation](#sample-simulation)
- [Future Enhancements](#future-enhancements)

---

## 🏢 Introduction

This Elevator Management System is designed to:

- Manage multiple elevators
- Handle floor calls (UP/DOWN)
- Handle internal floor selections
- Schedule the best elevator for a request
- Simulate movement, direction, doors, and stop logic

The design follows clean OOP principles and is suitable for system design interviews, low-level design (LLD), or academic projects.

---

## ✅ Functional Requirements

1. The building can contain multiple elevators.
2. A user can call an elevator from any floor (UP/DOWN direction).
3. A user inside an elevator can select any valid floor.
4. Elevators must display current floor, direction, and state.
5. The system must select the best elevator to handle a new request.
6. Elevators must maintain a queue of pending requests.
7. Elevators must move automatically based on queued requests.
8. The elevator must not exceed capacity.
9. Elevators can be put into maintenance mode.
10. System supports emergency stop/fire mode (optional extension).

---

## ⚙️ Non-Functional Requirements

1. **Safety:** Doors should not close on passengers; emergency stop must work instantly.
2. **Performance:** Average elevator response time should be within acceptable limits.
3. **Reliability:** The system should operate 24/7 with minimal downtime.
4. **Scalability:** Must support multiple elevators and floors.
5. **Fault Tolerance:** If one elevator fails, requests must be reassigned.
6. **Real-Time Processing:** Elevator state and movement updated continuously.
7. **Consistency:** Request queues must remain ordered and collision-free.
8. **User Experience:** Waiting time should be minimized.

---

## 🏗️ System Architecture

The system is divided into the following major components:

- **Building** – owns elevators and floors.
- **Elevator** – stores the current state and request queue.
- **ElevatorManager (Scheduler)** – assigns requests to elevators.
- **Request Objects** – represent internal and external elevator requests.
- **Controller Logic** – handles movement, direction, and door operations.

---

## 🧱 Class Design

### 1. `Building`
Manages floors and elevators.

### 2. `Elevator`
Tracks:
- current floor  
- direction  
- state (IDLE/MOVING/MAINTENANCE)  
- capacity  
- request queue  

### 3. `ExternalRequest`
Represents a user calling the elevator from a floor.

### 4. `InternalRequest`
Represents a passenger selecting a floor inside an elevator.

### 5. `ElevatorManager`
Responsible for:
- dispatching requests  
- selecting the optimal elevator  
- running the simulation step  

---

## 🧮 Scheduling Algorithm

Currently uses **Nearest Elevator (Greedy)**:

- Choose elevator with minimum distance to the request floor
- Ignore elevators in maintenance
- Can be extended to SCAN / LOOK / AI-based scheduling

---

## 🐍 Python Implementation

The Python code includes:

- Enums for direction and elevator state  
- Heap-based request queue  
- Realistic movement step simulation  
- Door opening logic  
- Manager-based request dispatching  

Full implementation is included in `elevator_system.py`.

---

## ▶️ How to Run

```bash
python3 elevator_system.py

## 🧱 UML Class Diagram

```mermaid
classDiagram
    class Building {
        +int totalFloors
        +ElevatorManager manager
        +addElevator(e: Elevator)
    }

    class Elevator {
        +int id
        +int currentFloor
        +Direction direction
        +ElevatorState state
        +int capacity
        +int currentLoad
        +PriorityQueue requestQueue
        +addRequest(floor)
        +move()
        +openDoor()
    }

    class ElevatorManager {
        +List~Elevator~ elevators
        +handleExternalRequest(req)
        +handleInternalRequest(id, req)
        +selectBestElevator(req)
        +step()
    }

    class Request {
        +int floor
    }

    class ExternalRequest {
        +Direction direction
    }

    class InternalRequest {

    }

    Request <|-- ExternalRequest
    Request <|-- InternalRequest

    Building --> ElevatorManager
    ElevatorManager --> Elevator
    Elevator --> Request
