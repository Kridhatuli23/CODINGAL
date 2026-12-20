class family:
    def __init__(self, eye, height):
        self.eye= eye
        self.height=height
    def traits(self):
        print("Eye colour:",self.eye)
        print("Height:", self.height)
class kid(family):

    def __init__(self,eye, height,name, age):
        self.name=name
        self.age=age
        super().__init__(eye,height)
    def traits(self):
        print("name:", self.name)
        print("age:",self.age)
        super().traits()
    def fav_hobby(self,hobby):
        self.hobby=hobby
        print(self.name,"loves",self.hobby)
child=kid("brown","123 cm","Maya","10")
child.traits()
child.fav_hobby("dancing")
print("Is kid a subclass of family?",issubclass(kid,family))


