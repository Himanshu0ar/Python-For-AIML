#set does not contain duplicate values. ex:
"""s = {1,2,2,2,4,4,5}
print(s)"""  #output = {1,2,4,5}

#set can contain any data type.
#set does not maintain order.
"""info = {"Himanshu","Shriji",12,34,12,12,True}
print(info)""" #Output = {True,34,"Himanshu",Shriji",12}

"""set1 = {}
print(type(set1))"""   #Output = dict

"""set2 = set()
print(type(set2))"""   #Output = set


#SET METHODS----
"""s1 = {1,2,3,4}
s2 = {3,7,4,5,6}"""


"""print(s1.union(s2))    #1.UNION and Intersection
print(s1,s2)           #No change in s1 and  s2.
s1.update(s2)          #2.UPDATE
print(s1,s2)"""           #make change only in s1 and s2 remain same.


"""s1.intersection_update(s2) #there is no function like union_update.
print(s1)"""            #Output = {3,4}

"""s3 = s1.symmetric_difference(s2)
print(s3) """              #Print all  those values which are not same in s1 and s2.

"""print(s1.isdisjoint(s2))"""  #isdisjoint - returns True for items of one set are not present in another set and return False for another condition.

"""s3 = {2,3,4}
print(s1.issuperset(s2))   #Output = False
print(s1.issuperset(s3))   #Output = True
print(s3.issubset(s1))     #Output = True"""

"""s1.add("Radhey")    #add/remove(shows error for Undefined items)/discard(Not shows  errors) - add or remove some item to set.
print(s1)"""

#pop = pop a random value.  
#del - used to delete the whole set. ex-
"""ss1 = {1,2,5,4,6,7,9,2}
del ss1
print(ss1)""" #Output: NameError:ss1 is not defined