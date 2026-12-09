# 1. sWAP cASE

print("1. SWAP CASE")

text = input("Enter a string: ")
print("Result:", text.swapcase())


# 2. String Split and Join

print("\n2. STRING SPLIT AND JOIN")

text = input("Enter a sentence: ")
words = text.split()
result = "-".join(words)

print("Result:", result)


# 3. Mutations

print("\n3. STRING MUTATIONS")

text = input("Enter a string: ")
position = int(input("Enter position to change: "))
character = input("Enter replacement character: ")

result = text[:position] + character + text[position + 1:]

print("Modified string:", result)


# 4. Text Wrap

print("\n4. TEXT WRAP")

text = input("Enter a long string: ")
width = int(input("Enter wrapping width: "))

import textwrap

result = textwrap.fill(text, width)

print("Wrapped text:")
print(result)
