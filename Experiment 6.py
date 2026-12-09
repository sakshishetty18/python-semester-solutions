
from collections import deque
from datetime import datetime

# Question 1: Piling Up!

print("QUESTION 1: PILING UP!")

t = int(input("Enter number of test cases: "))

for _ in range(t):
    n = int(input("Enter number of cubes: "))
    blocks = deque(map(int, input("Enter cube sizes: ").split()))

    last = float('inf')
    possible = True

    while blocks:
        if blocks[0] >= blocks[-1]:
            cube = blocks.popleft()
        else:
            cube = blocks.pop()

        if cube > last:
            possible = False
            break

        last = cube

    if possible:
        print("Yes")
    else:
        print("No")


# Question 2: Time Delta

print("\nQUESTION 2: TIME DELTA")

t = int(input("Enter number of test cases: "))

for _ in range(t):
    time1 = input("Enter first timestamp: ")
    time2 = input("Enter second timestamp: ")

    fmt = "%a %d %b %Y %H:%M:%S %z"

    date1 = datetime.strptime(time1, fmt)
    date2 = datetime.strptime(time2, fmt)

    difference = abs(int((date1 - date2).total_seconds()))

    print(difference)
