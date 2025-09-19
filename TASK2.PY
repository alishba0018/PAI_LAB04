from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Triangle(Shape):
    def __init__(self,breadth,height):
        self.breadth= breadth
        self.height= height
    def area(self):
        print("The area of triangle is: " ,0.5*self.breadth*self.height)    

class Rectangle(Shape):
    def __init__(self,breadth,lenght):
        self.breadth= breadth
        self.lenght= lenght
    def area(self):
        print("The area of rectangle is: " ,self.breadth*self.lenght)    

class Square(Shape):
    def __init__(self,length):
        self.length= length
    def area(self):
        print("The area of square is: " ,self.length*self.length)                    


t=Triangle(4,5)
t.area() 

r=Rectangle(4,5)
r.area()

s=Square(4)
s.area()