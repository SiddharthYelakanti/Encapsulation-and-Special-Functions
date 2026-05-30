class Computer:

    def __init__(self):
        self.max_price = 900 # Private variable

    def sell(self):
        print("Maximum price of the computer is: ", self.max_price) 

    def setMaxPrice(self, price):
        self.max_price = price         


obj = Computer()
obj.sell()

#update 1
obj.__maxprice = 1000
obj.sell()

#update 2
obj.setMaxPrice(1000)
obj.sell()
