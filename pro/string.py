# length
# count
# upper
# lower
# index
# capitalize
# casefold
# find  
# format/
# center

# a="Harry Potter and the goblet of fire "
# print(a)

# print(len(a))
# print(a.count("o"))
# print(a.upper())
# print(a.lower())
# print(a.index("o",15,34))
# print(a.capitalize())
# print(a.casefold())
# print(a.find("o"))
# name = "homisha"
# age = 21

# b=" my name is {}.and my age is {}"
# print(b.format(name, age))
# print(name.center(34,"*"))


# string function


# isalnum
# a="Hello"
# d ="1222"
# b="eeuxhxn31"
# c=" "
# print(b.isalnum())
# print(a.isalnum())
# print(c.isalnum())
# print(a.isalnum())
# print(a.isalpha())
# print(b.isalpha())
# print(b.isalpha())
# print(a.isdecimal())
# print(a.isdigit())
# print(a.isnumeric())
# print(d.isnumeric())
# print(a.islower())
# print(a.isupper())
# print(a.isspace())
# print(a.istitle())


# more function on striung 

# a="harrypotter"
# print(a.endswith("r"))



# a= "harry pottter"
# print(a.startswith("p"))
# a= "harry pottter"
# print(a.swapcase())


# a=" ********** harry potter   ................"
# print(a)
# print(a.strip(".,*,"))

# a="harry potter "
# x=a.ljust(20,"*")
# print(x," is fav movie")

# a="harry potter "
# x=a.rjust(20,"*")
# print(x," is fav movie")

# a="my name is john"
# print(a.replace("john", "lisha"))
# print(a.rindex("my"))

# slicing in string //////////////////////////////////////////

# a="jenny ortiga and her series"
# b="0123456789"
# print(b[::2])
# print(b[::3])
# print(b[:7:2])
# print(b[::-1])
# print(b[6::-1])

# print(a)
# print(a[0:5])
# print(a[6:12])
# print(a[:5])
# print(a[-4:])

# problem solving /
# 


# write a program for fibonacci seriesa
# a=0
# b=1

# n = int(input("enter the number "))
# if n==1 :
#     print(1)
# else:
#     print(a)
# print(b)


# for i in range(2,n):
#     c=a+b
#     a=b
#     b=c
#     print(c) 

# prime /

# num = int(input("enter the number "))
# if num <=1:print("not a prime numbeer")
# else:
#     for i in range( 2,num):
#         if num %i ==0:
#             print("number is not prime ")
#             break
#         else:
#             print("it is prime number ")
            
# palindrom
# num=int(input("enter the number "))

# temp = num
# rev =0
# while num>0:
#     digit = num%10
#     rev= rev*10+digit

#     num=num//10

#     if rev ==temp:
#         print("it is palindrom")
# else:
#     print("it is not palin no")    



# a="hello"
# b=a.replace("e"," ")
# print(b)

# a="g.d.s.e.d.f"
# b=a.replace(".","")
# print(b)

# next problem
# a= input("enter the number ")
# print(a[::-1])


# a= input("enter the number ")
# print(a.isdigit())

# a=input("enter the number ")
# rev = a[::-1]
# if  a == rev:
#     print("it is a palindrom")
# else:    
#     print("it is not palindrom")

# a=input("enter the number ")
# vowels =0
# for i in a:
#     if i=="a" or i=="

# a=input("enter the number ")
# print(a.istitle())