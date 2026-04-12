def calculate_average(numbers):
    '''Calculates average. Fails on empty lists.'''
    total = sum(numbers)
    # BUG: No check for len(numbers) == 0
    return total / len(numbers)
