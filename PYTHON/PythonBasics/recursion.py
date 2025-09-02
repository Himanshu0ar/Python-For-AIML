"""def factorial(no):
    if(no == 0 or no == 1):
        return 1
    else:
        return no * factorial(no-1)
    


num = int(input())
print(factorial(num))"""


"""num = int(input())
lst = [0,1]
a,b=0,1
for i in range(num):
    fibbo = a + b
    lst.append(fibbo)
    a = b
    b = fibbo
print(*lst)"""


"""def fibbonacci(no):
    lst = [0,1]
    a = 0
    b = 1
    for i in range(no-25):
        fibbo = a + b
        lst.append(fibbo)
        a = b
        b = fibbo
    return lst
num = int(input())
print(fibbonacci(num))"""


def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n-1)