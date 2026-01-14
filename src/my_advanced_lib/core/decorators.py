import time
import functools
from typing import Callable, TypeVar

T = TypeVar("T")

class RetryError(Exception):
    pass

def retry(max_attempts: int = 3, delay: float = 1.0):
    """
    Retry decorator: retries function on failure.
    """
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> T:
            last_error = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    time.sleep(delay)
            raise RetryError("Function failed after retries") from last_error
        return wrapper
    return decorator

def timer(func: Callable[..., T]) -> Callable[..., T]:
    """
    Measures execution time.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> T:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end - start:.4f}s")
        return result
    return wrapper

