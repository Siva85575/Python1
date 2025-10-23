#d={} or d=dict()
'''d={}
d[100]="srinu"
d[200]="ravi"
d[300]="shiva"
print(d)'''

#another way
'''#d={100:'srinu',200:'ravi',300:'shiva'}
print(d[100])'''

#update dictionary
'''d={}
d[100]="satwick"
d[200]="karthik"
d[300]="shiva"
d[200]="raju"
print(d)'''

#deleting
#syntax:del d[key]
'''d={100:'srinu',200:'ravi',300:'shiva'}
print(d)
del d[100]
print(d)'''

#clear()
'''d={100:'srinu',200:'ravi',300:'shiva'}
print(d)
d.clear()
print(d)'''

#deleting dictionary
'''d={100:'srinu',200:'ravi',300:'shiva'}
print(d)
del d
print(d)'''

#imp functions of dictionary
#1.dict()
#len():
#clear():
#get():


def display():
    print("hello")

display()
def sum(a,b):
    c=a+b
    print(c)

def sum_dif(a,b):
    c=a+b
    d=a-b
    return c,d

a,b=sum_dif(30,20)
print(a)
print(b)










