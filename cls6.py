# #creating function
# def rahim():
#     print('I love bangladesh')
# rahim()
# rahim()
# rahim()  

# def titas():
#     print(5+2)
# titas()

###########################-------
# def addition(a,b):  #here a and b parameter 
#     print(a+b)
# addition(5,4)   # parameter er value

# def addition(a=5,b=4):  #here a and b parameter 
#     print(a+b)
# addition()
# addition(8) # a ke overlap kore b er sathe add hbe
# addition(2,5) #a and b dui tai overlape 
# addition(5,7)  # b ke overlape


# def addtion(*a): #  * use korsi jate ekhne onek value nite pare
#     # return sum(a)
#     print(sum(a))
# num=[]
# for i in range(5):
#     num1=float(input(f'enter a number {i+1}:'))
#     num.append(num1)
# result=addtion(*num)



# def addition(*a): # *deya mane joto gulo issa value neya jabe
#     print(sum(a)) # a+a+a+a+a
# addition(5,8,4)

# addition
# x=[3,5,6]
# print(sum(x))





## recursion function
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# result=factorial(5)
# # print(result)
# a=int(input('Enter a number'))
# print(factorial(a))



### lamda function
# result=lambda a: a+10   1#ekhane result tai function er naam hoye jai
# print(result(12))

a=(1,5,7,8,[4,56])
a[4].append(6)
print(a)
