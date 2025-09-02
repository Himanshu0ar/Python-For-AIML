def calculateGmean(a , b):
    mean = a*b/a+b
    print(mean)

def isGreater(a , b):
    if(a>b):
        print(a, "is greater than", b)    
    else:
        print(b, "is greater than", a)     

a = 8
b = 9
isGreater(a,b)
calculateGmean(a,b)

c = 6
d = 7
isGreater(c,d)
calculateGmean(c,d)