# 1. First Non-Repeating Character

print("1. FIRST NON-REPEATING CHARACTER")

s = input()

found = False

for ch in s:
    if s.count(ch) == 1:
        print(ch)
        found = True
        break

if not found:
    print(-1)


# 2. Second Largest Distinct Number

print("\n2. SECOND LARGEST DISTINCT NUMBER")

n = int(input())
arr = list(map(int, input().split()))

unique = sorted(set(arr), reverse=True)

if len(unique) >= 2:
    print(unique[1])
else:
    print(-1)


# 3. Word Frequency Sort

print("\n3. WORD FREQUENCY SORT")

sentence = input()
words = sentence.split()

freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

result = sorted(freq.items(), key=lambda x: (-x[1], x[0]))

for word, count in result:
    print(word, count)


# 4. Maximum Consecutive Ones

print("\n4. MAXIMUM CONSECUTIVE ONES")

n = int(input())
arr = list(map(int, input().split()))

count = 0
maximum = 0

for num in arr:
    if num == 1:
        count += 1
        maximum = max(maximum, count)
    else:
        count = 0

print(maximum)
