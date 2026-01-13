# def hello():
#     print(" hello world ")

# hello()

# def add():
#     x =23
#     y=23
#     print(x+y)
# add()    


# parameter  and argumnet
 
# def add(x,y):
#     print(x+y)

# add(12,34)   

# def rec(len,wid):
#     print(len*wid)
# rec(12,3)    



# arbvitary argument 

# def hello(*name):
#     print("hello my name is ",name[0])
# hello("john","lisa","peter")




# return 
# def helo():
#     return("helllo  world")
# print(helo())

# def add(a,b):
#     return("the addition of two number ",a+b)
# print(add(2,3))




# def hello():
#     print("hello")
#     return hello()
# print(hello())


# def fact(n):
#     if n==1:
#         return 1
#     else:
#         return ( n *fact(n-1))
# print(fact(5))    


# # lambda function
# a = lambda b: b*5
# print(a(4))

# x = lambda a,b,c: (a+b) *c
# print(x(3,7,2))


# global scope and local

# x =24
# print("first bariable x", x)
# def hello():
#     global x
#     x =25
#     return x
# print(hello())
# print(x)


# problem solving 
# def maximmum_num( val1, val2, val3):
#     if val1 >val2 and val1 >val3:
#         print(val1,"is the greatest numver")
#     elif val2 > val1 and val2 >val3:
#         print(val2,"is the greatest number")
#     else:
#         print(val3,"is the greatest  number ")
# maximmum_num(12,5,9)            
#  writet a  python program by fun to create  and print a list where the  value are square ofa number  between 1 and 30
# def createlist():
#     l=[]
#     for i in range(1,31):
#         l.append(i**2)

#     return l 
# print(createlist())



# wriete a fun taht take a number as a patreamete and check if the number is prime or not
# def checknum(num):  
#     if num==1:
#         print("it is not prime ")
#     if num ==2:
#         print("it is prime number ")
#     for  i in range(2,num):
#         if num %i ==0:
#             print("it is  not a prime number ")
#             break
#         else:
#             print("it is a prime number ")      
# checknum(10)                  

# write a python fun to sum all the number  in a list 
# def add(number):
#     total =0
#     for i in  number:
#         total = total+i
#     return(total)


# print(add([12,4,5,6,7,8]))

#  fibonacii series
# def fs(num):
#     if num ==1:
#         return(0 )
#     elif num ==2:
#         return (1)
#     else:
#         return (fs(num-1)+fs(num-2))
# print  (fs(9))