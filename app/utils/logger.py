import logging
import os


def _create_default_formatter() -> logging.Formatter:
	return logging.Formatter(
		fmt="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
		datefmt="%Y-%m-%dT%H:%M:%S%z",
	)


def get_logger(name: str) -> logging.Logger:
	logger = logging.getLogger(name)
	if logger.handlers:
		return logger

	level_name = os.getenv("LOG_LEVEL", "INFO").upper()
	level = getattr(logging, level_name, logging.INFO)
	logger.setLevel(level)

	handler = logging.StreamHandler()
	handler.setFormatter(_create_default_formatter())
	logger.addHandler(handler)
	logger.propagate = False
	return logger