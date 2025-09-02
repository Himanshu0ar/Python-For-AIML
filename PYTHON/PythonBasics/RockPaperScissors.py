import random

game_images =  [rock,paper,sissors]

inp = input("Enter 0 for Rock , 1 for Paper , 2 for Scissors :")
random_int = random.randint(0,2)

if random_int == 0:
    print("Computer rise Rock")
elif random_int == 1:
    print("Computer rise Paper")
else:
    print("Computer rise Scissors")

if inp == 0 and random_int == 0 or inp == 1 and random_int == 1 or inp == 2 and random_int == 2 :
    print("You chose the same , Not decided") 
elif inp == 0 and random_int == 1 or inp == 1 and random_int == 2 or inp == 2 and random_int == 0 :
    print("You Win") 
else:
    print("You loose") 
