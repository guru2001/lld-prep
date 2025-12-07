# ============================================================================
# BEHAVIORAL DESIGN PATTERNS
# ============================================================================
# Patterns concerned with communication between objects and how they operate
# ============================================================================

from abc import ABC, abstractmethod
from typing import List, Optional


# ============================================================================
# OBSERVER PATTERN
# ============================================================================
# Defines a one-to-many dependency between objects so that when one object
# changes state, all its dependents are notified and updated automatically
# ============================================================================

class Observer(ABC):
    @abstractmethod
    def update(self, message: str):
        pass


class ConcreteObserver(Observer):
    def __init__(self, name: str):
        self.name = name
    
    def update(self, message: str):
        print(f"{self.name} received: {message}")


class Subject:
    def __init__(self):
        self._observers: List[Observer] = []
        self._state = None
    
    def attach(self, observer: Observer):
        self._observers.append(observer)
    
    def detach(self, observer: Observer):
        self._observers.remove(observer)
    
    def notify(self, message: str):
        for observer in self._observers:
            observer.update(message)
    
    def set_state(self, state: str):
        self._state = state
        self.notify(f"State changed to: {state}")


# Usage of Observer Pattern
print("=== OBSERVER PATTERN ===")
subject = Subject()
observer1 = ConcreteObserver("Observer 1")
observer2 = ConcreteObserver("Observer 2")

subject.attach(observer1)
subject.attach(observer2)
subject.set_state("Active")
subject.detach(observer2)
subject.set_state("Inactive")
print()


# ============================================================================
# STRATEGY PATTERN
# ============================================================================
# Defines a family of algorithms, encapsulates each one, and makes them
# interchangeable. Strategy lets the algorithm vary independently from clients
# ============================================================================

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> str:
        pass


class CreditCardPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} using Credit Card"


class PayPalPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} using PayPal"


class BankTransferPayment(PaymentStrategy):
    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} using Bank Transfer"


class PaymentProcessor:
    def __init__(self, strategy: PaymentStrategy):
        self._strategy = strategy
    
    def set_strategy(self, strategy: PaymentStrategy):
        self._strategy = strategy
    
    def process_payment(self, amount: float):
        return self._strategy.pay(amount)


# Usage of Strategy Pattern
print("=== STRATEGY PATTERN ===")
processor = PaymentProcessor(CreditCardPayment())
print(processor.process_payment(100.00))

processor.set_strategy(PayPalPayment())
print(processor.process_payment(50.00))

processor.set_strategy(BankTransferPayment())
print(processor.process_payment(200.00))
print()


# ============================================================================
# COMMAND PATTERN
# ============================================================================
# Encapsulates a request as an object, thereby allowing parameterization of
# clients with different requests, queuing of requests, and logging of requests
# ============================================================================

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass
    
    @abstractmethod
    def undo(self):
        pass


class Light:
    def __init__(self):
        self.is_on = False
    
    def turn_on(self):
        self.is_on = True
        print("Light is ON")
    
    def turn_off(self):
        self.is_on = False
        print("Light is OFF")


class LightOnCommand(Command):
    def __init__(self, light: Light):
        self.light = light
    
    def execute(self):
        self.light.turn_on()
    
    def undo(self):
        self.light.turn_off()


class LightOffCommand(Command):
    def __init__(self, light: Light):
        self.light = light
    
    def execute(self):
        self.light.turn_off()
    
    def undo(self):
        self.light.turn_on()


class RemoteControl:
    def __init__(self):
        self.command: Optional[Command] = None
        self.history: List[Command] = []
    
    def set_command(self, command: Command):
        self.command = command
    
    def press_button(self):
        if self.command:
            self.command.execute()
            self.history.append(self.command)
    
    def press_undo(self):
        if self.history:
            last_command = self.history.pop()
            last_command.undo()


# Usage of Command Pattern
print("=== COMMAND PATTERN ===")
light = Light()
light_on = LightOnCommand(light)
light_off = LightOffCommand(light)

remote = RemoteControl()
remote.set_command(light_on)
remote.press_button()
remote.set_command(light_off)
remote.press_button()
remote.press_undo()
print()


# ============================================================================
# CHAIN OF RESPONSIBILITY PATTERN
# ============================================================================
# Gives more than one object a chance to handle a request by linking
# receiving objects together in a chain
# ============================================================================

class Handler(ABC):
    def __init__(self):
        self._next_handler: Optional['Handler'] = None
    
    def set_next(self, handler: 'Handler') -> 'Handler':
        self._next_handler = handler
        return handler
    
    @abstractmethod
    def handle(self, request: str) -> Optional[str]:
        if self._next_handler:
            return self._next_handler.handle(request)
        return None


class MonkeyHandler(Handler):
    def handle(self, request: str) -> Optional[str]:
        if request == "Banana":
            return f"Monkey: I'll eat the {request}"
        return super().handle(request)


class SquirrelHandler(Handler):
    def handle(self, request: str) -> Optional[str]:
        if request == "Nut":
            return f"Squirrel: I'll eat the {request}"
        return super().handle(request)


class DogHandler(Handler):
    def handle(self, request: str) -> Optional[str]:
        if request == "MeatBall":
            return f"Dog: I'll eat the {request}"
        return super().handle(request)


# Usage of Chain of Responsibility Pattern
print("=== CHAIN OF RESPONSIBILITY PATTERN ===")
monkey = MonkeyHandler()
squirrel = SquirrelHandler()
dog = DogHandler()

monkey.set_next(squirrel).set_next(dog)

