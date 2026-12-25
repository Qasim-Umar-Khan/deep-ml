def reshape_matrix(a, new_shape):
    rows, cols = new_shape

    flat = []

    for row in a:
        for num in row:
            flat.append(num)

    if len(flat) != rows * cols:
        return []

    result = []

    for i in range(0, len(flat), cols):
        result.append(flat[i:i+cols])

    return result