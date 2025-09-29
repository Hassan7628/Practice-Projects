from functools import wraps
from time import time, sleep


def timeit(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        end = time()

        print(f"\nFunction: {func.__name__} took {(end-start):.2f} sec")

        return result

    return wrapper


def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"\nAttempt {attempt} failed: {e}")
                    if attempt < max_attempts:
                        print(f"Retrying in {delay} sec...")
                        sleep(delay)
            # If we get here, all attempts failed
            print("Max attempts reached! Giving up.\n")
            raise last_exception

        return wrapper

    return decorator
