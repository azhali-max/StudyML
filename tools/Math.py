class Math:
    
    def sum(array):
        hasil = 0
        for item in array:
            if isinstance(item, list):
                for val in item:
                    hasil += val
            else:
                hasil += item
        return hasil
    
    def mean(array):
        if isinstance(array[0], list):
            count = sum(len(row) for row in array)
        else:
            count = len(array)
        return Math.sum(array) / count
            
        
        