import numpy as np
def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    np_forecast = np.array(forecast)
    np_actual = np.array(actual)

    wrongness = np.abs(np_forecast-np_actual)

    mse = np.mean(wrongness**2)
    
    rmse = 0
    if mse != 0:
        rmse = np.sqrt(mse)
    else:
        return 0

    return mse / rmse 
    

