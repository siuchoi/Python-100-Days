"""
Concurrency utilities: singleton pattern implementations.

Duplicated in:
- Day31-35/code/example10.py (decorator-based singleton)
- Day31-35/code/example18.py (metaclass-based singleton)
- 公开课/.../part01/example08.py (decorator-based singleton)
"""
import threading
from functools import wraps


def singleton(cls):
    """Decorator that makes a class a singleton (thread-safe, double-checked locking)."""
    instances = {}
    lock = threading.Lock()

    @wraps(cls)
    def wrapper(*args, **kwargs):
        if cls not in instances:
            with lock:
                if cls not in instances:
                    instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return wrapper


class SingletonMeta(type):
    """Metaclass that makes a class a singleton (thread-safe, double-checked locking)."""

    def __init__(cls, *args, **kwargs):
        cls.__instance = None
        cls.lock = threading.Lock()
        super().__init__(*args, **kwargs)

    def __call__(cls, *args, **kwargs):
        if cls.__instance is None:
            with cls.lock:
                if cls.__instance is None:
                    cls.__instance = super().__call__(*args, **kwargs)
        return cls.__instance
