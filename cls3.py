# a=10
# b=2
# print(a+b)
# print(a**b) #multiplication
# print(a//b) ## division result without fraction(3.85=3)


# #assingment operator
# a+=10 #now a=a+10
# print(a)

# a-=10 #now a=a-10
# print(a)

# a*=5 #now a=a*5
# print(a)

# a/=5 #now a-a/5
# print(a)
# a%=5 # reminder
# print(a)

# #== != < > >= <=
# print(a==b) #is a exactly equal to b
# print(a!=b) #a is not exactly equal to b
# print(a<b)
# print(a<=b)

#Logical operator : and or  not
# a=10
# b=32
# c=20
# print(a>b and b>) #intersection er moto kaj kore duitai true hole true hbe
# print(a>b or b>c) #jekono akti true holei true hbe
# print(not(a>b or b>c))



# identity operation : is , is not
# print(a is b) # a and b akoi a==b
# print(a is not b) #a!=b

# s="I love Bangladesh"
# print('Bangladesh'in s) # s er moddhe Bangladesh ase ki na
# print ('bangladesh'not in s)

#bitwise operator:& | ^ << >>  (binary)

# print(7&3)

# 0=0 0 0 0
# 1=0 0 0 1
# 2=0 0 1 0
# 3=0 0 1 1
# 4=0 1 0 0
# 5=0 1 0 1
# 6=0 1 1 0
# 7=0 1 1 1

# 0 1 1 1
# 0 0 1 1
# -------- &      
# 0 0 1 1 =3
# print(7&4)
# 0 1 1 1
# 0 1 0 0
# -------- &
# 0 1 0 0=4

# print(7|4)
# 0 1 1 1
# 0 1 0 0
# -------- |(or)
# 0 1 1 1=7


a=10
b=23
# if a==b:
#     print('Equal')
# else:
#     print('Unequa')

# if a==b:
#     print(a+b)
# elif a>b:
#     print(a-b)
# elif a<b:
#     print(b-a)
# else:
#     print('not mached')

marks=int(input('Enter the number :'))
if marks <= 100 and marks >0:
    if marks >=80:
        print('A+')
    elif marks >=70:
        print('A')
    elif marks >=60:
        print('A-')
    elif marks >=50:
        print('B+')
    elif marks >=40:
        print('c')
    elif marks <40:
        print('F')
else:
    print('Invalid input')