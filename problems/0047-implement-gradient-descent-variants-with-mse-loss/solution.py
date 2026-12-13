import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.array(weights, dtype=float, copy=True)
    m = X.shape[0]

    for _ in range(n_epochs):
        if method == 'batch':
            y_pred = X @ w
            error = y_pred - y
            gradient = (2.0 / m) * (X.T @ error)
            w -= learning_rate * gradient

        elif method == 'stochastic':
            for idx in range(m):
                y_i = X[idx] @ w
                error = y_i - y[idx]
                gradient = 2.0 * error * X[idx]
                w -= learning_rate * gradient

        elif method == 'mini_batch':
            for start in range(0, m, batch_size):
                X_b = X[start:start + batch_size]
                y_b = y[start:start + batch_size]
                b = X_b.shape[0]
                error = (X_b @ w) - y_b
                gradient = (2.0 / b) * (X_b.T @ error)
                w -= learning_rate * gradient

        else:
            raise ValueError(f"Unknown method: {method}")

    return w

