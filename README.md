# Enhanced Calculator Command-Line Application

An advanced, object-oriented command-line calculator built in Python as part of the NJIT Building Web Applications curriculum. The application features a Read-Eval-Print Loop (REPL) interface, robust input validation, Pandas CSV data persistence, file logging, and design pattern implementations.

---

## Features & Design Patterns

* **Factory Design Pattern (`app/operations.py`)**: Centralizes the creation of arithmetic operation instances (`Add`, `Subtract`, `Multiply`, `Divide`, `Power`, `Root`, `Modulus`, `IntDivide`, `Percent`, `AbsDiff`).
* **Memento Design Pattern (`app/calculator_memento.py`)**: Enables seamless `undo` and `redo` capabilities by capturing and restoring history state snapshots.
* **Observer Design Pattern (`app/history.py`)**: Automatically broadcasts calculation events to `LoggingObserver` (file logger) and `AutoSaveObserver` (Pandas CSV persistence).
* **Data Persistence**: Uses `pandas` to serialize and deserialize calculation history to and from CSV format.
* **Environment Configuration**: Manages app thresholds, precision, file paths, and settings via `.env` using `python-dotenv`.
* **Colorized REPL Interface**: Formats interactive CLI outputs using `colorama`.

---

## Installation & Setup

### 1. Clone the Repository
```bash
git clone <your-github-repo-url>
cd project_root