#if condition
'''name = input("Enter Name:")
if name == "durga":
    print("hello durga good morning")
print("how are you!!!")'''

#if and else
'''name = input("Enter Name:")
if name == "durga":
    print("hello durga good morning")
else:
    print("hello guest good morning")
print("how are you!!!")'''

#if,elif and else
#1)
'''a = int(input("enter value of a"))
b = int(input("enter value of b"))
c = int(input("enter value of c"))

if a > b and a > c:
    print("a is greater")
elif b > a and b > c:
    print("b is greater")
else:
    print("c is greater")'''

#2)

'''ch = int(input("Enter a digit:"))
if ch == 0:
    print("ZERO")
elif ch == 1:
    print("ONE")
elif ch == 2:
    print("TWO")
elif ch == 3:
    print("THREE")
elif ch == 4:
    print("FOUR")
elif ch == 5:
    print("FIVE")
elif ch == 6:
    print("SIX")
elif ch == 7:
    print("SEVEN")
elif ch == 8:
    print("EIGHT")
elif ch == 9:
    print("NINE")'''


#iterative statements
#1)
'''for x in range(5):
    print(x)'''

#2)
'''n = int(input("enter the value of n"))
for i in range(n):
    if(i % 2 == 0):
        print(i)'''
#3)
'''for x in range(10,0,-1):
    print(x)'''
#4)
'''s = input("enter a string\n")
for ch in s:
    print(ch,end ="")'''
#5)
'''for x in range(4):
    for y in range(4):
        print(y,end ="")
    print("")'''
#6)
'''n = int(input("enter number of rows:"))
for i in range(1,n+1):
    print("*" * i)'''

#7)while loop
 #1)
'''x = 1
while x <= 10:
    print(x)
    x=x+1'''

#2)
'''n = int(input("enter n value"))
i = 1
sum = 0
while i<=n:
    sum = sum+i
    i=i+1
print(sum)'''

#-----transfer statements
#1)break

'''for i in range(10):
    if i == 7:
        print("processing is enough...plz break")
        break
    print(i)'''
#2)
'''cart = [10,20,600,60,70]
for item in cart:
    if item > 500:
        print("to place this order insurence must be required")
        break
    print(item)'''

#3)
'''marks = [40,41,59,89,60]
for sub in marks:
    if(sub < 40):
        print("Student is Failed")
        break
    
else:
    print("Student is Passed")'''

#1)continue

'''numbers= [10,20,0,5,0,30]
for n in numbers:
    if n == 0:
        print("hey how we can divide with zero..just skipping")
        continue
    print("100/{}={}".format(n,100/n))'''  #{} means placeholder that is format specifier type in c language.





#list data structures
'''list = eval(input("enter no:"))
print(list)
print(type(list))'''
   # example
'''l = list(range(0,10,2))
print(l)
print(type(l))'''


#split function
s = "learning python is very easy !!!"
l=s.split()
print(l)
print(type(l))









