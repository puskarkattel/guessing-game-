
 import random
Guess=5
def Show():
    print("Welcome to Guessing game\n You will have only 5 chance to guess \n I will draw one number 1-50 If you guesse correctly You will win||||| ")
def game(num,guess=1):
    if Guess<guess:
        print(f"Game overrrrrrr|||||\n Correct Number was {num} ")
        return
    attempt= input(f"attempt {guess} /{Guess}\n Enter your Guess: ")
    try:
        attempt= int(attempt)
    except ValueError:
        print("Enter valid number !!!")
        return game(num,guess)
    if attempt <1 or attempt >50:
        print("Please Enter number 1-50 Only!!!")   
        return game(num,guess)
    check= lambda x,y: ("CORRECT!!!" if x == y else ("LOW" if x > y else "High"))
    result= check(num,attempt)
    if result== "CORRECT!!!":
        print(f"Congratulation!!!! YOU won\n YOU guessed in {guess}th Time ")
        return
    if result== "LOW":
        print("\n Guessed TOO LOW YOU UNLUCKY PERSON!!!!!")
    else:
        print("TOO HIGH DUMBO GUSSES LOWER NUMBER ")
    game(num,guess+1)
Show()
rand_num= random.randint(1,50)
game(rand_num)