for food in ["Nut", "Banana", "Coffee", "MeatBall"]:
    result = monkey.handle(food)
    if result:
        print(result)
    else:
        print(f"Nobody wants {food}")
print()


# ============================================================================
# STATE PATTERN
# ============================================================================
# Allows an object to alter its behavior when its internal state changes.
# The object will appear to change its class
# ============================================================================

class State(ABC):
    @abstractmethod
    def handle(self, context: 'Context'):
        pass


class ConcreteStateA(State):
    def handle(self, context: 'Context'):
        print("State A: Transitioning to State B")
        context.set_state(ConcreteStateB())


class ConcreteStateB(State):
    def handle(self, context: 'Context'):
        print("State B: Transitioning to State A")
        context.set_state(ConcreteStateA())


class Context:
    def __init__(self, state: State):
        self._state = state
    
    def set_state(self, state: State):
        self._state = state
    
    def request(self):
        self._state.handle(self)


# Usage of State Pattern
print("=== STATE PATTERN ===")
context = Context(ConcreteStateA())
context.request()
context.request()
context.request()
print()


# ============================================================================
# TEMPLATE METHOD PATTERN
# ============================================================================
# Defines the skeleton of an algorithm in a method, deferring some steps to
# subclasses. Template Method lets subclasses redefine certain steps of an
# algorithm without changing the algorithm's structure
# ============================================================================

class DataProcessor(ABC):
    def process(self):
        """Template method defining the algorithm skeleton"""
        self.read_data()
        self.process_data()
        self.save_data()
    
    @abstractmethod
    def read_data(self):
        pass
    
    @abstractmethod
    def process_data(self):
        pass
    
    @abstractmethod
    def save_data(self):
        pass


class CSVProcessor(DataProcessor):
    def read_data(self):
        print("Reading CSV data...")
    
    def process_data(self):
        print("Processing CSV data...")
    
    def save_data(self):
        print("Saving CSV data...")


class JSONProcessor(DataProcessor):
    def read_data(self):
        print("Reading JSON data...")
    
    def process_data(self):
        print("Processing JSON data...")
    
    def save_data(self):
        print("Saving JSON data...")


# Usage of Template Method Pattern
print("=== TEMPLATE METHOD PATTERN ===")
csv_processor = CSVProcessor()
csv_processor.process()

print()

json_processor = JSONProcessor()
json_processor.process()
print()


# ============================================================================
# ITERATOR PATTERN
# ============================================================================
# Provides a way to access the elements of an aggregate object sequentially
# without exposing its underlying representation
# ============================================================================

class Iterator(ABC):
    @abstractmethod
    def has_next(self) -> bool:
        pass
    
    @abstractmethod
    def next(self):
        pass


class Aggregate(ABC):
    @abstractmethod
    def create_iterator(self) -> Iterator:
        pass


class NumberCollection(Aggregate):
    def __init__(self):
        self._items: List[int] = []
    
    def add(self, item: int):
        self._items.append(item)
    
    def create_iterator(self) -> Iterator:
        return NumberIterator(self._items)


class NumberIterator(Iterator):
    def __init__(self, items: List[int]):
        self._items = items
        self._index = 0
    
    def has_next(self) -> bool:
        return self._index < len(self._items)
    
    def next(self):
        if self.has_next():
            item = self._items[self._index]
            self._index += 1
            return item
        raise StopIteration


# Usage of Iterator Pattern
print("=== ITERATOR PATTERN ===")
collection = NumberCollection()
collection.add(1)
collection.add(2)
collection.add(3)
collection.add(4)
collection.add(5)

iterator = collection.create_iterator()
while iterator.has_next():
    print(f"Iterator: {iterator.next()}")
print()


# ============================================================================
# MEDIATOR PATTERN
# ============================================================================
# Defines an object that encapsulates how a set of objects interact.
# Mediator promotes loose coupling by keeping objects from referring to
# each other explicitly
# ============================================================================

class Mediator(ABC):
    @abstractmethod
    def notify(self, sender: 'Colleague', event: str):
        pass


class Colleague(ABC):
    def __init__(self, mediator: Mediator):
        self._mediator = mediator


class ConcreteColleague1(Colleague):
    def do_a(self):
        print("Colleague 1 does A")
        self._mediator.notify(self, "A")
    
    def do_b(self):
        print("Colleague 1 does B")


class ConcreteColleague2(Colleague):
    def do_c(self):
        print("Colleague 2 does C")
        self._mediator.notify(self, "C")
    
    def do_d(self):
        print("Colleague 2 does D")


class ConcreteMediator(Mediator):
    def __init__(self):
        self._colleague1: Optional[ConcreteColleague1] = None
        self._colleague2: Optional[ConcreteColleague2] = None
    
    def set_colleague1(self, colleague: ConcreteColleague1):
        self._colleague1 = colleague
    
    def set_colleague2(self, colleague: ConcreteColleague2):
        self._colleague2 = colleague
    
    def notify(self, sender: Colleague, event: str):
        if event == "A":
            print("Mediator reacts on A and triggers following operations:")
            if self._colleague2:
                self._colleague2.do_c()
        elif event == "C":
            print("Mediator reacts on C and triggers following operations:")
            if self._colleague1:
                self._colleague1.do_b()
            if self._colleague2:
                self._colleague2.do_d()


# Usage of Mediator Pattern
print("=== MEDIATOR PATTERN ===")
mediator = ConcreteMediator()
colleague1 = ConcreteColleague1(mediator)
colleague2 = ConcreteColleague2(mediator)

mediator.set_colleague1(colleague1)
mediator.set_colleague2(colleague2)

colleague1.do_a()
print()
colleague2.do_c()
print()

