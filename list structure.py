#LIST STRUCTURE
'''list.append("A")
list.append("B")
list.append("C")
print(list)

list=[]
for i in range(101):
    if i%10==0:
        list.append(i)
        print(list)
'''

#insert():
'''n=[1,2,3,4,5]
n.insert(1,888)
print(n)

n=[1,2,3,4,5]
n.insert(-10,999)  #if index is greater than max inserted atlast
                     #if index is smaller than min index then inserted at first
n.insert(10,999)
print(n)'''

#extend():
'''#1
order1=["chicken","mutton","fish"]
order2=["RC","KF","FO"]
order1.extend(order2)
print(order1)
 #2
order1=["chicken","mutton","fish"]
order1.extend("mushroom")
print(order1)'''

#remove():
'''#1
n=[10,20,10,30]
n.remove(10)
print(n)
#2
n=[10,20,10,30]
n.remove(40)
print(n)'''

#pop():
''' n=[10,20,30,40]
 print(n.pop())  #for last element
 print(n.pop(index))  #for index pop
 print(n)'''

#remove():
'''n=[10,20,30,40]
n.reverse()
print(n)'''

#sort():
'''n=[20,5,15,10,0]
n.sort()
print(n)


s=["dog","banana","cat","apple"]
s.sort()
print(s)'''

#---for reversing the sorted
'''s=["dog","banana","cat","apple"]
s.sort(reverse = True)
print(s)'''

#using maths operators for list objects:

#---1.concatenation(+)

'''a=[10,20,30]
b=[40,50,60]
c=a+b             #two operands should be list only
print(c)'''

#---2.repetition operator(*)

'''x=[10,20,30]
y=x*3
print(y)'''

#---3.comparison operator
'''x=["dog","cat","rat"]
y=["DOG","CAT","RAT"]

print(x==y)'''

#---memebership oerators
'''n=[10,20,30,40]
print(10 in n)
print(10 not in n)


n=[10,20,30,40]
n.clear()
print(n)'''

#nested list
'''n=[[10,20,30],[40,50,60],[70,80,90]]
print(n)
print("elements by rows wise:")
for r in n:
    print(r)
print("elements by matrix style:")
for i in range(len(n)):
    for j in range(len(n[i])):
        print(n[i][j],end=' ')
    print()'''



#TUPLE DATA STRUCTURE(we cannot modify tuple unlike list)
'''t=(10,)
print(t)
print(type(t))'''


#valid tuple
'''t=(10,)
t=10,20,30,40
t=10,
print(t)'''

#accessing elemnts of tuple
'''#--1.by using index:
t=(10,20,30,40,50,60)
print(t[0])
print(t[-1])

#--2.by using slice operator
t=(10,20,30,40,50,60)
print(t[2:5])
print(t[2:100])  #as 100 is not in tuple upto last taken
print(t[::2])'''

#maths operators for tuple
'''#---1.concat
t1=10,20,30
t2=40,50,60
t3=t1+t2
print(t3)
#---2.multiply
t1=10,20,30
t2=t1*3
print(t2)'''

##check#imp func of tuple
#1.len()
'''t=10,20,30
print(len(t))
#2.count()

#3.sorted
t=40,10,30,20
t1=sorted(t)
print(t1)
print(t)


t2=sorted(t,reverse=True)
print(t2)

print(max(t))
print(min(t))'''

n=[[10,20,30],[40,50,60],[70,80,90]]
print(n)
for r in reversed(n):
    print(r)
print("elements by matrix style: ")
for i in range(len(n)-1,-1,-1):
    for j in range(len(n[i])-1,-1,-1):
        print(n[i][j],end=' ')
    print()














    










