import math


class cse:
    def mech(self, r):
        area = math.pi * r * r
        print(area)


radius = float(input("Enter radius: "))
obj = cse()
obj.mech(radius)
