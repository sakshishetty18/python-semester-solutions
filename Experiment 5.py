
from collections import Counter

# 1. Word Order
print("WORD ORDER")

n = int(input("Enter the number of words: "))

words = []
for i in range(n):
    word = input("Enter word: ")
    words.append(word)

word_count = Counter(words)

print("Number of distinct words:", len(word_count))
print("Word frequencies:", *word_count.values())


# 2. collections.Counter()
print("\nSHOE SHOP")

x = int(input("Enter number of shoes: "))

sizes = list(map(int, input("Enter shoe sizes separated by spaces: ").split()))
shoe_inventory = Counter(sizes)

customers = int(input("Enter number of customers: "))

total_earnings = 0

for i in range(customers):
    print("\nCustomer", i + 1)

    size, price = map(int, input("Enter requested shoe size and price: ").split())

    if shoe_inventory[size] > 0:
        total_earnings += price
        shoe_inventory[size] -= 1

print("\nTotal earnings:", total_earnings)