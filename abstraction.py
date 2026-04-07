from abc import ABC,abstractmethod
class Help4code(ABC):#abstract class
    @abstractmethod #decorator
    def training(self):#abstract method
        pass

    @abstractmethod #abstract method

    def placement(self):
        pass

class Ashish(Help4code):
    def training(self):
        print("C ,C++,Java")
    def placement(self):
            print("Java Placement")

class Ankush(Help4code):
    def training(self):
        print("Python | Django")
    def placement(self):
            print("Python Placement students")

class Prashant(Help4code):
    def training(self):
        print("Machine Learning")
    def placement(self):
            print("data Science Placement")

Obj1 = Ashish()
Obj1.training()
Obj1.placement()


Obj2 = Ankush()
Obj2.training()
Obj2.placement()

Obj3 = Prashant()
Obj3.training()
