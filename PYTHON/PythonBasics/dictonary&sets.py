#DICTIONARY  -- ordered,mutable(changable) 

"""dict = {
    "name" : "Himanshu",
    "subject" : ["python","C","Java"],
    "topic" : ("dict","set"),
    "age" : 35,
    "is_adult" : True,
    12.99 : 13.00
}
print(type(dict))
print(dict["name"])
print(dict["subject"])

dict["name"] = "Dubey"
print(dict["name"])

#print(dict['topic2'])     #show keyerror as 'topic2' is not present in dict.
print(dict.get('topic2'))   #but it will not show any error.

for key in dict.keys():
    print(key)    #print keys.
    print(dict[key])  #print values.

print(dict.keys())
print(dict.values())"""


#NESTED DICTIONARY
"""student = {
    "name": "HAR HAR MAHADEV",
    "subject" : {
        "damaro path" : 98,
        "bhang ragad" : 99,
        "tandav" : 100
    },
    "remark" : "GOOD"
    }

print(student["name"])
print(student["subject"])
"""


#DICTIONARY METHODs
"""dic = {
    "name" : "Himanshu",
    "subject" : ["python","C","Java"],
    "topic" : ("dict","set"),
    "age" : 35,
    "is_adult" : True,
    12.99 : 13.00
}

print(dic.keys())                       #return all keys
print(dic.values())                     #return all values
print(dic.items())                      #return all(key,values) pairs
print(dic.get("name"))                  #return all keys acc. to values
(dic.update({"city" : "delhi"}))     #insert the specified items to the dictionary
print(dic)"""


"""ep1 = {111 : 98, 112 : 37, 113 : 78}
ep2 = {114 : 67, 115 : 58}
ep1.update(ep2)   #join ep1 and ep2 in memory of ep1
print(ep1)
ep2.clear()       #clear whole ep2
print(ep2)
ep1.pop(111)      #remove key-value pair from ep1
ep1.popitem()     #remove last item from ep1
print(ep1)"""


2. #keys() -> will return th list of all the keys
3. #values() -> will return the list of all the values of the dict
4. #items() -> will return the list of tuple of all the pairs

#SETS----
"""collection = {1,2,2,3,"Hello","World","World"}   #ignore repeted items(do not accept duplicate values).
print(collection)
print(len(collection))                           #length also ignore repeted vaalues.
"""


# HOW TO CREATE A EMPTY SET--
"""collected = set()              #empty set.
print(type(collected))"""


#SET METHODS--
"""sttr = set()      
sttr.add(1)
sttr.add(2)
sttr.add(2)          #do not repeated additions of elements.
sttr.add("Hello")
sttr.add((4,5,6))    #here we have add a tupple.but if we add list it show error.
sttr.remove(2)
sttr.clear()         #used to empty the set.
sttr.pop()           #remove the random value.
print(sttr)
"""

#SET UNION AND INTERSECTION---
"""set1 = {1,2,3}
set2 = {2,3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))"""


#LETS PRACTICE---

#store following word meanings in python dictionary--      
"""dict1 = { 
           "cat": "a small animal",
           "table" : ("a peice of furniture", "list of facts & figures")
        }
print(dict1)
"""

#WAP to accept marks of three sujects from the user and store them in dictionary.
#start with a empty dic. & add 1by1. 
"""marks = {}

phys = int(input("Enter your physics marks: "))
marks.update({"physics" : phys})

chem = int(input("Enter your chemistry marks: "))
marks.update({"chems" : chem})

math = int(input("Enter your maths marks: "))
marks.update({"maths" : math})

print(marks)
"""

 
a={1:"A",2:"B",3:"C"} 
print(a.get(5,4)) 
