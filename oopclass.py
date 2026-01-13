#  class  and object   
# class DemoClass:
#     a=10
#     def sumvalue(self):
#         print(20+22)


# demoobject=DemoClass()    
# demoobject1=DemoClass()    
# print(demoobject.a)
# # print(demoobject1.a)
# demoobject.sumvalue()


# method and constructor

# class DemoClass:
#      a=10
#      def __init__(self):
#            print(" ws cube tech")
#     #  def showvalue(self):
#     #       self.c=self.a*self.a
#     #       print(self .c)
#      def showvalue1(self,a,b):
#             print(a+b)


# obj=DemoClass()
# # obj.showvalue()    
# obj.showvalue1(2,3)    
          



#  inheritance 
# class a:
#      def displaya(self):
#           print(" welcome to  ws cubetech a")
# class b(a):
#      def displayb( self):
#           print(" welcome  to  ws cubetech b")
# class c(b):
#      def displayc(self):  
#         print(" welcome  to  ws cubetech b")
                  

# obj =c()   
# obj.displaya()
# obj.displayb()       
# obj.displayc()       


# encapsulation

# class student:
#     def __init__(self):
#         self.__name=""
#     def getname(self):

#          return self.__name
#     def setname(self,name):
#             self.__name=name
# obj= student()
# obj.setname("nitin ")
# name =obj.getname()
# print(name )

# polymorphish

# l=[10,20,30,40,50]
# print(len(l))
# s=" welcome"
# print(len(s))
    




# fun overloding 

# class ws:
#     def displayinfo(self, name='' ):
#         print("welcome to ws cube tech" + name )
# obj= ws()
# obj.displayinfo()
# obj.displayinfo(" python ")





# fun overridding 
# class ws:
#     def displayinfo(self):
#         print("welcome to ws cube tech"  )
# class iip(ws):
#      def displayinfo(self):
#         super().displayinfo()
#         print("welcome to iip"  )


# obj=iip()
# obj.displayinfo()















# class DemoClass:
#     x=34
#     def sumvalue(self):
#         print(20+30)
        
        

# demoobject=DemoClass()
# # demoobject1=DemoClass()

# # print(demoobject.x)
# # print(demoobject1.x)
# demoobject.sumvalue()

# class MyClass:
#     c=67
#     def sumvalue(self):
#         print(20+12)

# classobject = MyClass()
# print(MyClass.c)  
# classobject.sumvalue()