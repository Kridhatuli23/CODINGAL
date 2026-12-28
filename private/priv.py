class kridha:
    __privatevar=23
    def __privmeth(self):
        print("I am Kridha and I am 14 years old.")
    def hello(self):
        print("The private variable value is",kridha.__privatevar)
foo=kridha()
foo.hello()
foo.__privmeth