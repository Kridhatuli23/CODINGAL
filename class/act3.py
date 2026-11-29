class parrot:
    species="monkey"
    def __init__(self, age,name):
        self.age=age
        self.name=name
blu=parrot(5,"Blu")
wolfie=parrot(10,"Wolfie")
print("Blue is a",blu.species)
print("Wolfie is a",wolfie.species)
print(blu.name,"is",blu.age,"years old.")
print(wolfie.name,"is",wolfie.age,"years old.")