import logging
import os
from app.calculator_config import Config

def setup_logger():
    """Configures file-based logging for the calculator application."""
    os.makedirs(Config.LOG_DIR, exist_ok=True)
    logger_inst = logging.getLogger("CalculatorLogger")
    logger_inst.setLevel(logging.INFO)

    if not logger_inst.handlers:
        file_handler = logging.FileHandler(Config.LOG_FILE, encoding=Config.DEFAULT_ENCODING)
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)
        logger_inst.addHandler(file_handler)

    return logger_inst

logger = setup_logger()