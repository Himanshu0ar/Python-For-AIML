"""lista = [1,2,3,"Shriji","Radhe",True]
if "Shriji" in lista:
    print("Yes")
else:
    print("No")
"""

#List Comprehensive:
"""lst = [i for i in range(8) if i % 2 == 0]
print(lst)
"""

#important question:
"""x = int(input())
y = int(input())
z = int(input())
n = int(input())
print([[i,j,k] for i in range(x+1) for j in range(y+1) for k in range(z+1) if(i+j+k == n)])"""

#LIST SLICING---
"""marks = [85,98,34,67,25]
print(marks[1:4])
print(marks[-3:-1])
print(marks[::-1])"""     #reverse 


#MODIFY LIST ---
list = ["apple","litchi","banana"]
list[1] = "papaya"    #Remove "litchi" and add "papaya" at its place.
print(list)
list.append("mango")    #add at last position
print(list)
list.remove("banana")
print(list)

"""
print(list.sort())           #Ascending order 
print(list)
list.sort(reverse = True)    #Descending Order
print(list)
list.reverse()               #Reverse
print(list)"""


#TUPPLE---
"""tup = (1,2,3,4,3,2,5,1)
print(tup)
print(type(tup))"""


#Way to modify tuple - first convert tuple into list and then maniplate it and reconvert it into tuple.
"""tup = (1,2,3,"Himanshu","Shriji",True)
temp = list(tup)
temp.append("Radhey")
temp.pop(3)
temp[2] = 1
tup = tuple(temp)
print(tup)"""

#We can concatenate two tuples easily. 

#TUPPLE METHODS---
"""tupp = (1, 2, 3, 1)
print(tupp.count(1))
print(tupp.index(3))"""


#WAP to ask the user to enter the name of their three movies and store them into a list--
"""movie = []
mov1 = input("Enter your 1fav movie name : ")
mov2 = input("Enter your 2fav movie name : ")
mov3 = input("Enter your 3fav movie name : ")
 
movie.append(mov1) 
movie.append(mov2) 
movie.append(mov3) 

print(movie)"""


#WAP to check if a list contains a palindrome of elements.
"""list = [1,2,3,2,1]
cpylst = list.copy()
cpylst.reverse()

if(cpylst == list):
    print("palendrome")
else:
    print("Not palendrome")    """


#WAP to count the number of  student with grade "A" in the following tuple---
"""
tup = ("C","D","A","D","A","B","E")

counter = tup.count("A")

print(counter)  """


