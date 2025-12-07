Principles and Design Patterns used in the Refactored Booking System

---

1. **SOLID Principles**

* **Single Responsibility Principle (SRP)**

  * Each class has a single responsibility:

    * `User` → user data
    * `Bus` → bus info
    * `Trip` → trip info and seat management
    * `Booking` → booking data
    * `UserManager`, `TripManager`, `BookingManager` → manage respective entities
  * `Trip` handles its own seat reservations, reducing responsibility in `BookingManager`.

* **Open/Closed Principle (OCP)**

  * Classes are open for extension but closed for modification:

    * Adding new booking statuses is easy with `BookingStatus` enum.
    * New features like cancellation can be added without modifying existing core classes.

* **Liskov Substitution Principle (LSP)**

  * Not directly applicable here (no inheritance hierarchy), but any subclass of `User`, `Bus`, or `Trip` could replace the parent without breaking code.

* **Interface Segregation Principle (ISP)**

  * No large interfaces; each manager exposes only relevant methods (`add_user`, `get_user`, `book_seats`, etc.).

* **Dependency Inversion Principle (DIP)**

  * High-level modules (`BookingManager`) depend on abstractions (`Trip.reserve_seats`) rather than concrete implementation details.

---

2. **Design Patterns**

* **Manager Pattern (similar to Repository pattern)**

  * `UserManager`, `TripManager`, `BookingManager` handle storage and retrieval of entities.

* **Factory / Counter Pattern**

  * `itertools.count()` acts like a factory for unique booking IDs.

* **Thread-Safe Locking (Concurrency Pattern)**

  * `Trip` uses `threading.Lock` to ensure safe seat booking in concurrent environments.

* **Enum Pattern**

  * `BookingStatus` replaces magic strings with a type-safe enumeration.

---

3. **Other Concepts**

* **Encapsulation**

  * `Trip.reserve_seats()` hides the internal seat map logic.

* **Composition over Inheritance**

  * `Trip` contains a `Bus` object rather than inheriting from it.

* **Exception Handling**

  * Booking invalid seats raises `ValueError`, keeping the system robust.

* **Separation of Concerns**

  * User, Trip, and Booking data are separated from booking logic.

---

Overall, this design is modular, thread-safe, and easily extensible, adhering to clean code principles and interview-level low-level design standards.
