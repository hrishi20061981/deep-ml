import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    """
    Perform n_iter steps of stochastic gradient descent on a linear regression
    model with MSE loss, cycling through samples in order.

    Returns the final weight vector as a Python list.
    """
    X = np.asarray(X)
    y = np.asarray(y)
    w = np.asarray(weights)
    m = X.shape[0]
    for i in range(n_iter):
        idx = i%m 
        e = X[idx]@w - y[idx]
        grad = 2*e*X[idx]
        w -= learning_rate*grad
    return w

