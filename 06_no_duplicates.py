already_guessed = []

secret = 7 
guesses_used = 0
guesses_allowed = 5 

guess = ""

while guess != secret:
    guess = int(input("Guess: "))

    # check that guess is not duplices 
    if guess in already_guessed:
        print(f"\033[91m [!] You've already guessed {guess}. You've *Still* used \033[0m"
              f"\033[90m [#] {guesses_used} / {guesses_allowed} guesses\033[0m")
        continue

    # if guess is not a duplicate, add it to the 'already guessed' list 
    else:
        already_guessed.append(guess)

    guesses_used += 1