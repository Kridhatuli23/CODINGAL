class IOstring:
    def __init__(self):
        self.str1 = ""
    def gstring(self):
        self.str1 = input("Enter a string value:")
    def pstring(self):
        print("The result is:", self.str1.upper())
str1 = IOstring()
str1.gstring()
str1.pstring()
