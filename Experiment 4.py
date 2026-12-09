
# Experiment 4: The Minion Game

def minion_game(string):
    kevin_score = 0
    stuart_score = 0

    vowels = "AEIOU"
    length = len(string)

    for i in range(length):
        if string[i] in vowels:
            kevin_score += length - i
        else:
            stuart_score += length - i

    if kevin_score > stuart_score:
        print("Kevin", kevin_score)
    elif stuart_score > kevin_score:
        print("Stuart", stuart_score)
    else:
        print("Draw")


print("THE MINION GAME")
text = input("Enter a string in uppercase: ")

minion_game(text)
