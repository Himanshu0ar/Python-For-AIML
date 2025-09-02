#modes:
"""r = read , w = write , a = append"""

#open file:
"""file = open('ex-filehandling1.txt' , 'r')"""

#read from file:
"""file = open('ex-filehandling1.txt' , 'r')
content = file.read()   #read entire data
print(content)
file.close()"""

"""file = open('ex-filehandling1.txt','r')
content = file.readline()     #read the first line
print(content)
file.close()"""

"""file = open('ex-filehandling1.txt','r')
content = file.readlines()     #list entire data
print(content)
file.close()"""

#write in file:
"""file = open('ex-filehandling2.txt','w')"""     #don't give error(make a new txt file)

"""file = open('ex-filehandling2.txt','w')
content = file.write("MERI RADHA")    #return the number of characters including space and print 'MERI RADHA' in ex-filehandling2.txt file
print(content)
file.close()"""

"""file = open('ex-filehandling2.txt','w')
file.write("MERI SHRIJI")    #rewrite'MERI SHRIJI' in ex-filehandling2.txt file
file.close()"""

#append in file:
"""file = open('ex-filehandling2.txt','a')
file.write("\nsab sakhiyan me radhaju pyari")   #join 'sab sakhiyan me radhaju pyari' in txt file
file.close()"""

#close the file w/o using close() --- using with
with open('ex-filehandling1.txt',) as file:
    content = file.read()
    print(content)
    

