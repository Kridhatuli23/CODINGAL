class vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
mode1X= vehicle(240,18)
mode2Y= vehicle(180,20)
print("Mode 1 max speed=",mode1X.max_speed)
print("Mode 1 mileage=",mode1X.mileage)
print("Mode 2 max speed=",mode2Y.max_speed)
print("Mode 2 mileage=",mode2Y.mileage)