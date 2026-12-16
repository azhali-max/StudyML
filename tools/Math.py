class Math:
    
    def sum(array):
        hasil = 0
        for i in range(len(array)):
            hasil += array[i]
        return hasil
    
    def mean(array):
        hasil = sum(array)/len(array)
        return hasil
            
        
        