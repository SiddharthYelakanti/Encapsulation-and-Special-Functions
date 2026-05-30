class myClass:
    # public attribute / Variable
    a = 30

    # Private attribute / Variable
    __b = 27

    # Public / normal method
    def display(self):
        print("Value of a is: ", self.a)  
        
# Private method
    def _Msg(self):
        print("I'm inside class myClass" , self.__b)    

obj = myClass()
obj.display()
obj._Msg()

