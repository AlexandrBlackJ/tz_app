"""
реализовать retry метод (возможен вариант с помощью стандартных пакетов на усмотрение кандидата)
"""
from functools import wraps
import time


def retry_func(max_attempts=3, delay=1, backoff=2):
    """
    Декоратор для повторного выполнения функции при ошибке
    """

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator
