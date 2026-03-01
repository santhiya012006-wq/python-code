#list []
print("==================LIST==============")
a=[1,2,3,1]    #allow duplicate
print(type(a)) #give the type
a.append(4)     #append add a value at the last position of the list
a.append("san")
print(a)
a[1]=12    #insert a value at the particular position
print(a)
a.remove(1)    #removes the value
print(a)
a.pop(3)        #removes the value using index
print(a)
a.pop()         #do not give index that means remove last element
print(a)
b=[5,6,7]
a.extend(b)     # that combines b with a
print(a)


#tuple ()
print("==================TUPLE====================")
a=(1,2,3,4,1)    #allow duplicate
print(a)
b=list(a)    #tuple converted into list
print(b)
b.append("santhiya")
print(b)


#set {}
print("=======================SET===================")
a={1,2,3,5,1}   # set can't allow duplicate
print(a)
