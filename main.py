from tools.Matriks import Matrik as mat
from tools.Math import Math as math
from model.LinearRegression import LinearRegression as lg

x = [1.2, 1.8, 2.3, 2.5]
y = [1.4, 1.7, 2.7, 2.4]


x = mat(x)
y = mat(y)

print(x.row)

mod = lg()
mod.fit(x,y)
print(str(mod.a) + " " + str(mod.b))
