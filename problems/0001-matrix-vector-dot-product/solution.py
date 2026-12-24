def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    result = []

    for row in a:
        if len(row) != len(b):
            return -1

        dot_product = 0

        for i in range(len(b)):
            dot_product += row[i]*b[i]

        result.append(dot_product)

    return result