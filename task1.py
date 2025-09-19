class Vehicle:

    def __init__(self,seatingCapacity):
        self.seatingCapacity=seatingCapacity 
        self.fare = seatingCapacity*100

    def displayFare(self):
        print(self.fare)
        
class Bus(Vehicle):
    def __init__(self,seatingCapacity):
        super().__init__(seatingCapacity)
        self.totalFare=self.fare+(self.fare*0.10)
    def displayFare(self):
        print(self.totalFare)

v1= Vehicle(90)
v1.displayFare()

b1=Bus(90)
b1.displayFare()