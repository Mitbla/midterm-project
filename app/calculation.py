from datetime import datetime
from app.operations import OperationFactory
from app.calculator_config import Config

class Calculation:
    """Represents an individual calculation event with timestamp and serialization methods."""
    def __init__(self, operation: str, a: float, b: float, result: float, timestamp: str = None):
        self.operation = operation
        self.a = a
        self.b = b
        self.result = round(result, Config.PRECISION)
        self.timestamp = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @classmethod
    def create(cls, operation: str, a: float, b: float) -> "Calculation":
        op_instance = OperationFactory.get_operation(operation)
        res = op_instance.execute(a, b)
        return cls(operation, a, b, res)

    def to_dict(self) -> dict:
        return {
            "operation": self.operation,
            "a": self.a,
            "b": self.b,
            "result": self.result,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Calculation":
        return cls(
            operation=data["operation"],
            a=float(data["a"]),
            b=float(data["b"]),
            result=float(data["result"]),
            timestamp=str(data["timestamp"]),
        )

    def __repr__(self) -> str:
        return f"{self.a} {self.operation} {self.b} = {self.result} [{self.timestamp}]"