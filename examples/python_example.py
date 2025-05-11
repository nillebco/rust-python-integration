from fib_rs import fib

import time


def main():
    # Basic usage
    print("Basic Fibonacci calculation:")
    for n in range(10):
        print(f"fib({n}) = {fib(n)}")

    # Performance measurement
    print("\nPerformance measurement:")
    n = 30
    start = time.time()
    result = fib(n)
    duration = time.time() - start
    print(f"fib({n}) = {result}")
    print(f"Time taken: {duration:.6f} seconds")


if __name__ == "__main__":
    main()
