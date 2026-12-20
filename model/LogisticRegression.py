import numpy as np

class LogisticRegression:
    def fit(self, x, y):
        self.xMean = x.mean()
        self.xStd = x.std()
        x = (x - self.xMean)/self.xStd
        
        x_row, x_col = x.shape
        
        B = np.zeros((1, x_col + 1))
        x = np.c_[np.ones((x_row, 1)), x]
        
        
        
        n = x_row
        learningRate = 0.1
        
        for i in range(100000):
            form = x @ B.T
            p = 1/(1 + np.exp(-form))
            
            grad = 1/n * (x.T @ (p-y))
            
            B = B - learningRate * grad.T
        
            eps = 1e-15
            p = np.clip(p, eps, 1 - eps)
            Loss = -np.mean((y * np.log(p)) + (1 - y)*np.log(1 - p))
            
            if (i + 1) % 10000 == 0:
                print(f"Epoch({i+1}/100000) | Loss = {Loss:.6f}")
        
        self.B = B
    
    def predict(self, x):
        xMean = x.mean()
        xStd = x.std()
        x = (x - self.xMean)/self.xStd
        
        x_row, x_col = x.shape
        
        x = np.c_[np.ones((x_row, 1)), x]
        
        form = x @ self.B.T
        p = 1/(1 + np.exp(-form))
        
        return p