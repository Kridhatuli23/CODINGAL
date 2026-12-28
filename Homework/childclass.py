class vehicle:
    def __init__(self,brand, max_speed):
        self.brand=brand
        self.max_speed=max_speed
    def show_details(self):
        print("The brand of car is",self.brand)
        print("The maximum speed of car is",self.max_speed,"km/h")

class car(vehicle):
    def __init__(self, number_of_seats, model_of_car, brand, max_speed):
        self.number_of_seats= number_of_seats
        self.model_of_car= model_of_car
        super().__init__(brand, max_speed)
    def inherit(self):
        print("The number of seats in cars are", self.number_of_seats)
        print("The model of car is", self.model_of_car)
    def fuel_type(self, fuel):
        print(self.model_of_car,"uses",fuel)
mycar=car(6,"Honda Amaze","Honda",180)
mycar.show_details()
mycar.inherit()
mycar.fuel_type("Petrol")
print("Is car a subclass of vehicle?",issubclass(car,vehicle))


