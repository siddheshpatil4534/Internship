import math

class shape: # parent class
    def class_area():
        pass
    def cal_peri():
        pass

class circle(shape):

    def __init__(self,r):
        self.r=r

    def calc_area(self):
        return math.pi * r * r

    def calc_peri(self):
        return 2*math.pi*r
    
r=4
c1=circle(r)
c_peri=round(c1.calc_peri(),2)
c_area=c1.calc_area()
print("Area of circle:",c_area)
print("Perimeter of circle:",c_peri)