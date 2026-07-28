import pytest
import os
from app.calculator import Calculator
from app.exceptions import CalculatorError

def test_calculator_execution_and_history(tmp_path):
    calc = Calculator()
    
    # Test valid command
    calc.execute_command("add", ["10", "20"])
    assert len(calc.history_mgr.history) == 1
    assert calc.history_mgr.history[0].result == 30
    
    # Test wrong number of arguments
    calc.execute_command("add", ["10"])
    
    # Test history view & help
    calc.execute_command("history", [])
    calc.execute_command("help", [])

    # Test Undo and Redo
    calc.execute_command("undo", [])
    assert len(calc.history_mgr.history) == 0
    
    calc.execute_command("redo", [])
    assert len(calc.history_mgr.history) == 1

    # Test CSV Save & Load
    test_file = os.path.join(tmp_path, "test_history.csv")
    calc.history_mgr.save_to_csv(test_file)
    assert os.path.exists(test_file)

    calc.execute_command("clear", [])
    assert len(calc.history_mgr.history) == 0

    calc.history_mgr.load_from_csv(test_file)
    assert len(calc.history_mgr.history) == 1

def test_calculator_invalid_command_and_missing_file():
    calc = Calculator()
    calc.execute_command("unknown_command", [])
    
    with pytest.raises(CalculatorError, match="History file not found"):
        calc.history_mgr.load_from_csv("non_existent_file.csv")