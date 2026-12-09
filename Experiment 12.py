
# EXPERIMENT 12: AI FOR DEBUGGING & TEST DESIGN

import unittest


# ==========================================
# PROGRAM 1: DIVISION CALCULATOR
# ==========================================

# Intentionally Buggy Code

def buggy_divide(a, b):
    if b == 0:
        return 0
    return a / b


# Corrected Code

def divide(a, b):
    return a / b


# ==========================================
# PROGRAM 2: FIND LARGEST NUMBER
# ==========================================

# Intentionally Buggy Code

def buggy_largest(numbers):
    largest = 0

    for num in numbers:
        if num > largest:
            largest = num

    return largest


# Corrected Code

def find_largest(numbers):
    if not numbers:
        raise ValueError("List cannot be empty")

    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

    return largest


# ==========================================
# PROGRAM 3: COUNT VOWELS
# ==========================================

# Intentionally Buggy Code

def buggy_count_vowels(text):
    count = 0

    for ch in text:
        if ch in "aeiou":
            count += 1

    return count


# Corrected Code

def count_vowels(text):
    count = 0

    for ch in text.lower():
        if ch in "aeiou":
            count += 1

    return count


# ==========================================
# USER INPUT AND OUTPUT
# ==========================================

print("AI FOR DEBUGGING AND TEST DESIGN")

print("\nPROGRAM 1: DIVISION CALCULATOR")

a, b = map(float, input("Enter two numbers: ").split())

print("Buggy output:", buggy_divide(a, b))
print("Corrected output:", divide(a, b))


print("\nPROGRAM 2: FIND LARGEST NUMBER")

n = int(input("Enter number of elements: "))
numbers = list(map(int, input("Enter numbers: ").split()))

print("Buggy output:", buggy_largest(numbers))
print("Corrected output:", find_largest(numbers))


print("\nPROGRAM 3: COUNT VOWELS")

text = input("Enter a string: ")

print("Buggy output:", buggy_count_vowels(text))
print("Corrected output:", count_vowels(text))


# ==========================================
# UNIT TESTING AND EDGE CASES
# ==========================================

class TestDebugging(unittest.TestCase):

    # Division tests

    def test_division(self):
        self.assertEqual(divide(10, 2), 5)

    def test_negative_division(self):
        self.assertEqual(divide(-10, 2), -5)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    # Largest number tests

    def test_largest_positive(self):
        self.assertEqual(find_largest([2, 5, 8, 3]), 8)

    def test_largest_negative(self):
        self.assertEqual(find_largest([-8, -3, -12, -1]), -1)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            find_largest([])

    # Vowel counting tests

    def test_uppercase_vowels(self):
        self.assertEqual(count_vowels("ApplE"), 2)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("Python"), 1)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)


# ==========================================
# RUN ALL UNIT TESTS
# ==========================================

if __name__ == "__main__":

    print("\nRUNNING UNIT TESTS...")

    runner = unittest.TextTestRunner(verbosity=2)
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(
        TestDebugging
    )

    runner.run(suite)
