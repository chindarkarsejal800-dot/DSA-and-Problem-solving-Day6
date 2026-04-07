from abc import ABC,abstractmethod
class Irctc(ABC): #abstract class
    @abstractmethod
    def bookTicket(self): #abstract method
        pass
class MakeMyTrip(Irctc):
    def bookTicket(self):
        print("===========================================")
        print("Welcome to makemytrip.com")
        source = input("Enter a source station name:")
        destination = input("Enter destination name:")
        date = input("Enter Data:")
        print("===========================================")

class GoIbibo(Irctc):
    def bookTicket(self):
        print("Welcome to GOIBIBO")
        source = input("Enter a source station name:")
        destination = input("Enter destination name:")
        date = input("Enter Data:")

class Yatra(Irctc):
    def bookTicket(self):
        print("Welcome to Yatra.com")
        source = input("Enter a source station name:")
        destination = input("Enter destination name:")
        date = input("Enter Data:")



m = MakeMyTrip()
m.bookTicket()
g = GoIbibo()
g.bookTicket()
y = Yatra()
y.bookTicket()
                
