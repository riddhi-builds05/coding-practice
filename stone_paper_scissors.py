import random
user_input = input("Enter your choice{s-stone,p-paper,c-scissor}:")
computer = random.choice([1,0,-1])
dict_user = {
    "s" : 1,
    "p" : -1,
    "c" : 0
}
if user_input not in dict_user:
    print("Invalid choice")
else:    
    user = dict_user[user_input]
    reverse = {1 : "stone", -1 : "paper", 0 : "scissor"}
    print(f"Your choice = {reverse[user]}")
    print(f"Computer choice = {reverse[computer]}")
    if(user ==  computer):
        print("Its a Draw")
    else:                
        if(user == -1 and computer == 0):
            print("Computer win")
        elif(user == -1 and computer == 1):
            print("You win")
        elif(user == 1 and computer == 0):
            print("you win")
        elif(user == 1 and computer == -1):
            print("Computer win")
        elif(user == 0 and computer == 1):
            print("computer win")
        elif(user == 0 and computer == -1):
            print("you win")
        else:
            print("Something went wrong!")    

