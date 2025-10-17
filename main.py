from abc import ABC, abstractmethod
class Car(ABC):
    def move(self):
        pass

class BMW(Car):
    def move(self):
        print("i can drift very well")

class Ferrari(Car):
    def move(self):
        print("i am very fast")
    
class Mercedes(Car):
    def move(self):
        print("i am also very fast")

class Porsche(Car):
    def move(self):
        print("i am a Fancy car")

R = BMW()
R.move()
K = Ferrari()
K.move()
R = Mercedes()
R.move()
K = Porsche()
K.move()