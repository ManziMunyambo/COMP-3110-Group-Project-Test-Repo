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

def edit_grade(courses: dict[str, float], course: str, new_grade: float) -> dict[str, float]: #edit the grade of a given course
    if new_grade < 0 or new_grade > 100:
        raise ValueError("\nError. Grade must be a valid percentage")

    target = course.strip().lower()
    matched_key = next((k for k in courses if k.lower() == target), None)
    if matched_key is None:
        raise KeyError(f"\nError. Course {course.strip()} was not found")

    courses[matched_key] = float(new_grade)
    return courses

def average(courses: dict[str, int]) -> float: #find the average across all courses
    if not courses:
        return 0.0
    return sum(courses.values()) / len(courses)

def fill_gradebook(courses: dict[str,int]) -> None: #fill in the dict with user's courses and grades
    print(f"\nPlease enter your courses and the percentage grade. e.x. Math: 74%\nType 'done' as the course name to finish\n")
    while True:
        course = input("\nCourse name (enter \"done\" to finish): ").strip()
        if course.lower() == "done":
            break 

        init_grade = input("Grade (%): ")
        try:
            grade = int(init_grade)
            set_grade(courses, course, grade)
            print(f"\nSuccessfully saved {course}: {get_grade(courses, course)}%")
        except ValueError:
            print(f"Invalid input for grade. Please enter a number between 0 and 100")

def prompt_edit_grades(courses: dict[str, float]) -> None: #ask the user if they wanna edit their grades
    if not courses:
        print("\nNo entered courses in gradebook. Can't edit grades that don't exist ;)")
        return 

    choice = input("\nWanna edit any of your grades? (Y\"N) -> ").strip().lower()
    if choice != "y":
        return 

    while True:
        target = input("\nWhat course do you want to edit? (type \"done\" to stop) -> ")
        if target.strip().lower() == "done":
            break 

        init_grade = input(f"\nNew grade (%) for {target}: ").strip()
        try:
            new_grade = float(init_grade)
            edit_grade(courses, target, new_grade)
            print(f"\nUpdated {target} to {courses[target]}%")
        except (KeyError, ValueError):
            print("\nError. Invalid grade or course")

if __name__ == "__main__":
    courses = create_gradebook()
    fill_gradebook(courses)
    prompt_edit_grades(courses)
    print(f"\nAcross all of your courses, your average grade is {average(courses):.2f}%")


