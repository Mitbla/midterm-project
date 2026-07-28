import pytest
from app.operations import OperationFactory
from app.exceptions import OperationError

def test_all_operations():
    assert OperationFactory.get_operation("add").execute(2, 3) == 5
    assert OperationFactory.get_operation("subtract").execute(5, 2) == 3
    assert OperationFactory.get_operation("multiply").execute(4, 3) == 12
    assert OperationFactory.get_operation("divide").execute(10, 2) == 5
    assert OperationFactory.get_operation("power").execute(2, 3) == 8
    assert OperationFactory.get_operation("root").execute(8, 3) == 2
    assert OperationFactory.get_operation("modulus").execute(10, 3) == 1
    assert OperationFactory.get_operation("int_divide").execute(10, 3) == 3
    assert OperationFactory.get_operation("percent").execute(50, 200) == 25
    assert OperationFactory.get_operation("abs_diff").execute(3, 10) == 7

def test_operation_error_handling():
    with pytest.raises(OperationError, match="Cannot divide by zero."):
        OperationFactory.get_operation("divide").execute(5, 0)

    with pytest.raises(OperationError, match="Cannot divide by zero."):
        OperationFactory.get_operation("int_divide").execute(5, 0)

    with pytest.raises(OperationError, match="Cannot modulo by zero."):
        OperationFactory.get_operation("modulus").execute(5, 0)

    with pytest.raises(OperationError, match="Base value cannot be zero"):
        OperationFactory.get_operation("percent").execute(50, 0)

    with pytest.raises(OperationError, match="Cannot take an even root"):
        OperationFactory.get_operation("root").execute(-4, 2)

    with pytest.raises(OperationError, match="Root degree cannot be zero."):
        OperationFactory.get_operation("root").execute(4, 0)

    with pytest.raises(OperationError, match="Unknown operation"):
        OperationFactory.get_operation("invalid_op")