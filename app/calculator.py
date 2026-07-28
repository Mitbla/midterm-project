import sys
from colorama import Fore, Style, init
from app.calculation import Calculation
from app.history import HistoryManager, LoggingObserver, AutoSaveObserver
from app.calculator_memento import MementoCaretaker
from app.input_validators import validate_number
from app.exceptions import CalculatorError
from app.logger import logger

init(autoreset=True)

class Calculator:
    """Core REPL Calculator app coordinating history, observers, memento, and CLI inputs."""
    def __init__(self):
        self.history_mgr = HistoryManager()
        self.caretaker = MementoCaretaker()
        
        # Register Observers for logging and auto-saving
        self.history_mgr.register_observer(LoggingObserver())
        self.history_mgr.register_observer(AutoSaveObserver(self.history_mgr))

    def execute_command(self, cmd: str, args: list):
        if cmd in ["add", "subtract", "multiply", "divide", "power", "root", 
                  "modulus", "int_divide", "percent", "abs_diff"]:
            if len(args) != 2:
                print(Fore.RED + f"Error: '{cmd}' requires exactly two numerical arguments.")
                return
            
            a = validate_number(args[0])
            b = validate_number(args[1])
            
            # Save state for undo before executing calculation
            self.caretaker.save(self.history_mgr.history)
            
            calc = Calculation.create(cmd, a, b)
            self.history_mgr.add_calculation(calc)
            print(Fore.GREEN + f"Result: {calc.result}")

        elif cmd == "history":
            if not self.history_mgr.history:
                print(Fore.YELLOW + "History is empty.")
            else:
                print(Fore.CYAN + "--- Calculation History ---")
                for idx, item in enumerate(self.history_mgr.history, 1):
                    print(f"{idx}. {item}")

        elif cmd == "clear":
            self.caretaker.save(self.history_mgr.history)
            self.history_mgr.clear_history()
            print(Fore.YELLOW + "History cleared.")

        elif cmd == "undo":
            new_state = self.caretaker.undo(self.history_mgr.history)
            self.history_mgr.history = new_state
            print(Fore.MAGENTA + "Undo performed.")

        elif cmd == "redo":
            new_state = self.caretaker.redo(self.history_mgr.history)
            self.history_mgr.history = new_state
            print(Fore.MAGENTA + "Redo performed.")

        elif cmd == "save":
            self.history_mgr.save_to_csv()
            print(Fore.GREEN + "History saved to CSV.")

        elif cmd == "load":
            self.history_mgr.load_from_csv()
            print(Fore.GREEN + "History loaded from CSV.")

        elif cmd == "help":
            self.show_help()

        else:
            print(Fore.RED + f"Unknown command: '{cmd}'. Type 'help' for available commands.")

    def show_help(self):
        print(Fore.CYAN + "\n=== Available Commands ===")
        print("Math operations: add, subtract, multiply, divide, power, root, modulus, int_divide, percent, abs_diff <num1> <num2>")
        print("Management:      history, clear, undo, redo, save, load, help, exit\n")

    def run(self):  # pragma: no cover
        print(Fore.CYAN + "=== Enhanced CLI Calculator REPL (Type 'exit' to quit) ===")
        while True:
            try:
                user_input = input(Fore.WHITE + "calc> ").strip()
                if not user_input:
                    continue
                parts = user_input.split()
                cmd = parts[0].lower()
                
                if cmd == "exit":
                    print(Fore.YELLOW + "Goodbye!")
                    break
                
                self.execute_command(cmd, parts[1:])
            except CalculatorError as e:
                print(Fore.RED + f"Error: {e}")
            except Exception as e:
                print(Fore.RED + f"Unexpected Error: {e}")

if __name__ == "__main__":  # pragma: no cover
    calc = Calculator()
    calc.run()