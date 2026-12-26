#gun water snake
import random

def game_logic(user,computer):
    if user==computer:
        return None
    #snake and water
    if(user=='s' and computer=='w'):
        return True
    if(user=='w' and computer=='s'):
        return False
    #water and gun
    if(user=='w' and computer=='g'):
        return True
    if(user=='g' and computer=='w'):
        return False
    #Snake and Gun
    if(user=='g' and computer=='s'):
        return True
    if(user=='s' and computer=='g'):
        return False


rand_no = random.randint(1,3)
print("Snake - s, Water - w ,Gun - g")
user=input("Your Turn :")
computer = rand_no
if(rand_no==1):
    computer='s'
elif(rand_no==2):
    computer='w'
else:
    computer='g'


print("Users Choice :",user)
print("Computers Choice :",computer)

result=game_logic(user,computer)

if result is None:
    print("Draw")
elif(result):
    print("Win")
else:
    print("Fail")