def create_gradebook() -> dict[str, int]: #initialize the gradebook
    return {}

def set_grade(courses: dict[str, int], course: str, grade: int) -> dict[str, int]: #set the grade for a given course
    valid_course = course.strip()

    #invalid course
    if not valid_course:
        raise ValueError("\nError. Course cannot be empty")
    
    #invalid grade
    if grade < 0 or grade > 100:
        raise ValueError("\nError. Grade must be a valid percentage")

    courses[valid_course] = int(grade)
    return courses

def get_grade(courses: dict[str, int], course: str) -> int: #get the grade of a given course
    valid_course  = course.strip()
    if valid_course not in courses:
        raise KeyError(f"\nError. Course \"{valid_course}\" is not in courses")
    return courses[valid_course]

def average(courses: dict[str, int]) -> float: #find the average across all courses
    if not courses:
        return 0.0
    return sum(courses.values()) / len(courses)

def fill_gradebook(courses: dict[str,int]) -> None: #fill in the dict with user's courses and grades
    print(f"\nPlease enter your courses and the percentage grade. e.x. Math: 74%\nType 'done' as the course name to finish\n")
    while True:
        course = input("\nCourse name: ").strip()
        if course.lower() == "done":
            break 

        init_grade = input("Grade (%): ")
        try:
            grade = int(init_grade)
            set_grade(courses, course, grade)
            print(f"\nSuccessfully saved {course}: {get_grade(courses, course)}%")
        except ValueError as exc:
            print(f"Invalid input for grade: {exc}")


if __name__ == "__main__":
    courses = create_gradebook()
    fill_gradebook(courses)
    print(f"\nAcross all of your courses, your average grade is {average(courses):.2f}%")


