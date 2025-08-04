a='I love Bangladesh'
# print(a.find('a'))
# print(a[0:6])
# print(a[0:])
# print(a[-17:])
# print(a.upper())
# print(a.lower())
# print(a.capitalize())
print(a.count('a'))
print(len(a))
print(a.index('h')) #jekono letter er idex nun ber korsi & akadhik letter thakle shudhu 1st er ta dekhabe
print(a.find('h')) #same kaj
print(a.replace('Bangladesh','India'))
print(a.count('e')) #koto gulo e ase
print(a.swapcase())



print(a.split()) # word gulu alada kore
j='if,i,were,,a,king'
print(j.split(','))

g='      i love  bangladesh    '
print(g.strip()) #ojajito space remove
k='.......i love  bangladesh.........'
print(k.strip('.')) #same

print(a.center(50)) # age pore space niye middle korse with 50 len
print(a.center(50,'.'))

#ager diner kaj
x=input('enter your name:')
y=input('Enter your age:')
z=input('Enter your subject:')
#i want as-- my name is titas, i am 25 years old, i am learning statistics
t='My name is {}, I am {} years old, I am learning {}'
print(t.format(x,y,z))
# udate way
print(f'My name is {x}, I am {y}, I am learning {z}')

#scaping
# t='It\'s Alright'
# t='It\\s Alright'
# t='It\ns Alright'
t='It\ts Alright'
t='It\bs Alright'
print(t)
