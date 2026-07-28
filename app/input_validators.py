from app.exceptions import ValidationError
from app.calculator_config import Config

def validate_number(value_str: str) -> float:
    """Validates and converts input string to float within configured maximum values."""
    try:
        val = float(value_str)
    except (ValueError, TypeError):
        raise ValidationError(f"Invalid input: '{value_str}' is not a valid number.")

    if abs(val) > Config.MAX_INPUT_VALUE:
        raise ValidationError(
            f"Input value {val} exceeds maximum allowed limit of {Config.MAX_INPUT_VALUE}."
        )
    return val