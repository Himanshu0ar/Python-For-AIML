#This pdf is shared by pragya mam.
"""a,b = map(eval,input().split())
sym = input()

match sym:
    case '+':
        print(a+b)
    case '-':
        print(a-b)
    case '*':
        print(a*b)
    case '/':
        print(a//b)"""

#Count vowel,consonants,integers.
"""strr = input()
cons = 0
vowel = 0
integer = 0
for c in strr:
    if(65<=ord(c)<=90 or 97<=ord(c)<=122):
        if (c == 'a' or c ==  'e' or c == 'i' or c  == 'o' or c == 'u'):
            vowel += 1
        else:
            cons += 1
    else:
        integer += 1
print(cons)
print(vowel)
print(integer)"""


#fibbonacci series.
"""n = int(input())
a,b = 0,1
lista = [0,1]
for i in range(n):
    fibo = a+b
    a = b
    b = fibo
    lista.append(fibo)
for j in lista:
    print(j,end=' ')"""

#Indentifying prime number:
"""n = int(input())
if(n<2):
    print("False")
else:
    for i in range(2, int(n ** 0.5)+1):
        if(n % i == 0):
            print("False")    
            break
    else:
        print("True")"""
        

#Palendrom.
"""no = int(input())
rev = 0
temp  = no
while(no != 0):
    last = no % 10
    rev = rev*10 + last
    no = no//10
if(temp == rev):
    print("True")
else:
    print("False")
    
    OR
    
num = input()
temp = num

rev = num[-1::-1]
if(rev == temp):
    print("Palendrom")
else:
    print("Not palendrom")"""


#Find scalll trinngle, isoscccc, eqqqqq trinnglr.
"""a = int(input())
b = int(input())
c = int(input())
if(a==b and b==c and c==a):
    print("eqqqq")
elif(a!=b and b!=c and  a!=c):
    print("scallll")
else:
    print("isoooo")"""


#1-A,2-B,3-C,--------,26-Z,27-a,28-b,52-z.
"""num = list(map(int,input().split()))
mssg = ""
for i in num:
    if(1<=i<=26):
        mssg += chr(ord('A') + i -1)
    elif(26<=i<=52):
        mssg += chr(ord('a') + i -27)
print(mssg)
"""

#Leap year or not.
"""year =  int(input())

if(year % 4 == 0  and year % 100 != 0):
    print("LY")
elif(year % 400 == 0):
    print("LY")
else:
    print("NLY")"""


#loss/profit percentage.
"""cp = int(input())
sp = int(input())
if(sp>cp):
    prof_loss = sp-cp
    print("Profit")
elif(cp>sp):
    prof_loss = cp-sp
    print("Loss")
else:
    print("No Profit No Loss")
per = (prof_loss/cp)*100
print("%.2f"%per,end = '')
print("%")"""


#cage according animals.
"""cage = int(input())
animal = int(input())
fit = (cage > animal) or (cage % 2 != 0 and animal == cage+1):
print(fit)"""


#identify +,-,*,/,%
"""a,b,r = map(int,input().split())
if(r == a+b):
    print("+")
elif(r == a-b or r== b-a):
    print("-")
elif(r == a*b):
    print("*")
elif(r == a//b):
    print("/")
"""


#Abhi rah gya hai
"""s1 = input()
s2 = input()
count = 0
if(len(s1) != len(s2)):
    print("False")
else:
    for i in range(len(s1)):
        for j in range(len(s2)):
            if s1[i] == s2[j]:
                count += 1

    if(count == len(s1)):
        print("True")
    else:
        print("False") """     


#Prime numbers
"""def check_prime(n):
    if n < 2:
        return False
    else:
        for i in range(2,n):
            if (n % i == 0):
                return False
            
        return True
n = int(input())
if check_prime(n):
    print("prime")
else:
    print("Not")"""


#print diamond with star.
"""
*
***
*****
***
*
"""
"""no = int(input())
for i in range(1,no+1,2):
    print("*"*i)

for j in range(no-2,0,-2):
    print("*"*j)
"""

"""lista = list(map(int,input().split()))
for a in lista:
    if(0<=a<=26):
        print(chr(a+64),end='')
    elif(27<=a<=52):
        print(chr(a+70),end='')"""


#string.
#count the repetation of substring in string.
"""def finding(inp, sub):
    start = 0
    count = 0
    while True:
        start = inp.find(sub, start)
        if start == -1:
            break
        count += 1
        start += 1
    return count
     
inp, sub = map(str,input().split())
print(finding(inp, sub)) """
#OR
"""str,sub = map(str,input().split())
count = 0
for i in range(len(str)-len(sub)+1):
    if str[i:i+len(sub)] == sub:
        count += 1
print(count)"""

#check two given string have same char and same frequency.
"""def check_string(str1,str2):
    count = [0]*256
    if len(str1) != len(str2):
        return False
    for i in str1:
        count[ord(i)] += 1

    for j in str2:
        count[ord(j)] -= 1

    if count[ord(i)] != 0:
        return False
    else:
        return True

inp1, inp2 = map(str,input().split())
print(check_string(inp1,inp2))"""


#check string has all alphabet or not
"""str = input()
st = set()
for i in str:
    if i == " ":
        continue
    elif 65<=ord(i)<=90 or 97<=ord(i)<=122:
        st.add(i)
if len(st) == 26:
    print("True")
else:
    print("False")"""


"""def find_longSubstring(str,n):
    st = set()
    count = 0
    for i in str:
        st.add(i) 
        count += 1

    if len(st) == n:
        return count    

str,n = map(eval,input().split())
print(find_longSubstring(str,n)) """


#Radha Rani Barsane Wali ----> Wali Barsane Rani Radha
"""str = input()
words = list(str.split(" "))
for i in range(len(words)-1,-1,-1):
    print(words[i],end = ' ')"""


