
import logging
import functools
import time

logging.basicConfig(
    filename="forensics.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

def forensic_log(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        logging.info("START | %s", func.__name__)

        try:
            result = func(*args, **kwargs)

            elapsed = time.perf_counter() - start

            logging.info(
                "SUCCESS | %s | duration=%.6f",
                func.__name__,
                elapsed,
            )

            return result

        except Exception:
            logging.exception(
                "ERROR | %s",
                func.__name__,
            )
            raise

    return wrapper
