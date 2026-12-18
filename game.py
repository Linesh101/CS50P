import random

while True:
    try:
        inp=int(input("Input a positive number: "))
    except ValueError:
        print("Enter a valid positive number: ")
        continue
    if (inp>0):
        break


rand=random.randint(1,inp)

while True:
    try:
        guess=int(input("Guess:"))
    except ValueError:
        print("Enter a valid guess")
        continue
    if (guess<=0):
        continue

    if (guess<rand):
        print("Too small!")
    elif (guess<rand):
        print("Too large!!")
    else:
        print("Just right!")
        break