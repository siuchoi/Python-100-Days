"""
Performance timing utilities.

Duplicated in:
- Day31-35/code/example03.py (timer context manager)
- Day31-35/code/example09.py (record decorator)
"""
from contextlib import contextmanager
from functools import wraps
from time import perf_counter, time


@contextmanager
def timer(label=None):
    """Context manager that measures and prints elapsed time.

    Usage:
        with timer("my operation"):
            do_something()
    """
    try:
        start = perf_counter()
        yield
    finally:
        end = perf_counter()
        elapsed = end - start
        if label:
            print(f'{label}: {elapsed:.6f}秒')
        else:
            print(f'{elapsed:.6f}秒')


def record(output):
    """Decorator factory that records function execution time.

    Args:
        output: A callable(func_name, duration) that handles the timing output.

    Usage:
        @record(output_to_console)
        def my_function():
            ...
    """
    def decorate(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time()
            ret_value = func(*args, **kwargs)
            output(func.__name__, time() - start)
            return ret_value
        return wrapper
    return decorate
