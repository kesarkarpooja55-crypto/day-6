##from abc import ABC, abstractmethod  
##class Help4code(ABC): # abstract class  
##    @abstractmethod # decorator  
##    def training(self):# abstract method  
##        pass  
##       
##    @abstractmethod   # abstract method  
##    def placement(self):  
##        pass  
##  
##class Ashish(Help4code):  
##    def training(self):  
##        print('C , C++ , Java')  
##    def placement(self):  
##        print("Java placement")  
##  
##class Ankush(Help4code):  
##    def training(self):  
##        print("Python | Django")  
##    def placement(self):  
##        print("Python placement students")  
##  
##class Prashant(Help4code):  
##    def training(self):  
##        print("Machine learning")  
##    def placement(self):  
##        print("Data science placement")  
##  
##obj1 = Ashish()  
##obj1.training()  
##obj1.placement()  
##  
##obj2 = Ankush()  
##obj2.training()  
##obj2.placement()  
##  
##obj3 = Prashant()  
##obj3.training()  
##obj3.placement()

##from abc import ABC, abstractmethod   
##class Irctc(ABC):#abstract class  
##  
##    @abstractmethod  
##    def bookTicket(self): # abstract method  
##        pass  
##  
##class MakeMyTrip(Irctc):  
##  
##    def bookTicket(self):  
##        print( "  ==========================================")  
##        print("    Welcome To makemytrip   ")  
##        source      = input("Enter a source station name")  
##        destination = input("Enter destination name")  
##        date        = input("Enter date")  
##        print( "  ==========================================")  
##          
##class GoIbibo(Irctc):  
##      
##    def bookTicket(self):  
##        print("    Welcome To GOIBIBO")  
##        source      = input("Enter a source station name")  
##        destination = input("Enter destination name")  
##        date        = input("Enter date")  
##  
##class Yatra(Irctc):  
##      
##    def bookTicket(self):  
##        print("    Welcome To Yatra  ")  
##        source      = input("Enter a source station name")  
##        destination = input("Enter destination name")  
##        date        = input("Enter date")  
##  
##m = MakeMyTrip()  
##m.bookTicket()  
##g = GoIbibo()  
##g.bookTicket()  
##y = Yatra()  
##y.bookTicket()


##class Base: #parent class
##    def __init__(self):
##        print("Parent class constructor called")
##        self.a = "Prashant"  #public data member
##        self.c = "Anish" #private member
##
##        #creating a derived class/child class
##class Derived(Base): #child class
##    def __init__(self):
##                #calling constructor of base class
##                Base.__init__(self)
####                print ("calling private member of base class")
####                print(self.a)
####                print(self.__c)
####Obj = Derived()
####print(Obj1.a)
####print(Obj1.__c)
##obj2 = Base()
##print(obj2.a)
##print(obj2.__c)


class Rbi:
#declaring public method    
    def publicPolicy(self):
        print("Check the public policy of RBI")

#declaring private method
        def privatePolicy(self):
            print("There is some private policy which is not accessible for public")
            
class Sbi(Rbi):
        def__init__(self):
        Rbi.__init__(self)

        def callingPublicMethod(self):
            print("\nInside child class")
            self.publicPolicy()

        def callingPrivateMethod(self):
            self.privatePolicy()
obj1 = Sbi()
##obj1.callingPublicMethod()
##obj1.callingPrivateMethod()
##obj1.publicPolicy()
##obj1.__privatePolicy()
##obj2 = Rbi()
##obj2.publicPolicy()
##obj2.__privatepolicy
##obj2 = Rbi()
##obj2.publicPolicy()
##obj2._Rbi_privatePolicy()
##obj1.callingPublicMethod()
