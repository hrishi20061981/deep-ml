import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    Args:
        functions: List of function names (applied right to left)
                  Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    
    Returns:
        Derivative value at x
    
    Example:
        ['sin', 'square'] represents sin(x²)
        ['exp', 'sin', 'square'] represents exp(sin(x²))
    """
    input = []
    for i in reversed(functions):
        input.append(x)
        if i == "sin":
            x = np.sin(x)
        elif i == "square":
            x = x**2
        elif i == "exp":
            x = np.exp(x)
        elif i == "log":
            x = np.log(x)
        else:
            raise ValueError(f"unsupported fn name")

    res = 1
    for i,y in zip(input,reversed(functions)):
        if y == "sin":
            res *= np.cos(i)
        elif y == "square":
            res *= 2*i
        elif y == "exp":
            res *= np.exp(i)
        elif y == "log":
            res *= 1/i
    return  float(res)

    
            