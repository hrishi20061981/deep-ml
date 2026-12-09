import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    # Your code here
    import numpy as np


def gradient_direction_magnitude(gradient: list) -> dict:
  grad = np.array(gradient, dtype=float)
  magnitude = float(np.linalg.norm(grad))

  if magnitude == 0.0:
    zero_vec = [0.0] * len(gradient)
    return {
        "magnitude": 0.0,
        "direction": zero_vec,
        "descent_direction": zero_vec,
    }

  direction = grad / magnitude
  descent_direction = -direction

  return {
      "magnitude": magnitude,
      "direction": direction.tolist(),
      "descent_direction": descent_direction.tolist(),
  }