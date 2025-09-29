import random
from time import sleep
from decorator import timeit, retry


@timeit
def greet():
    """This is a greet function"""
    print("hi")
    sleep(3)
    print("bye")


if __name__ == "__main__":
    greet()


@retry(max_attempts=3, delay=1)
def flaky():
    if random.random() < 0.7:
        raise ValueError("Random failure!")
    return "\nSuccess!"


if __name__ == "__main__":
    print(flaky())


from generator import read_large_file

if __name__ == "__main__":
    print("\nReading sample.txt line by line:\n")
    for line in read_large_file("sentences.txt"):
        print(line)


@timeit
@retry(max_attempts=3, delay=1.5)
def accessing_root():
    print("\nTrying to access root!")
    sleep(2)
    if random.random() < 0.5:
        raise ValueError("\nRandom Failure!")

    print("\nroot permission granted!")
    return


@retry(max_attempts=3, delay=1.5)
@timeit
def accessing_root_retry_outside():
    print("\nTrying to access root!")
    sleep(2)
    if random.random() < 0.5:
        raise ValueError("\nRandom Failure!")
    print("\nroot permission granted!")
    return


if __name__ == "__main__":
    print("\n=== timeit outside ===")
    accessing_root()

    print("\n=== retry outside ===")
    accessing_root_retry_outside()
