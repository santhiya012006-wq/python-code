def findevenorodd(num):
    if(num%2==0):
       print(num,"is even number")
    else:
       print(num,"is odd number")
a=int(input("enter value"))
findevenorodd(a)



def findpassorfail(mark):
    if(mark>=35):
        print("pass")
    else:
        print("fail")
b=int(input("enter value"))
findpassorfail(b)



def printrange():
    a=int(input("enter value"))
    b=int(input("enter value"))
    for i in range (a,b+1):
        print(i)
printrange()
    
