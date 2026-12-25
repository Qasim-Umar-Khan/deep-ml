import math

def slerp(q0, q1, t):

    dot = 0

    # Step 1: Calculate dot product
    for i in range(4):
        dot += q0[i] * q1[i]

    # Step 2: Find shortest path
    if dot < 0:
        q1 = [-x for x in q1]
        dot = -dot

    # Step 3: Handle nearly equal quaternions
    if dot > 0.9995:
        result = []

        for i in range(4):
            value = q0[i] + t * (q1[i] - q0[i])
            result.append(value)

        length = math.sqrt(sum(x*x for x in result))

        return [x / length for x in result]

    # Step 4: Calculate angle
    dot = max(-1, min(1, dot))
    theta = math.acos(dot)

    # Step 5: Calculate weights
    w0 = math.sin((1-t) * theta) / math.sin(theta)
    w1 = math.sin(t * theta) / math.sin(theta)

    # Step 6: Calculate result
    result = []

    for i in range(4):
        value = w0 * q0[i] + w1 * q1[i]
        result.append(value)

    return result