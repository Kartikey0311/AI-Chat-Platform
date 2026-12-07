
import logging
from pathlib import Path
from logging.handlers import RotatingFileHandler

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIR / "nova.log"


def get_logger(name: str):
    logger = logging.getLogger("nova")

    if not logger.handlers:
        LOG_DIR.mkdir(parents=True, exist_ok=True)

        logger.setLevel(logging.INFO)
        logger.propagate = False

        handler = RotatingFileHandler(
            LOG_FILE,
            maxBytes=1_000_000,
            backupCount=3,
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger.getChild(name)
