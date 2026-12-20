import numpy as np

class LinearRegression:
    
    def _addIntercept(self, x):
        x = np.asarray(x, dtype=float)
        if(x.ndim == 1):
            x.reshape(-1, 1)
        return np.c_[np.ones(x.shape[0]), x]
    
    def fit(self, x, y):
        x = self._addIntercept(x)
        x_transpose = x.T
        
        self.Beta = np.linalg.inv(x_transpose @ x) @ x_transpose @ y
    
    def predict(self, x):
        x = self._addIntercept(x)
        y_pred = x @ self.Beta
        return y_pred
    