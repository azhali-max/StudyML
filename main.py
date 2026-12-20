from model.LinearRegression import LinearRegression as lr
import pandas as pd
import numpy as np

x = [1.2, 1.8, 2.4, 2.5]
y = [1.3, 1.7, 2.5, 2.7]

x = np.array(x).reshape(-1, 1)
y = np.array(y).reshape(-1, 1)

model = lr()
model.fit(x,y)
print(model.Beta)
y_pred = model.predict(x)
print(y_pred)
