def greet_student(name):
    return "Hello, " + name


def analyze_scores(scores):
    subjects = len(scores)
    average = sum(scores) / subjects
    return subjects, average


def evaluate_result(average):
    if average >= 50:
        return "Pass"
    else:
        return "Fail"


def main():
    name = "Alice"
    scores = [70, 60, 65]

    greeting = greet_student(name)
    subjects, average = analyze_scores(scores)
    result = evaluate_result(average)

    print(greeting)
    print("Subjects:", subjects)
    print("Average Score:", average)
    print("Result:", result)


main()
