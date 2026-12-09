
# EXPERIMENT 11: AI-ASSISTED CODING
# HackerRank Problem: Find the Runner-Up Score!

print("AI-ASSISTED CODING")
print("FIND THE RUNNER-UP SCORE")

n = int(input("Enter number of students: "))
scores = list(map(int, input("Enter scores: ").split()))


# METHOD 1: UNAIDED STUDENT SOLUTION

def unaided_solution(scores):
    unique = []

    for x in scores:
        if x not in unique:
            unique.append(x)

    unique.sort()

    if len(unique) < 2:
        return -1

    return unique[-2]


# METHOD 2: AI-GENERATED FIRST DRAFT

def ai_solution(scores):
    unique_scores = sorted(set(scores))

    if len(unique_scores) < 2:
        return -1

    return unique_scores[-2]


# METHOD 3: AI EXPLANATION AND REFACTORED SOLUTION

def refactored_solution(scores):
    largest = float('-inf')
    second_largest = float('-inf')

    for x in scores:
        if x > largest:
            second_largest = largest
            largest = x
        elif largest > x > second_largest:
            second_largest = x

    if second_largest == float('-inf'):
        return -1

    return second_largest


# DISPLAY ALL THREE RESULTS

print("\nMETHOD 1: UNAIDED SOLUTION")
print("Runner-up score:", unaided_solution(scores))

print("\nMETHOD 2: AI-GENERATED SOLUTION")
print("Runner-up score:", ai_solution(scores))

print("\nMETHOD 3: AI-REFACTORED SOLUTION")
print("Runner-up score:", refactored_solution(scores))
