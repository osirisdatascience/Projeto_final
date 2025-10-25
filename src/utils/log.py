import logging
from datetime import datetime
from pathlib import Path

def get_logger(name="pipeline"):
    Path("logs").mkdir(exist_ok=True)
    # nome: 2025-10-20_16-45-12.log
    log_file = Path("logs") / f"{datetime.now():%Y-%m-%d_%H-%M-%S}.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(name)
