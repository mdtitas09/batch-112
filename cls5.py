 ######## list######
# a=[54,56,'Bangladesh',True,56,34] #list =[]
# print(a[0])
# print(a[2])

# for i in a:
#     print(i)

# for i in range(len(a)):
#     print(i,a[i])

# a=[54,56,'Bangladesh',True,56.34,True]
# print(a.count(True)) #to count the number of true in list


# a=[54,56,'Bangladesh',True,56.34]
# a.append('India') # list er last e kono element add korte
# a.insert(2,'india') #list er 2 no index e add india (jekono index ei kora jbe)
# a.remove(56.34) # remove element from list
# a.pop(2) #remove element by index no
# print(a)

# print(a.index('Bangladesh')) #element er index number ber


# a=[54,56,'Bangladesh',True,56.34,True]
# b=a.copy() # b is copy of a
# b.clear() # if we want clear b
# a.reverse()
# print(a)
# print(b)

#sorting kora
# a=[1,8,7,6,9,10]
# a.sort()
# print(a)
# b=['a','c','d','b']
# b.sort()
# print(b)


#----------two list marging
# a=[54,56,'Bangladesh',True,56.34,True]
# b=[4,8,9,5]
# a.extend(b) #a ke extent korlam b er sathe
# print(a)




#--------------list=[]
#--------------tuple =()
#--------------set= {}



###### ---tuple######  basically poriborton kora jai na
# a=(54,56,'bangladesh',True,56.34)
# print(type(a))
# print(a.index('bangladesh'))
# print(a.count(56))
### ei dui ta chara kisu kora jai na


# b=list(a) tuple ke list kora
# print(type(b))
# b.append(999)
# print(b)
# print(a)
# b.pop(2) #remove bangladesh
# print(b)
# a=tuple(b)
# print(a)



# a={54,56,'bangladesh',True,56.34}
# a.add('apple')
# print(a)
# b=a.copy()
# print(b)
# a.clear()
# a.discard('bangladesh')
# a.remove('bangladesh')
# b={4,2,3} 
# a.update(b) # marge korlam
# print(a)

# a={2,3,4,5}
# b={5,6,3,2}
# c=a.difference(b) ### a set- b set
# print(c)
# d=b.difference(a)
# print(d)
# print(a.union(b))
# print(a.intersection(b))



###------------dictionary--------------
## dic={keyword:value}

# a={'name':'rahim','age':23,'roll':56}
# print(type(a))
# print(a)
# print(a['name']) #keyw diye call kori
# print(a.keys())
# print(a.values)
# a.clear()

# a.update({'subject':'python'}) ### add
# print(a)

# a.pop('name') ### remove
# print(a)
# print(a.get('name'))
# print(a.items())

## vertical print
# for i in a:
#     print(i,':',a[i])

a={
    'name':'Rahim',
    'age':45,
    'Roll':78
}
print(a)