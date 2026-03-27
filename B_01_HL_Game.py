import math, os, sys, time, random

# make text bold 
BOLD = '\033[1m'
END = '\033[0m'

 
print(f"{BOLD}     -SYSTEM STATUS-{END}")

for i in range(11):
    b = '█'*i + '░'*(10-i)
    print(f'\rProgress: [{b}] {i*10}%', end=''); time.sleep(0.1)





def clear():
    """Wipes the terminal screen clean."""
    # 'nt' is the internal name for Windows
    if os.name == 'nt':
        os.system('cls')
    # Otherwise, it's Mac or Linux
    else:
        os.system('clear')

clear()

print("Game unit HL")
# Check that users have entered a valid
# option based on a list


# Main Routine Starts Here 


# Intialise game varibles
mode = "REGULAR"
rounds_played = 0

Title = f'''

                        ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇
                      {BOLD}Welcome to high and lower {END}
                        ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆

'''

Title_dimed = f'''\033[90m

                        ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇ ⬇
                      {BOLD}Welcome to high and lower {END}
\033[90m                        ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆ ⬆{END}

'''

print(Title)


# Instuctions 


def yes_no(Qustion):

    """code for yes or no"""


    while True:

        responce = input(Qustion).lower()

        #check the yes or no 
        if responce == "yes" or responce == "y":
            return "yes"
            print(instructions)
        elif responce == "no" or responce == "n":
            return "no"
        else:
            print("please enter yes or no")

#------------------------------------------------------------


def instructions():
    """gives instructions"""

    print("""
=============================   
   **** Instructions ****         
-----------------------------
 To begin, you many choose
 the number of rounds and 
 either customise the game 
 parameters or go with the 
 default game ( the secret 
 number will be in-between 
 1 and 10)
-----------------------------
 Then choose how many rounds 
 you would like to play or 
 press <enter> for infinite 
 mode.         
-----------------------------
 You goal is to try and guess 
 the secret number without 
 running out of guesses or 
 you can just quite too. 
-----------------------------
 Good luck and have fun!      
=============================        
    """)



def int_check(question, low=None, high=None, exit_code=None):

    if low is None and high is None:
        error = "Please enter an integer more than 0"


    elif low is not None and high is None:
        error = (f"Please enter an integer that is"
                 f"more than / equal to {low}")

    else:
        error = (f"Please enter an integer that"
                 f"is between {low} and {high} (inclusive")

    while True:
        response = input(question).lower()

        if response == exit_code:
            return response

        try:
            response = int(response)

            if low is not None and response < low:
                print(error)

            elif high is not None and response > high:
                print(error)

            else:
                return response

        except ValueError:
            print(error)


#calulate the maxisum number of guesses
def calc_guesses(low, high):
    num_range= high - low + 1
    max_raw = math.log2(num_range)
    max_upped = math.ceil(max_raw)
    max_guesses = max_upped + 1
    return max_upped 


# Intialse game varibles 
mode = "regular"
rounds_played = 0
end_game = "no"
feedback = ""


game_history = []
all_scores = []
secret = []

want_instructions = yes_no(f"\033[100m [?] Do you want to see the instructions? {END} ")


if want_instructions == "yes":
    instructions()

clear_fountion = input(f"\n\033[90m [#] Pess enter to continue... \033[0m")

if clear_fountion == " ":
    print()
    
clear()

print(Title_dimed)

# Ask user for number of rounds / infinite mode 
num_rounds = int_check(f"\033[100m [?] How many rounds would you like? Push <enter> for infinite mode? {END} ", 
                       low=1, exit_code="")

# Game Loop starts here 

if num_rounds == "":
    mode = "Infinite"
    num_rounds = 5
default_params = yes_no("\n\033[100m [?] Do you want to use the default game parameters? ( numbers inbetween 0 - 10 ):\033[0m ")
if default_params == "yes":
    low_num = 0
    high_num = 10
else: 
    low_num = int_check(f"{BOLD} [?] low Number: {END}")
    high_num = int_check(f"{BOLD}  [?] High Number: {END}", low=low_num+1)

guesses_allowed = calc_guesses(low_num, high_num)

# Game Loop ends here
while rounds_played < num_rounds:
   
   if mode == "Infinite":
       rounds_heading = f"\n{BOLD} Round {rounds_played +1}{END} (Infinite Mode) \n"
   else:
       rounds_heading = f"\n{BOLD} Round {rounds_played + 1} of {num_rounds} {END}\n"


   print(rounds_heading)

    # rounds starts here 
    #Set guesses used to zero at the start of each round 
   guesses_used = 0
   already_guessed = []

    # chosse a "secret"
   secret = random.randint(low_num, high_num)
    
   print(f"\033[90m 298842778420{secret}{END}") # don't remove after testing

   guess = ""
   while guess != secret and guesses_used < guesses_allowed:
    # ask the user to guess the number
        guess = int_check("Guess:", low_num, high_num, exit_code= "xxx")
        # check that they don't want quit
        if guess == "xxx":
            # set end_game to use so that outer loop can be broken
            end_game = "yes"
            break


        if guess in already_guessed:
            print(f"You've already guessed {guess}. You've *still* used "
            f"{guesses_used} / {guesses_allowed} guesses")
            continue

        else:
            already_guessed.append(guess)

            if guess < secret and guesses_used < guesses_allowed:
                feedback = (f"Too low, please try a high number"
                        f"You've used {guesses_used} / {guesses_allowed} guesses")

            else:
                already_guessed.append(guess)

            guesses_used += 1

            if guess < secret and guesses_used < guesses_allowed:
                feedback = (f"Too low,please try a lower number."
                            f"You've used {guesses_used} / {guesses_allowed} guesses")
            elif guess > secret and guesses_used < guesses_allowed:
                feedback= (f"Too high, please try a lower number. "
                        f"You've used {guesses_used} / {guesses_allowed} guesses")

            elif guess == secret:

                if guesses_used == 1:
                    feedback = " LUCKY YOU! You got in on the first guess"
                elif guesses_used == guesses_allowed:
                    feedback = f"Phew! You got it in {guesses_used} guesses."
                else:
                    feedback = f" Well done! You guessed the secret number in {guesses_used} guesses"

            else:
                feedback = "Sorry - You have no more guesses left. You lose this round!"

            print(feedback)

            if guesses_used == guesses_allowed - 1:
                print("\n CAREFUL! - You have one guess left!")

    
            print()
        
   if end_game == "yes":
        break

   rounds_played += 1

   all_scores.append(guesses_used)

        # if user are in infinite mode, incrwase number of rounds.
   if mode == "Infinite":
        num_rounds += 1

   history_item = (f"Round: {rounds_played} - {feedback} "
                    
                    f"| Secret Number was - {secret}")
   game_history.append(history_item)

if rounds_played > 0:

    # game history / statistic
    all_scores.sort()
    best_score = all_scores[0]
    worst_score = all_scores[-1]
    average_score = sum(all_scores) / len(all_scores)


    #output game statistic
    print("----GAME STATISTICS----")
    print(f" Best: {best_score} | Worst: {worst_score} | Average: {average_score:.2f}")
    print()

    see_history = yes_no("\nDo you want to see your game history?")
    if see_history == "yes":
        for item in game_history:
            print(item)

    print()
    print("[!] Thanks for playing [!]")

else:
    print()
    print("Chickened out ( You didn't play any rounds! )")





# Game loop ends here sdewjruewoipurower29-84395832opri kewop

# Game History / Statistics area 