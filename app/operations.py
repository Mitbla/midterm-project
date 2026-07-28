from abc import ABC, abstractmethod
from app.exceptions import OperationError

class Operation(ABC):
    """Abstract Base Class for all arithmetic operations."""
    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        pass

class AddOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        return a + b

class SubtractOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        return a - b

class MultiplyOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        return a * b

class DivideOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise OperationError("Cannot divide by zero.")
        return a / b

class PowerOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        return a ** b

class RootOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        if a < 0 and b % 2 == 0:
            raise OperationError("Cannot take an even root of a negative number.")
        if b == 0:
            raise OperationError("Root degree cannot be zero.")
        return a ** (1 / b)

class ModulusOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise OperationError("Cannot modulo by zero.")
        return a % b

class IntDivideOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise OperationError("Cannot divide by zero.")
        return float(a // b)

class PercentOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise OperationError("Base value cannot be zero for percentage calculation.")
        return (a / b) * 100.0

class AbsDiffOperation(Operation):
    def execute(self, a: float, b: float) -> float:
        return abs(a - b)

class OperationFactory:
    """Factory Design Pattern to encapsulate operation creation."""
    _operations = {
        "add": AddOperation(),
        "subtract": SubtractOperation(),
        "multiply": MultiplyOperation(),
        "divide": DivideOperation(),
        "power": PowerOperation(),
        "root": RootOperation(),
        "modulus": ModulusOperation(),
        "int_divide": IntDivideOperation(),
        "percent": PercentOperation(),
        "abs_diff": AbsDiffOperation(),
    }

    @classmethod
    def get_operation(cls, op_name: str) -> Operation:
        op = cls._operations.get(op_name.lower())
        if not op:
            raise OperationError(f"Unknown operation: '{op_name}'")
        return op