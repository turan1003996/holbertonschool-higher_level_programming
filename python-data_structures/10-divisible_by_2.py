#!/usr/bin/python3
def divisible_by_2(my_list=[]):
    """Return a new list with True/False for multiples of 2."""
    return [num % 2 == 0 for num in my_list]
