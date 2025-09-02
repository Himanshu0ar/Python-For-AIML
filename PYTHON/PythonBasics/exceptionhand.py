# "Happy" + 23 ----> type error
#  10/0 ----> zero division error
#Errors cannot be handle but exceptions can be handle.     print("hello)--->error
#there are 4 types of blocks in exception handling:
# 1.try   2.except   3.else    4.finally    5.Raise


#synax:
""" try:
        #code containing exceptions
    except [exceptionname]:
        #code to handle exception (if occured)
    else:
        #code to execute when no exception occured
    finally:
        #always execute  
"""

"""n1 = int(input())
n2 = int(input())
try:
    div = n1/n2
    print("")
except (ZeroDivisionError , NameError) as obj:
    print(obj)
else:
    print("No Error Occured")
finally:
    print("Execution Completed")"""


#Print Execution name:
"""1.using exception class module
    2.using sys module
"""

# n1 = int(input())
# n2 = int(input())
# try:
#     div = n1/n2
# except Exception as var:
#     print(var)
#     print(var.__class__)


# import sys
# n1 = int(input())
# n2 = int(input())
# try:
#     div = n1/n2
# except:
#     print(sys.exc_info()[0])   #exception name
#     print(sys.exc_info()[1])   #exception information


#Raise:- khud se error raise krna.
age = int(input("Tell Your Age:"))
try:
    if age < 10 or age > 18:
        raise ValueError("your age must be between 10 to 18")
    else:
        print("Welcome to the club.")
except Exception as err:
    print(f"an error ocurred as {err}")

print("The Club will start soon.")