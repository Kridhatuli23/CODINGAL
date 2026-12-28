class point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __str__(self):
        return "({1},{0})".format(self.x,self.y)
p1=point(9,10)
print(p1)