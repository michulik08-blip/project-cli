
import logging
from functools import wraps
from time import perf_counter


logger = logging.getLogger("logprocessor")


def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("Calling %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            logger.debug(
                "%s executed in %.6f seconds",
                func.__name__,
                elapsed
            )

    return wrapper
