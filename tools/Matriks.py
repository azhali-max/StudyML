class Matrik:
    def __init__(self, array):
        self.array = array
        self.row, self.col = self.shape()
        self.corrShape()
        self.identityMat = self.identityMat()
    
    def identityMat(self):
        array = [[0 for _ in range(self.col)] for _ in range(self.row)]
        for i in range(self.row):
            for j in range(self.col):
                if(i == j):
                    array[i][j] = 1
                else:
                    array[i][j] = 0
        return array
    
    def shape(self):
        if (isinstance(self.array[0], list)):
            row = len(self.array)
            col = len(self.array[0])
        else:
            row = 1
            col = len(self.array)
        return (row, col)    
    
    def corrShape(self):
        if self.row == 1:
            return True
        else:
            maks = len(self.array[0])
            for i in range(1, len(self.array), 1):
                if(len(self.array[i]) != maks):
                    raise ValueError("Dimensi tidak konsisten")
            return True
    
    def sameDim(self, other):
        return self.shape() == other.shape()
    
    def squereMat(self):
        return self.row == self.col
    
    def transpose(self):
        if isinstance(self.array[0], list):
            array = [[self.array[i][j] for i in range(self.row)] for j in range(self.col)]
        else:
            array = [[0 for i in range(self.row)] for i in range(self.col)]
            for i in range(self.col):
                for j in range(self.row):
                    array[i][j] = self.array[i]
        return Matrik(array)
        
    def inverse(self):
        if not self.squereMat():
            raise ValueError("Harus Matriks yang memiliki row dan col yang sama")
        else:
            inverseArr = [row[:] for row in self.identityMat]
            newArr = [row[:] for row in self.array]
            for i in range(self.col):
                if newArr[i][i] == 0:
                    swapped = False
                    for j in range(self.row):
                        if (newArr[j][i] != 0):
                            newArr[j], newArr[i] = newArr[i], newArr[j]
                            inverseArr[j], inverseArr[i] = inverseArr[i], inverseArr[j]
                            swapped = True
                            break
                    if not swapped:
                        raise ValueError("Matrix tidak dapat di inverse")
                mul = 1/newArr[i][i]
                for k in range(self.row):
                    newArr[i][k] *= mul
                    inverseArr[i][k] *= mul
                
                for l in range(self.row):
                    if l != i:
                        factor = newArr[l][i]
                        for m in range(self.col):
                            newArr[l][m] -= factor * newArr[i][m]
                            inverseArr[l][m] -= factor * inverseArr[i][m]
        return Matrik(inverseArr)
        
    def __str__(self):
        text = ""
        for i in range(self.row):
            if(i == 0):
                text = text + "[" + str(self.array[i]) + "," + "\n"
            elif(i < (self.row-1)):
                text = text + " " + str(self.array[i]) + "," + "\n"
            else:
                text = text + " " + str(self.array[i]) + "]" 
        return text

    def __add__(self, other):
        if not self.sameDim(other):
            raise ValueError("Harus memiliki dimensi yang sama")
        else:
            row, col = self.shape()
            array = [[0 for _ in range(col)] for _ in range(row)]
            new = Matrik(array)
            for i in range(row):
                for j in range(col):
                    new.array[i][j] = self.array[i][j] + other.array[i][j]
            return new
        
    def __sub__(self, other):
        if not self.sameDim(other):
            raise ValueError("Harus memiliki dimensi yang sama")
        else:
            row, col = self.shape()
            array = [[0 for _ in range(col)] for _ in range(row)]
            new = Matrik(array)
            for i in range(row):
                for j in range(col):
                    new.array[i][j] = self.array[i][j] - other.array[i][j]
            return new
        
    def __mul__(self, other):
        if self.col != other.row:
            raise ValueError("kolom tidak sama dengan baris")
        array = [[0 for _ in range(other.col)] for _ in range(self.row)]
        new = Matrik(array)
        for i in range(self.row):
            for j in range(other.col):
                for k in range(self.col):
                    a_val = self.array[i][k] if isinstance(self.array[i], list) else self.array[k]
                    b_val = other.array[k][j] if isinstance(other.array[k], list) else other.array[j]
                    new.array[i][j] += a_val * b_val
        return new
        
    def __pow__(self, scalar):
        if isinstance(self.array[0], list):
            array = [row[:] for row in self.array]
            for i in range(self.row):
                for j in range(self.col):
                    array[i][j] **= scalar
        else:
            array = self.array[:]
            for i in range(self.col):
                array[i] **= scalar
        new = Matrik(array)
        return new