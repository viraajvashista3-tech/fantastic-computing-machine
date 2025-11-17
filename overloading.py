class overload:
    def __init__(self,a):
        self.a = a
    def __lt__(self,other):
        if self.a < other.a:
            return "The first is less than the second"
        else:
            return "The second is less than the first"
    def __eq__(self,other):
        if self.a == other.a:
            return "They are equal"
        else:
            pass
object1 = overload(10)
object2 = overload(6)
o3 = overload(5)
o4 = overload(5)
print(object1 < object2)
print(o3 == o4)