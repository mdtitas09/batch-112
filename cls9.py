# class Myclass:
#     a=10

#     def myfunc(self):
#         print('Hello')

# x=Myclass()
# # print(x.a)
# x.myfunc



# class Student:
#     def __init__(self,name,age):  #constractor _int_
#         self.x=name
#         self.y=age
#         # print(self.x,self.y)


# student=Student('Titas',45)
# print(student.x)
# print(student.y)



# class Namta:
#     def __init__(self,num):
#         for i in range(1,11):
#             print(f"{num}x{i}={num*i}")

# namta=Namta(6)

#without constractor
# class Namta:
#     def myfunc(self,num):
#         for i in range(1,11):
#             print(f"{num}x{i}={num*i}")

# namta=Namta()
# namta.myfunc(6)


# class Namta:
#     def __init__(self,num):
#         for i in range(1,11):
#             print(f"{num}x{i}={num*i}")

# num2=int(input('Enter A Number:'))
# Namta(num2)


# #inheritence
# class Parents:
#     a=10
#     b=15
#     def myfunc(self):
#         print('jello')

# class Child(Parents):
#     x=34
#     y=4554
#     def myfunc(self):
#         print('tello')

# # parent=Parents()
# child=Child()
# child.a


#polymar

class Dog:
    def speak(self):
        return 'woof!'

class Cat:
    def speak(self):
        return 'meaw!'

class Cow:
    def speak(self):
        return 'moo!'


# animal=[Dog(),Cat(),Cow()]
# for i in animal:
#     print(i.speak())


dog=Dog()
cat=Cat()
cow=Cow()
def animal_sound(animal):
    print(animal.speak)