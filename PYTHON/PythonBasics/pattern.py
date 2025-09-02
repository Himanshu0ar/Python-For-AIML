"""n = int(input())
for  i in range(n):
    print("*" , end=' ')"""


"""n = int(input())
for i in range(1,n+1):
    print(f"{i}"*n)"""


"""n = int(input())
for i in range(n,0,-1):
    print(f"{i}"*n)"""


"""n = int(input())
for i in range(n):
    print(f"{chr(65+i)}"*n)"""


"""n = int(input())
for i in range(n):
    for j in range(1,n+1):
        print(j, end = '')
    print()"""


"""n = int(input())
for i in range(n):
    for j in range(n,0,-1):
        print(j,end = '')
    print()"""

"""n = int(input())
for i in range(n):
    for j in range(n):
        print(f"{chr(65 + j)}",end = '')
    print()"""


"""n = int(input())
for i in range(n):
    for j in range(1,n+1):
        print(f"{chr(65+n-j)}",end = '')
    print()
"""

#print right angle tringle using *
"""inp = int(input("Enter a num:"))
for i in range(1,inp+1):
    print(''.join('*'for _ in range(i)))"""
#OR
"""inp = int(input())
for i in range(1,inp+1):
    for j in range(i):
        print("*", end = '')
    print()"""
#Reverse.
"""n = int(input())
for i in range(n,0,-1):
    for j in range(i):
        print("*",end='')
    print()"""


"""n = int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end = '')
    print()"""

    


#Right angle tringle with increasement of 2.
"""inp = int(input("Enter a num:"))
for i in range(1,(inp+1)*2,2):
    print(''.join('*'for _ in range(i)))"""


"""n = int(input())
for i in range(n,0,-1):
    for j in range(i):
        print("*",end = '')
    print("")"""


#Pyramid.
"""n = int(input())
for i in range(n):
    for j in range(n-i-1):
        print(" ",end = "")
    for k in range(i+1):
        print("*",end = " ")
    print("")"""


#Reverse pyramid.
"""n = int(input())
for i in range(n):
    for j in range(i+1):
        print(" ", end = '')
    for k in range(n-i):
        print("*",end = " ")
    print("")"""


#Diamond.
"""n = int(input())
for i in range((n//2)+1):
    for j in range((n//2)-i):
        print(" ",end = "")
    for k in range(i+1):
        print("*",end = " ")
    print("")
for m in range(n//2):
    for o in range(m+1):
        print(" ", end = '')
    for p in range((n//2)-m):
        print("*",end = " ")
    print("")"""


"""n = int(input())
for row in range(1,n+1):
    for col in range(1,n*2):
        if row == n or row+col == n+1 or col - row  == n-1:
            for i in range(1,n*2):
                print("*" , end = "")
        else:
            print(end = " ")
    print()"""  # not completed

