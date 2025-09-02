 #add two numbers:
"""num1 = input("Enter no. a :")
num2 = input("Enter no. b :")

print(int(num1) + int(num2))"""


#Sqrt of any num:
"""import math
num1 = input("Enter no. a :")
sr = math.sqrt(int(num1))
print("sqr root is : ",sr)"""


#Area of tringle:
"""h = float(input("Enter no. h :"))
b = float(input("Enter no. b :"))
ar = 1/2*h*b
print(ar)"""


#Swap two variables:
"""n1 = int (input("Enter any num 1 :"))
n2 = int(input("Enter any num 2 :"))
swp = n1
n1 = n2
n2 = swp 
print("n1 : ",n1,"n2 : ",n2)
"""
#OR
"""n1 = int(input("Enter any num 1 :"))
n2 = int(input("Enter any num 2 :"))
n1,n2 = n2,n1 
print("n1 : ",n1,"n2 : ",n2)"""


#km to miles:
"""no_km = float(input("Enter distance in km : "))
no_miles = (no_km*0.62137)
print("Distance in miles : ",no_miles)"""


#pos,neg or zero:
"""no = int(input("Enter a num : "))
if(no<0):
    print("negative")
elif(no==0):
    print("Zero")
else:
    print("Positive")"""


#even or odd:
"""no = int(input("Enter a no. : "))
if(no % 2 != 0):
    print("ODD")
else:
    print("EVEN")    """


#leap or not:
"""year = int(input())
if(year%400 == 0  or year%4 == 0 and year%100 != 0):
    print("Leap year")
else:
    print("Not Leap year")"""
     


#Largest among 3 numbbers:
"""n1 = int(input("Enter a no. : "))
n2 = int(input("Enter a no. : "))
n3 = int(input("Enter a no. : "))

if(n1>n2 and n1>n3):
    print(n1," is greater")
elif(n2>n3):
    print(n2," is greater")
else:
    print(n3," is greater")"""


#is prime or not:
"""no = int(input("Enter a no. : "))
if(no == 1):
    print("Not prime nor composite")
if(no>1):    
    for i in range(2,no):
        if(no % i == 0):
            print("not prime")
            break
    else:
        print("prime")  
"""


#generate a random number:
"""import random
no = random.randint(1,6)
print(no) """


#all prime nos bw a range:
"""min = int(input("Enter the min limit: "))
max = int(input("Enter the max limit: "))

for num in range(min,max+1):
    if(num > 1):
        for i in range(2,num):
            if(num % i == 0):
                break
        else:
            print(num)"""


#fatorial:
"""def factorial(num):
    fact = 1
    if(num == 0 or num == 1):
        return 1
    else:
        for i in range(1,num+1):
            fact = fact * i
        return print(fact )   

num = int(input("Enter a num: "))
factorial(num)
"""

#count the characters in a string
"""inp = int(input("Enter any input: "))
count = 0
sttr = str(inp)
for i in sttr:
    count += 1
print(count)"""   


#sum of digits in number:
"""inp = int(input("Enter any input: "))
count = 0
sttr = str(inp)
for i in sttr:
    count = count + 1
    sum = 0
for j in range(0,count):
    last_digit = inp%10
    sum = int(sum+last_digit )
    inp = inp/10
print(sum)"""


#To print all the keywords.
"""from keyword import * 
print(kwlist)"""


#To print decimal into bin, hex, oct.....
"""print(bin(5))
print(oct(88))
print(int(0xFACE))"""


#Take input in a single line and find sqrt and pow.
"""from math import *
a,b = map(eval,input(). split())
c = eval(input())
c = pow(a,b)
d = sqrt(c)
print(f"{c:,.6f}")
print(f"{d:,.6f}")"""


#Hackerrank Question.
"""C,D,N = map(eval,input().split())
t = N*D+C
ans = t-N
print(ans)"""


#Minimum bit flip
"""A,B = map(eval,input().split())
C = A^B
D = bin(C).count("1")
print(D)"""


#sum of digits = prod of digits then print spy else No....
"""no = int(input())
sum = 0
prod = 1
while no != 0:
    last = no%10
    sum = sum + last
    prod = prod * last
    no=no//10

if(sum == prod):
    print("spy")
else:
    print("No")"""


#To print a heart.
#print("\u2665")


#WAP to append elements in empty list.
"""a = []
size = int(input("size : "))
for i in range(size):
    val = eval(input())
    a.append(val)
print(a)"""


#WAP to convert secs into hours,mins,secs.
"""secs = int(input())
hours = secs//3600
min = (secs % 3600)//60
sec = (secs % 3600)%60
print(hours)
print(min)
print(sec)"""


#Swap(upper or lower) the characters of  user given string ? 
"""def swap_case(s): 
    text=list(s) 
    for i in range(len(text)): 
        if text[i]>='A' and text[i]<='Z': 
            text[i]=text[i].lower() 
        elif text[i]>='a' and text[i]<='z': 
            text[i]=text[i].upper() 
 
    return ''.join(text) 
 
s = input() 
result = swap_case(s) 
print(result) """


#input two lists and merge them into one sorted list.
"""list1 = list(map(int,input().split()))
list2 = list(map(int,input().split()))
list1.sort()
list2.sort()
lista  = list1 + list2
lista.sort()
print(lista)"""


#Rotate the list by k times.
"""list1 = [1,2,3,4,5,6]
k = int(input())
l = len(list1) 
for _ in range(k % l):
    temp = list1[-1]
    for i in range(1,l):
        list1[l-i]  = list1[l-i-1]
    list1[0] = temp
print(list1)"""



        
