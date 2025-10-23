#class
"""class student:
    '''This is student class with required data'''
print(student.__doc__)
help(student)"""

#class demo
"""class student:
    '''Class Demo on student class'''
    def __init__(self):
        self.name = 'srinu'
        self.age = 34
        self.marks = 80

    def talk(self):
        print("Hello I am:", self.name)
        print("My age is:", self.age)
        print("My Marks are:", self.marks)

s=student()
s.talk()"""

#class demo with parameters
"""class student:
    '''Class Demo on student class'''
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks

    def talk(self):
        print("Hello I am:", self.name)
        print("My age is:", self.age)
        print("My Marks are:", self.marks)

s=student('srinu',34,80)
s.talk()"""

#constructor
'''class test:
    def __init__(self):
        print("constructor execution...")
    def m1(self):
        print("Method execution...")
t1=test()
t2=test()
t3=test()
t1.m1()'''

'''class student:
    """This is student class with required data"""
    def __init__(self,x,y,z):
        self.name=x
        self.rollno=y
        self.marks=z

    def display(self):
        print("student name:{}\nMarks:{}".format(self.name,self.rollno,self.marks))

s1=student("durga",101,80)
s1.display()
s2=student("sunny",102,100)
s2.display()'''

#Instance variable
'''class student:
    def __init__(self,name,roll_no):
        #1.Instance variable created inside constructor using self
        self.name=name
        self.roll_no=roll_no
        print("inside constructor:")
        print("name:",self.name)
        print("roll number:",self.roll_no)


    def update_marks(self,marks):
        #2.Instance variable created modified inside method using self
        self.marks=marks
        print("\nInside instance method:")
        print(f"{self.name}'s Marks updated to:",self.marks)

#creating object of student
s1=student("anil",101)

    #3.accessing and modifying instance variables from outside the class using object reference
    class using object reference
        print("\nOutside of class:")
        print("name(before):",s1.name)

    #Modyfing instance variable
        s1.name="anil kumar"
        print("name(after):",s1.name)


    #calling instance method to add /update marks
        s1.update_marks(85)

    #accessing newly added instance variable(marks) from outside

        print("marks(outside):",s1.marks)'''

#deleting instance variables
'''class employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id
        self.salary=50000 #extra variable to show deletion
        print("constructor initialized:")
        print(self.__dict__)

    def remove_salary(self):
        #1.deleting instance variable within the class
        del self.salary
        print("\nAfter deleting 'salary' within class:")
        print(self.__dict__)

  #create object
e1=employee("anil kumar",1001)

        #2 deleting instance variable from outside of the class
        del e1.emp_id
        print("\n After deleting 'emp_id' from outside the class:")
        print(e1.__dict__)

    #call method to delete 'salary' from within the class
    e1.remove_salary()'''


#static variable
'''class test:
    x=10
    def __init__(self):
        self.y=20

t1=test()
t2=test()
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)
test.x=888
t1.y=999
print('t1:',t1.x,t1.y)
print('t2:',t2.x,t2.y)'''

'''class student:
    #static(class)variable
    college_name="aditya college"

    def __ini__(self):
        #1.accessing/modifying static variable inside constructor
        student.college_name'''







        






        
