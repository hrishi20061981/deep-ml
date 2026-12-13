import numpy as np

def mini_batch_gd_step(X: np.ndarray, y: np.ndarray, weights: np.ndarray, bias: float, batch_indices: list, lr: float) -> np.ndarray:
    """
    Perform one mini-batch gradient descent update step for linear regression with MSE loss.
    Returns a 1D array of length D+1: updated weights followed by updated bias.
    """
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.array(weights, dtype=float, copy=True)
    b = float(bias)

    # Select only the mini-batch rows
    X_batch = X[batch_indices]   # shape (m, D)
    y_batch = y[batch_indices]   # shape (m,)
    m = len(batch_indices)

    # Predictions and errors on the mini-batch
    preds = (X_batch @ w) + b
    errors = preds - y_batch     # shape (m,)

    # Gradients
    grad_w = (2.0 / m) * (X_batch.T @ errors)
    grad_b = (2.0 / m) * np.sum(errors)

    # Single gradient descent update
    w_new = w - lr * grad_w
    b_new = b - lr * grad_b

    return np.append(w_new, b_new)
