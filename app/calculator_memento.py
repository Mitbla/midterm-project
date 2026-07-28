from typing import List
from app.calculation import Calculation

class CalculationMemento:
    """Stores a snapshot state of the calculation history."""
    def __init__(self, history_state: List[Calculation]):
        self._state = list(history_state)

    def get_state(self) -> List[Calculation]:
        return list(self._state)

class MementoCaretaker:
    """Manages undo and redo stacks using history mementos."""
    def __init__(self):
        self._undo_stack: List[CalculationMemento] = []
        self._redo_stack: List[CalculationMemento] = []

    def save(self, history: List[Calculation]):
        self._undo_stack.append(CalculationMemento(history))
        self._redo_stack.clear()

    def undo(self, current_history: List[Calculation]) -> List[Calculation]:
        if not self._undo_stack:
            return current_history
        self._redo_stack.append(CalculationMemento(current_history))
        memento = self._undo_stack.pop()
        return memento.get_state()

    def redo(self, current_history: List[Calculation]) -> List[Calculation]:
        if not self._redo_stack:
            return current_history
        self._undo_stack.append(CalculationMemento(current_history))
        memento = self._redo_stack.pop()
        return memento.get_state()