def wrongness(forecast, actual):
  if not forecast or len(forecast) != len(actual):
    raise ValueError("forecast and actual must be non-empty and equal length")

  squared_errors = [(f - a) ** 2 for f, a in zip(forecast, actual)]
  return sum(squared_errors) / len(squared_errors)
    
