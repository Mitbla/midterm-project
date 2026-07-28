from abc import ABC, abstractmethod
import os
import pandas as pd
from typing import List
from app.calculation import Calculation
from app.calculator_config import Config
from app.logger import logger
from app.exceptions import CalculatorError

class Observer(ABC):
    """Abstract Observer interface for calculation events."""
    @abstractmethod
    def update(self, calculation: Calculation, history: List[Calculation]):
        pass

class LoggingObserver(Observer):
    """Observer that logs each executed calculation to a log file."""
    def update(self, calculation: Calculation, history: List[Calculation]):
        logger.info(f"Calculation Performed: {calculation}")

class AutoSaveObserver(Observer):
    """Observer that triggers auto-saving history to CSV using pandas."""
    def __init__(self, history_manager: "HistoryManager"):
        self.history_manager = history_manager

    def update(self, calculation: Calculation, history: List[Calculation]):
        if Config.AUTO_SAVE:
            try:
                self.history_manager.save_to_csv()
            except Exception as e:  # pragma: no cover
                logger.error(f"Auto-save failed: {e}")

class HistoryManager:
    """Subject/Publisher managing calculation history, observers, and Pandas CSV persistence."""
    def __init__(self):
        self.history: List[Calculation] = []
        self.observers: List[Observer] = []

    def register_observer(self, observer: Observer):
        self.observers.append(observer)

    def add_calculation(self, calc: Calculation):
        self.history.append(calc)
        if len(self.history) > Config.MAX_HISTORY_SIZE:
            self.history.pop(0)
        self.notify_observers(calc)

    def notify_observers(self, calc: Calculation):
        for obs in self.observers:
            obs.update(calc, self.history)

    def clear_history(self):
        self.history.clear()

    def save_to_csv(self, file_path: str = None):
        """Serializes calculation history list into a pandas DataFrame and exports to CSV."""
        path = file_path or Config.HISTORY_FILE
        os.makedirs(os.path.dirname(path), exist_ok=True)
        data = [c.to_dict() for c in self.history]
        df = pd.DataFrame(data)
        df.to_csv(path, index=False, encoding=Config.DEFAULT_ENCODING)

    def load_from_csv(self, file_path: str = None):
        """Deserializes a CSV file using pandas back into a list of Calculation objects."""
        path = file_path or Config.HISTORY_FILE
        if not os.path.exists(path):
            raise CalculatorError(f"History file not found at {path}")
        try:
            df = pd.read_csv(path, encoding=Config.DEFAULT_ENCODING)
            self.history = [Calculation.from_dict(row) for _, row in df.iterrows()]
        except Exception as e:
            raise CalculatorError(f"Failed to load history CSV: {e}")