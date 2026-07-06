import random

words = ["python", "computer", "keyboard", "internet", "school"]
word = random.choice(words)

blank = []
for x in word:
    blank.append("_")

tries = 6

print("Lets play Hangman!")

while tries > 0:
    print(" ".join(blank))

    g = input("Enter a letter: ")

    if g in word:
        print("nice you got it right")
        for i in range(len(word)):
            if word[i] == g:
                blank[i] = g
    else:
        tries = tries - 1
        print("wrong letter, tries left", tries)

    if "_" not in blank:
        print("you guessed the word!", word)
        break

if tries == 0:
    print("you lost, word was", word)