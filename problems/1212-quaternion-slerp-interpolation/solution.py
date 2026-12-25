import numpy as np

def slerp(q0, q1, t):
    # q0, q1: lists of 4 numbers [w, x, y, z]
    # t: float in [0, 1]
    # return: list of 4 floats
    q0 = np.array(q0, dtype=float)
    q1 = np.array(q1, dtype=float)

    dot = np.dot(q0, q1)

    if dot < 0:
        q1 = -q1
        dot = -dot

    if dot > 0.9995:
        result = q0 + t * (q1 -q0)
        result /= np.linalg.norm(result)
        return result.tolist()


    theta = np.arccos(np.clip(dot, -1.0, 1.0))
    sain_theta = np.sin(theta)

    w0 = np.sin((1-t) * theta) / sain_theta
    w1 = np.sin(t * theta) / sain_theta

    result = w0 * q0 + w1 * q1

    return result.tolist()