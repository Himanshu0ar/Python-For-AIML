"""def square(n):
    '''Takes in a number n , return the square of n.'''  #docstring written after where we define function. 
    print(n**2)
square(5)    
print(square.__doc__) """     #this is a docstring which is dfferent from comment.


#PEP 8
#the zen of python--
"""import this"""

#factorial function with docstring.
def factorial(no):
    '''this is the function used to find factorial of any number.'''
    fact = 1
    for i in range(1,no+1):
        fact = fact * i
    return fact
num = int(input())
print(factorial(num))
print(factorial.__doc__)