#overloading '+'
'''class point:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __add__(self,other):  #overloading +
        return point(self.x + other.x , self.y + other.y)

    def __str__(self):
        return f"({self.x},{self.y})"

p1=point(1,2)
p2=point(3,4)
#print(p1 + p2)
p3 = point(0,0)
p3 = p1+p2
print(p3)'''

#overloading '=='
'''class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll

    def __eq__(self,other):
        return self.roll==other.roll
s1=student("anil",101)
s2=student("ravi",102)
print(s1==s2)'''

#method overloading
 #default
'''class Demo:
    def greet(self,name=None):
        if name:
            print(f"Hello,{name}!")
        else:
            print("Hello!")
obj = Demo()
obj.greet()
obj.greet("Anil")'''

 #variable length
'''class calculator:
    def add(self,*args):
        return sum(args)
c = calculator()
print(c.add(2))
print(c.add(2,3))
print(c.add(1,2,3))'''


#constructor overloading
'''class student:
    def __init__(self,name=None,age=None):
        if name and age:
            print(f"Name:{name},Age:{age}")
        elif name:
            print(f"Name:{name}")

        else:
            print("No details")

s1=student()
s2=student("Ravi")
s3=student("Anil",20)'''






