#!/usr/bin/python3
def calculate_average(scores):
    """Return the average of all scores."""
    total = 0

    for i in range(len(scores) - 1):
        total += scores[i]

    average = total / len(scores)
    return average

student_scores = [80, 90, 70, 100]
result = calculate_average(student_scores)
print("Average:", result)
