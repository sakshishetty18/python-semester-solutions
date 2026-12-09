# Question 1: Athlete Sort

print("QUESTION 1: ATHLETE SORT")

n, m = map(int, input("Enter number of athletes and attributes: ").split())

athletes = []

for i in range(n):
    athletes.append(list(map(int, input("Enter athlete details: ").split())))

k = int(input("Enter sorting attribute index: "))

athletes.sort(key=lambda x: x[k])

print("Sorted athlete details:")

for athlete in athletes:
    print(*athlete)


# Question 2: ginortS

print("\nQUESTION 2: GINORTS")

s = input("Enter a string: ")

result = sorted(s, key=lambda x: (
    x.isdigit() and int(x) % 2 == 0,
    x.isdigit(),
    x.isupper(),
    x.islower(),
    x
))

print("Sorted string:")
print(''.join(result))
