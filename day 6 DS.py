#stack with size 
#stack without size

#operation== push,pop,isempty, isfull, delete
##import sys
##class Stack:
##    def __init__(self):
##        self.stackList = []
##
##    def push(self,value):
##        self.stackList.append(value)
##
##    def displayStack(self):
##        print("-----------------")
##        print(self.stackList) 
##        print("-----------------")
##    
##    def isEmpty(self):
##        if self.stackList==[]:
##            return  True
##        else:
##            return False
##        
##    def pop(self):
##        if self.isEmpty():
##            return "stack is empty"
##        else:
##            return self.stackList.pop()
##
##    def deleteStack(self):
##        self.stackList = None 
##        return "stack is delete"
##    
##    def peek(self):
##        if self.isEmpty():
##            return "stack is empty"
##        else:
##            return self.stackList[-1]
##
##
##
##stackobj=Stack()             
##
##while True:
##    print("1. Push element in the stack: ")
##    print("2. display stack element ")
##    print("3. check isEmpty ")
##    print("4. Pop operation")
##    print("5. Delete stack")
##    print("6. peek operation")
##    print("7. exit")
##
##    choice = int(input("enter your choice: "))
##    if choice == 1:
##        val =int(input("enter the value for stack: "))
##        stackobj.push(val)
##    elif choice == 2:
##        stackobj.displayStack()   
##    elif choice == 3:
##        print(stackobj.isEmpty()) 
##    elif choice == 4:
##        print(stackobj.pop()) 
##    elif choice ==5:
##        print(stackobj.deleteStack())  
##    elif choice==6:
##        print(stackobj.peek())    
##    elif choice == 7:
##        sys.exit()
##

#stack with size 

#operation== push,pop,isempty, isfull, delete
##import sys
##class Stack:
##    def __init__(self, stacksize):   #parameterize constructor
##        self.stackList = []
##        self.stacksize = stacksize
##
##    def isFull(self):
##        if len(self.stackList) == self.stacksize:
##            return True
##        else:
##            return False    
##
##    def push(self,value):
##        if self.isFull():
##            print("stack is full")
##        else:
##            self.stackList.append(value)
##               
##
##
##    
##    def displayStack(self):
##        print("-----------------")
##        print(self.stackList) 
##        print("-----------------")
##    
##    def isEmpty(self):
##        if self.stackList==[]:
##            return  True
##        else:
##            return False
##        
##    def pop(self):
##        if self.isEmpty():
##            return "stack is empty"
##        else:
##            return self.stackList.pop()
##
##    def deleteStack(self):
##        self.stackList = None 
##        return "stack is delete"
##    
##    def peek(self):
##        if self.isEmpty():
##            return "stack is empty"
##        else:
##            return self.stackList[-1]
##
##
##size = int(input("enter the size of stack "))
##stackobj=Stack(size)  #stack obj has created            
##
##while True:
##    print("1. Push element in the stack: ")
##    print("2. display stack element ")
##    print("3. check isEmpty ")
##    print("4. Pop operation")
##    print("5. Delete stack")
##    print("6. peek operation")
##    print("7. exit")
##
##    choice = int(input("enter your choice: "))
##    if choice == 1:
##        val =int(input("enter the value for stack: "))
##        stackobj.push(val)
##    elif choice == 2:
##        stackobj.displayStack()   
##    elif choice == 3:
##        print(stackobj.isEmpty()) 
##    elif choice == 4:
##        print(stackobj.pop()) 
##    elif choice ==5:
##        print(stackobj.deleteStack())  
##    elif choice==6:
##        print(stackobj.peek())    
##    elif choice == 7:
##        sys.exit()


# Tower of Hanoi
import time

class Tower:

    def __init__(self):
        print("WELCOME TO TOWER OF HANOI GAME")
        print()

        print("Given problem:")
        print("A =", [3, 2, 1], "   B =", [], "   C =", [])
        print()

        print("Expected Output:")
        print("A =", [], "   B =", [], "   C =", [3, 2, 1])
        print()

        # initialize rods
        self.A = [3, 2, 1]
        self.B = []
        self.C = []

    # Insert item into A
    def tower(self, item):
        self.A.append(item)
        time.sleep(1)
        print("A =", self.A)
        print("Items in Tower A\n")

    # Pass 1
    def pass1(self):
        self.temp = self.A.pop(2)   # remove 1
        self.C.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass One Completed\n")

    # Pass 2
    def pass2(self):
        self.temp = self.A.pop(1)   # remove 2
        self.B.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass Two Completed\n")

    # Pass 3
    def pass3(self):
        self.temp = self.C.pop(0)   # move 1
        self.B.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass Three Completed\n")

    # Pass 4
    def pass4(self):
        self.temp = self.A.pop(0)   # move 3
        self.C.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass Four Completed\n")

    # Pass 5
    def pass5(self):
        self.temp = self.B.pop(1)   # move 1
        self.A.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass Five Completed\n")

    # Pass 6
    def pass6(self):
        self.temp = self.B.pop(0)   # move 2
        self.C.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass Six Completed\n")

    # Pass 7
    def pass7(self):
        self.temp = self.A.pop(0)   # move 1
        self.C.append(self.temp)
        time.sleep(1)
        print("A =", self.A, " B =", self.B, " C =", self.C)
        print("Pass Seven Completed\n")


# main execution
t = Tower()

t.pass1()
t.pass2()
t.pass3()
t.pass4()
t.pass5()
t.pass6()
t.pass7()
