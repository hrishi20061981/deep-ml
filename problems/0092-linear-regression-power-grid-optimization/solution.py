import math

PI = 3.14159

def power_grid_forecast(consumption_data):
    n = len(consumption_data)
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    detrended = [y-10 * math.sin(2*PI * i / 10) for i,y 
    in enumerate(consumption_data,start = 1)]
    # 2) Perform linear regression on the detrended data.
    mean_x = (n+1)/2
    mean_y = sum(detrended)/n 
    num = sum((i-mean_x)*(y-mean_y) for i,y in enumerate(detrended,start = 1))
    den = sum((i-mean_x)**2 for i in range(1,n+1))
    slope = num/den if den!=0 else 0.0
    intercept = mean_y-slope*mean_x

    # 3) Predict day 15's base consumption.
    day_15 = intercept + slope*15
    # 4) Add the day 15 fluctuation back.
    day_15 += 10 * math.sin(2*PI * 15 / 10)
    # 5) Round, then add a 5% safety margin (rounded up).
    rounded = round(day_15)
    final_pred = math.ceil(rounded*1.05)
    # 6) Return the final integer.
    return int(final_pred)
    