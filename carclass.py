class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    def accelerate(self):
        self.speed = self.speed + 10
        print(self.speed)
W11 = Car("Mercedes",44)
W11.accelerate()
W11.accelerate()    