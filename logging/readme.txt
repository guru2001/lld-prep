Async Logging Framework - SOLID and Design Pattern Summary
-----------------------------------------------------------

1. SOLID Principles Applied
---------------------------
S - Single Responsibility: Each class has one responsibility (Logger, FileStore, DBStore, S3Store).
O - Open/Closed: New storage types or log levels can be added without modifying core code.
L - Liskov Substitution: All LogStore subclasses can replace the base LogStore interface.
I - Interface Segregation: LogStore defines only one method (write), simple and focused.
D - Dependency Inversion: AsyncLogger depends on abstract LogStore, not on concrete classes.

2. Design Patterns Used
-----------------------
1. Strategy Pattern
   - Each LogStore subclass (File, DB, S3) defines a different logging strategy.
   - Logger delegates writing logic to these interchangeable strategies.

2. Factory Pattern
   - Used for creating LogStore instances without exposing instantiation logic.
   - Future stores (e.g., Kafka, CloudWatch) can be added via the factory.

3. Observer Pattern
   - Logger notifies multiple storage backends simultaneously (File, DB, S3).
   - Each store acts as an observer receiving the same log event.

4. Singleton Pattern (Optional)
   - Ensures only one global logger instance is used across the app.

5. Producer–Consumer Pattern
   - Async logger uses a queue and background thread.
   - Producers enqueue log events, consumer processes them asynchronously.

Benefits:
- Thread-safe async logging.
- Extensible for new storage or log levels.
- Decoupled, maintainable design following SOLID principles.
