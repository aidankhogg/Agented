from loguru import logger

LOG = logger.bind(name="agented")

__all__ = [
    "LOG"
]