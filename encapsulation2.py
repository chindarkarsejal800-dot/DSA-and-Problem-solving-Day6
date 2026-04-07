class Rbi:
    #declaring public method
    def publicPolicy(self):
        print("Check the public policy of RBI")

        # Declaring private method
    def __privatePolicy(self):
        print("There is some private policy which is not accessible for public")
            


class Sbi(Rbi):
    def __init__(self):#first sbi class const called
        Rbi.__init__(self)#second parent class constr called

    def callingPublicMethod(self):#child class public method
        print("\inside child class")
        self.publicPolicy()#calling parent class public method

    def callingPrivateMethod(self):#child class public method
         self.__privatePolicy()#calling parent class private method
         
##Obj1=Sbi()
##Obj1.callingPublicMethod()
##Obj1.callingPrivateMethod()
##Obj1.publicPolicy()
##Obj1.__privatePolicy()
##Obj2 = Rbi()
##Obj2.publicPolicy()
##Obj2.__privatePolicy()
Obj2 = Rbi()
Obj2.publicPolicy()
Obj2._Rbi_privatePolicy()

