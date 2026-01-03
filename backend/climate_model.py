import numpy as np
from sklearn.linear_model import LinearRegression

def predict_temperature():
    years = np.array([2000, 2005, 2010, 2015, 2020]).reshape(-1, 1)
    temps = np.array([14.1, 14.3, 14.6, 14.9, 15.2])

    model = LinearRegression()
    model.fit(years, temps)

    prediction = model.predict([[2025]])
    return round(prediction[0], 2)
