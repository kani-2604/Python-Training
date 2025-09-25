import random
print("Welcome to the number game!")
select_number=random.randint(1,10)
res={"win":"you have won the game!",
     "loss":"you lost the game!",
     "high":"your input is high",
     "low":"your input is low"}
for attempts in range(1,4):
    guess=int(input("Enter the guess value:"))
    if select_number==guess:
        print(res["win"])
    elif select_number<guess:
        print(res["high"])
    elif select_number>guess:
        print(res["low"])
    else:
        print(res["loss"])
    