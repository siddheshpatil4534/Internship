#Multi level inheritance

#example 1
class Vehicle(): #parent
    def vehicle_info(self):
        print("In vehical class")

class Car(Vehicle):    #child
    def car_info(self):
        print ('In child car class')

class Sports_car(Car):   #child
    def sports_car_info(self):
        print('Inside sport car class')


#create obj of sports car
s_car = Sports_car()

#Access vehicle's and car's info using sports car info
s_car.vehicle_info()
s_car.car_info()
s_car.sports_car_info()


#example 2 class mother , class father inherit from mother and child inherit from father

#Multi level inheritance

class Mother(): #parent
    def mother_info(self):
        print("Inside mother class ")


class Father(Mother):    #child
    def father_info(self):
        print ('Inside  mother child class')

class child(Father):   #child
    def child_info(self):
        print('Inside father child class')


#create obj of sports car
child=child() 

#Access vehicle's and car's info using sports car info
child.mother_info()
child.father_info()
child.child_info()