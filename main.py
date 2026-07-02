import random
'''
1 for snake
-1 for water
0 for gun
'''

robo = random.choice([-1,0,1])
youch = input("Enter your choice (s,w,g): ")
option={"s":1,"w":-1,"g":0}
chose = {1: "Snake", -1: "Water", 0: "Gun"}

you = option[youch]

print(f"You chose {chose[you]}\nRobo chose {chose[robo]}")

if(robo==you):
    print("It's draw!!")
else:
        if(robo ==-1 and you == 1): 
            print("You win!")
        elif(robo ==-1 and you == 0):
            print("You Lose!")

        elif(robo == 1 and you == -1):
            print("You lose!")

        elif(robo ==1 and you == 0):
            print("You Win!")

        elif(robo ==0 and you == -1):
            print("You Win!")

        elif(robo == 0 and you == 1):
            print("You Lose!")

        else:
            print("Something went wrong!")
    