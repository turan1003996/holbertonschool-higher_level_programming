#!/usr/bin/python3
def print_matrix_integer(matrix=[[]]):
    """Print a matrix of integers row by row."""
    for row in matrix:
        for i, val in enumerate(row):
            if i > 0:
                print(" ", end="")
            print("{:d}".format(val), end="")
        print()
