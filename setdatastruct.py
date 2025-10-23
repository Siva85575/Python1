'''#s={10,20,30}
print(s)
print(type(s))'''

#imp functions in set:
#1. add(x)

'''s={10,20,30}
s.add(40)
print(s)'''

#2.update(x,y,z)
'''s={10,20,30}
l=[40,50,60,10]
s.update(l,range(5))
print(s)                #in this set no order is mandatory unlike list and tuple
'''
#3. copy():
'''s={10,20,30}
s1=s.copy()
print(s1)'''
#4.pop():
'''s={10,20,30}
print(s)
print(s.pop())
print(s)        #pop function  removes first elements
print(s.pop())
'''

#5.remove(x)
'''s={10,20,30}
s.remove(30)
print(s)
s.remove(20)'''

#6.discard(x)
'''s={10,20,30}
s.discard(10)
print(s)
s.discard(50)
print(s)           #discard dont give error if element is no there unlike remove
'''

#7.clear()
'''s={10,20,30}
print(s)
s.clear()
print(s)'''

#-----------math operations on set
#1.union():
'''x={10,20,30,40}
y={30,40,50,60}
print(x.union(y))
print(x|y)  #we can use or operator also without union'''

#2.intersection():
'''x={10,20,30,40}
y={30,40,50,60}
print(x.intersection(y))
print(x&y)'''

#3.differnce():
'''x={10,20,30,40}
y={30,40,50,60}
print(x.difference(y))
print(x-y)
print(y-x)'''

#4symmetric_difference():
'''x={10,20,30,40}
y={30,40,50,60}
print(x.symmetric_difference(y))
print(x^y)'''







