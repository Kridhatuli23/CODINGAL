class employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Destructor called")
def create_obj():
    print("Making object..")
    obj = employee()
    print("Function end...")
print("Calling create obj() function")
obj =create_obj()
print("program end...")