# for i in range(2,6,2):
#     print(i)


# for i in range(2,6):
#      print(i)


# n= 7
# for i in range(1,11):
#     print(n ,"x ",i,"=",n*i)


# # while loop 
# n=0
# while n<5:
#     print(n)
#     n+=1

# n=1
# a=int(input("enter the number "))

# while n<=10:
#     print(a,"x",n,"=",a*n)
#     n+=1


# # n=1
# # a=7

# # while n<=10:
# #     print(a,"x",n,"=",a*n)
# #     n+=1

 
# n=1
# while True:
#     print(n)
#     n+=1


# # while True:
# #     num1 = int(input("enter the number "))
# #     num2 = int(input("enter the  another number "))

# #     print(num1+num2)
# #     repeat = input("do yu want to stop the program")
# #     if repeat == "yes":
# #         break


# # nested loop

# # for i in range(1, 4):
# #     for j in range(1, 11):
# #         print(j, end=" ")  # stay on same line
# #     print()  # this creates the line break after the row


# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print ()

# # for loop with condition

# for i in range(1,11):
#     if i ==3:
#         print("add this song to the fav")
#     else:
#         print(i)

# # n=1
# # while n<=10:
# #     if n==3:
# #         print("add this to fav ")
# #     else:
# #         print(n)
# #     n+=1
         

# #  continue

# # for i in range(1,11):
# #     if i==5:
# #         continue
# #     else:
# #         print(i)
# # break
  
# for i in range(1,11):
#     if i==5:
#         break
#     else:
#         print(i)
  


# #     # sum of all even numvber  up to 50


# # sum =0
# # for i in range(1,51): 
# #     if i%2==0:
# #         sum+=i
# #         print("the sum  ",sum)

# # print square 

# # for i in  range(1,21):
# #     print(i, i**2)






# # write a program to find the sum of  first 10m  odd number 
# # sum =0
# # n=0
# # while n<=20:
# #     if n%2 !=0:
# #         sum+=n
# #     n+=1
# #     print(" the sum is ",sum)
        
# # create a billing system
# name = input("enter  the customer")
# total =0 
# while True:
#     print("enter the amount  and quantityy")
#     amount = float(input(" entret the amount "))
#     quantity = float(input("enter the quantity "))
#     total += amount*quantity
#     repeat  = input("do yu want  to add more items ?(yes/no):")
#     if repeat =="no" or repeat =="NO":
#         break
#     print("-"*40)
#     print("name:" ,name)  
#     print("amount to be paid:",total)
#     print("-"*40)
#     print("********************* happy shopping *****************")
#     repeat1 =input("do yu wnt to next customer:?(yes/no)")
#     if repeat1 =="no" or repeat =='NO':
#         break


    

# a="why fit in when you are born to stand out"
# print(len(a))
# print(a.count(a))
# print(a.lower())
# print(a.upper())
# print(a.title())