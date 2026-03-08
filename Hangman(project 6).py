word = "Nishi"
chances = 5
GuessAdd = []
done = False

while not done and chances > 0:
    # Step 1: Show current word progress
    for letter in word:
        if letter.lower() in GuessAdd:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()  # new line

    # Step 2: Take input
    MyGuess = input(f"Your chances: {chances}, guess a letter: ").lower()

    # Prevent repeating guesses
    if MyGuess in GuessAdd:
        print("You already guessed that letter.")
        continue

    GuessAdd.append(MyGuess)

    # Step 3: Wrong guess reduces chances
    if MyGuess not in word.lower():
        chances -= 1

    # Step 4: Check win condition
    done = True
    for letter in word:
        if letter.lower() not in GuessAdd:
            done = False
            break

# After loop ends
if done:
    print(f"🎉 You won! The word is {word}")
else:
    print(f"❌ You lost! The word was {word}")
