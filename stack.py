#stack with size 
#stack without size

#operation== push,pop,isempty, isfull, delete
import sys
class Stack:
    def __init__(self):
        self.stackList = []

    def push(self,value):
        self.stackList.append(value)

    def displayStack(self):
        print("-----------------")
        print(self.stackList) 
        print("-----------------")
    
    def isEmpty(self):
        if self.stackList==[]:
            return  True
        else:
            return False
        
    def pop(self):
        if self.isEmpty():
            return "stack is empty"
        else:
            return self.stackList.pop()

    def deleteStack(self):
        self.stackList = None 
        return "stack is delete"



stackobj=Stack()             

while True:
    print("1. Push element in the stack: ")
    print("2. display stack element ")
    print("3. check isEmpty ")
    print("4. Pop operation")
    print("5. Delete stack")
    print("6. exit")

    choice = int(input("enter your choice: "))
    if choice == 1:
        val =int(input("enter the value for stack: "))
        stackobj.push(val)
    elif choice == 2:
        stackobj.displayStack()   
    elif choice == 3:
        print(stackobj.isEmpty()) 
    elif choice == 4:
        print(stackobj.pop()) 
    elif choice ==5:
        print(stackobj.deleteStack())  
    elif choice == 6:
        sys.exit()
