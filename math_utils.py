def factorial(n):
    '''Calculates factorial. BUG: No base case for negative numbers.'''
    if n == 0:
        return 1
    # BUG: If n < 0, this will recurse forever.
    return n * factorial(n - 1)
