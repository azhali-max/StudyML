import numpy as np
from model.LogisticRegression import LogisticRegression as lor

x = [[1.2, 1.8, 2.4, 2.5],
     [1.4, 2.6, 2.8, 2.5]]
y = [1, 0]

x = np.array(x)
y = np.array(y).reshape(-1, 1)

model = lor()
model.fit(x, y)

print()
y_pred = model.predict(np.array([[1.5, 1.6, 4.5, 2.1]]))
print(model.B)
print(f"y predict = {y_pred}")