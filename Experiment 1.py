
# Experiment 1: If-Else, Loops and List Comprehensions

# 1. Py If-Else

n = int(input("Enter a number: "))

if n % 2 != 0:
    print("Weird")
elif 2 <= n <= 5:
    print("Not Weird")
elif 6 <= n <= 20:
    print("Weird")
else:
    print("Not Weird")


# 2. Loops

n = int(input("\nEnter a number for loops: "))

for i in range(n):
    print(i ** 2)


# 3. List Comprehensions

print("\nEnter the dimensions and limit:")

x = int(input("Enter X: "))
y = int(input("Enter Y: "))
z = int(input("Enter Z: "))
n = int(input("Enter N: "))

coordinates = [[i, j, k]
               for i in range(x + 1)
               for j in range(y + 1)
               for k in range(z + 1)
               if i + j + k != n]

print("Coordinates:")
print(coordinates)

# Practising Git diff command