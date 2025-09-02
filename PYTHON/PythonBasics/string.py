#STRING FORMAT---
"""nam = "Himanshu"
print(nam)"""


#String is immutable(Non changable) 
"""name ="himanshu"
name(2) = "d"
print(name)
# Gives a error."""


#LENGTH OF STRING---
"""name = "himanshu"
print(len(name))"""


#SLICING---
"""name = "himanshu"
print(name[0:5])"""


#STR FUNCTION---
"""name = "himanshu"
name2 = "Dubey"
print(name.endswith("shu"))
print(name.capitalize())
print(name.replace(name,name2))
print(name.find("s"))"""


#WAP to check if a number entered by user is even or odd---
"""num = int(input("Enter Number : "))

if(num % 2 == 0):
    print("Even")
else:
    print("Odd")"""


#WAP to find max b/w 3 numbers entered by user---
"""num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))
num3 = int(input("Enter number 3 : "))
 
if(num1 > num2 and num1 > num3):
    print(num1)
elif(num2 > num1 and num2 > num3):
    print(num2) 
else:
    print(num3)"""


s='{0}, {1}, and {2}'
s.format('hello', 'good', 'morning')
print(s)