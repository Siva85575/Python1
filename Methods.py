#methods
 #1)instance
'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print('Hi',self.name)
        print('your marks are:',self.marks)
    def grade(self):
        if self.marks >= 60:
            print('you got first grade')
        elif self.marks>=50:
            print('you got second grade')
        elif self.marks>=35:
            print('you got third grade')
        else:
            print('you are failed')
n = int(input('enter number of students:'))
for i in range(n):
    name=input('enter name')
    marks=int(input('enter marks'))
    s=student(name,marks)
    s.display()
    s.grade()
    print()'''

#2)class
'''class test:
    count=0
    def __init__(self):
        test.count=test.count+1
    @classmethod
    def noOfObjects(cls):
        print('the number of objects created for test class:',cls.count)
t1=test()
t2=test()
test.noOfObjects()
t3=test()
t4=test()
t5=test()
test.noOfObjects()'''

#3)static
'''class aditya:
    @staticmethod
    def add(x,y):
        print("the sum value is:",(x+y))

    @staticmethod
    def sub(x,y):
        print("the subtraction value is:",(x-y))

    @staticmethod
    def avg(x,y):
        print("the average value is:",(x+y)/2)

aditya.add(200,100)
aditya.sub(200,100)
aditya.avg(200,100)'''

#destructor
'''import time
class test:
    def __init__(self):
        print()
    def __del__(self):
        print()
t1=test()
t1=None
time.sleep(5)
print("end of application")'''

#single inheritance
'''class animal:
    def sound(self):
        print("animal sound")
class dog(animal):
    def bark(self):
        print("bark")

d = dog()
d.sound()
d.bark()'''

#multiple inheritance
'''child class'''
    '''class c(a,b):
        pass'''


#multilevel inheritance

#hierarchial inheritance







    

 
