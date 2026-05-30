class point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    # Method to print points in coordinate form
    def __str__(self):
        print("( ", self.x, ", " , self.y , " )")    

# Create object
obj = point(2 , 3)        
obj.__str__()