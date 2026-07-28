import pytest
from app.calculation import Calculation
from app.input_validators import validate_number
from app.exceptions import ValidationError

def test_calculation_creation_and_dict():
    calc = Calculation.create("add", 5, 5)
    assert calc.result == 10
    
    calc_dict = calc.to_dict()
    assert calc_dict["operation"] == "add"
    assert calc_dict["result"] == 10.0
    
    calc_restored = Calculation.from_dict(calc_dict)
    assert calc_restored.result == 10.0
    assert "add" in repr(calc)

def test_input_validation():
    assert validate_number("42.5") == 42.5
    
    with pytest.raises(ValidationError, match="not a valid number"):
        validate_number("not_a_number")
        
    with pytest.raises(ValidationError, match="exceeds maximum allowed limit"):
        validate_number("1e12")