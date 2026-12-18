import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from tools.Matriks import Matrik as mat
from tools.Math import Math as math

class LinearRegression:
       
    def trainTest(self, x, y, size = 0.25):
        x_train = []
        x_test = []
        y_train = []
        y_test = []
        
        train_length = 1 - size
        train_index = x.col/train_length
        test_index = x.col - train_index        
        
        if x.row == 1:
            for i in range(train_index):
                x_train[i] = x.array[i]                                
            for i in range(train_index+1, test_index):
                x_test[i] = x.array[i]                                
        else:
            for i in range(x.row):
                for j in range(train_index):
                    x_train[i][j] = x.array[i][j]
                for j in range(train_index+1, test_index):
                    x_test[i][j] = x.array[i][j]
        
        for i in range(train_index):
            y_train[i] = y.array[i]
        for i in range(train_index+1, test_index):
            y_test[i] = y.array[i]
            
        return(x_train, x_test, y_train, y_test)
        
    def fit(self, x, y):    
        if x.row == 1:
            xy_sum = math.sum((x * y.transpose()).array)
            x_sum = math.sum(x.array)
            y_sum = math.sum(y.array)
            x2_sum = math.sum((x**2).array)

            b = (x.col * xy_sum - x_sum * y_sum) / (x.col * x2_sum - x_sum**2)
            x_mean = math.mean(x.array)
            y_mean = math.mean(y.array)
            a = y_mean - x_mean * b
            self.b = b
            self.a = a
        else:
            x_transpose = x.transpose()
            beta = (x_transpose*x).inverse()*(x_transpose*y)
            self.beta = beta
            
    def pred(self, x):
        if x.row == 1:
            y_pred = self.a + self.b*x
        else:
            y_pred = x * self.beta
            
        return y_pred
    

        