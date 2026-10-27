students = [
    [201, "Amina", [78, 85, 90]],
    [202, "Rahim", [65, 70, 68]],
    [203, "Nadia", [92, 88, 95]],
    [204, "Hasan", [55, 60, 65]],
    [205, "Tania", [80, 80, 80]],
]


# Task 1: Calculate average
def calculate_average(marks):
    return sum(marks) / len(marks)


# Task 2: Classify performance
def classify_performance(average):
    if average >= 80:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 60:
        return "Satisfactory"
    else:
        return "Needs Improvement"


# Task 3: Display report
def display_report(students):
    for student in students:
        student_id = student[0]
        name = student[1]
        marks = student[2]

        avg = calculate_average(marks)
        status = classify_performance(avg)

        print(
            "ID:",
            student_id,
            "| Name:",
            name,
            "| Average:",
            round(avg, 2),
            "| Performance:",
            status,
        )


# Run the program
display_report(students)
