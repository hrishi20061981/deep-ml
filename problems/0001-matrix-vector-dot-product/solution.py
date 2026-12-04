import numpy as np

def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Convert lists into NumPy arrays
    a = np.array(a)
    b = np.array(b)

    # Check if dimensions are compatible
    if a.shape[1] != len(b):
        return -1

    # Compute the dot product
    result = np.dot(a, b)

    # Return as a Python list
    return result