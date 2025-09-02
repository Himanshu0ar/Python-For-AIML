import time
hamaro_time = time.strftime('%H:%M:%S')
print(hamaro_time)
hamaro_hour = int(time.strftime('%H'))

if( 3 <= hamaro_hour < 12 ):
    print("Good Morning")
elif(12 <= hamaro_hour < 18):
    print("Good Afternoon")  
elif(18 <= hamaro_hour <= 19):
    print("Good Evening") 
else:
    print("Good Night")