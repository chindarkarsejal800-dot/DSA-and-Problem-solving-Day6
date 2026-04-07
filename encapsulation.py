class Base: #parent class
    def __init__(self):
        print("Parent class constructor called")
        self.a = "Prashant"  #public data member
        self.c = "Anish" #private member

        #creating a derived class/child class
class Derived(Base): #child class
    def __init__(self):
                #calling constructor of base class
                Base.__init__(self)
##                print ("calling private member of base class")
##                print(self.a)
##                print(self.__c)
##Obj1 = Derived()
##print(Obj1.a)
##print(Obj1.__c)
Obj2 = Base()
print(Obj2.a)#accessible
print(Obj2.__c)#not accessible
#protected -sinle     private -double
