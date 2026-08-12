# data_processing.py


# This function calculates the average of grades stored in a tuple.
def get_average_grade(grades_tuple):

    try:
        total = sum(grades_tuple)

        average = total / len(grades_tuple)

        return average

    except ZeroDivisionError:
        print("Warning: There are no grades available.")
        return None


# Dictionary containing course names and tuples of grades
course_grades = {
    "Math": (90, 85, 88, 92),
    "Science": (78, 82, 85, 80),
    "History": (95, 91, 89),
    "Art": ()
}


# Process each course
for course, grades in course_grades.items():

    average = get_average_grade(grades)

    if average is not None:
        print(f"The average grade for {course} is {average:.1f}")
    else:
        print(f"The average grade for {course} could not be calculated.")
        