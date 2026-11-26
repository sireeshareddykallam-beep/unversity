
# University Scholarship Allocation System

MIN_AGGREGATE = 75
MIN_SUBJECT_MARK = 60
MIN_ATTENDANCE = 75
MAX_INCOME = 250000


def check_eligibility(student):
    return (
        student["aggregate"] >= MIN_AGGREGATE
        and min(student["subjects"]) >= MIN_SUBJECT_MARK
        and student["attendance"] >= MIN_ATTENDANCE
        and student["income"] <= MAX_INCOME
    )


def calculate_rank(student):
    return (
        -student["aggregate"],
        -min(student["subjects"]),
        -student["attendance"],
        student["income"],
        student["id"]
    )


def main():
    students = []

    n = int(input("Enter number of students: "))

    for i in range(n):
        print("\nEnter details for Student", i + 1)

        student_id = input("Application ID: ")
        name = input("Student Name: ")
        aggregate = float(input("Aggregate Marks (%): "))

        subjects = list(map(
            float,
            input("Enter subject marks separated by spaces: ").split()
        ))

        attendance = float(input("Attendance (%): "))
        income = float(input("Annual Family Income: "))

        if (not subjects
                or not 0 <= aggregate <= 100
                or any(not 0 <= mark <= 100 for mark in subjects)
                or not 0 <= attendance <= 100
                or income < 0):
            print("Invalid details. Please enter valid values.")
            return

        student = {
            "id": student_id,
            "name": name,
            "aggregate": aggregate,
            "subjects": subjects,
            "attendance": attendance,
            "income": income
        }

        students.append(student)

    eligible = []
    rejected = []

    for student in students:
        if check_eligibility(student):
            eligible.append(student)
        else:
            rejected.append(student)

    # Rank eligible students using tie-breaking rules
    eligible.sort(key=calculate_rank)

    print("\n===== SCHOLARSHIP RESULTS =====")

    print("\nEligible Students:")

    if eligible:
        for rank, student in enumerate(eligible, start=1):
            print(
                rank,
                student["name"],
                "- Aggregate:", student["aggregate"],
                "- Attendance:", student["attendance"],
                "- Income:", student["income"]
            )
    else:
        print("No eligible students found.")

    print("\nNot Eligible Students:")

    for student in rejected:
        print(student["name"], "- Does not meet all criteria")


if __name__ == "__main__":
    main()
