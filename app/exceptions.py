class CalculatorError(Exception):
    """Base exception class for Calculator errors."""
    pass

class OperationError(CalculatorError):
    """Raised when an invalid operation or math error occurs (e.g. division by zero)."""
    pass

class ValidationError(CalculatorError):
    """Raised when user input fails validation."""
    pass