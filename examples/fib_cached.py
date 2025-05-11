from functools import lru_cache

@lru_cache(maxsize=None)
def fib_cached(n: int) -> int:
    """
    Calculate the nth Fibonacci number using memoization.
    
    Args:
        n: The position in the Fibonacci sequence (0-based)
    
    Returns:
        The nth Fibonacci number
    """
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)

if __name__ == "__main__":
    # Example usage
    import timeit
    
    # Test with a larger number to demonstrate the speed difference
    n = 30
    result = timeit.timeit(lambda: fib_cached(n), number=1000)
    print(f"Time taken for fib_cached({n}): {result} seconds")

    # Print the first 10 Fibonacci numbers
    print("\nFirst 10 Fibonacci numbers:")
    for i in range(10):
        print(f"fib_cached({i}) = {fib_cached(i)}") 
