def create_todo_list() -> list[dict[str, object]]: #initialize the to do list
    return []

def is_valid_index(tasks: list[dict[str, object]], index: int) -> bool: #helper function that sees if a given index is valid
    if index < 0 or index >= len(tasks):
        raise IndexError("\nError. Task index is out of range")
        return False 
    return True

def add_task(tasks: list[dict[str, object]], title: str) -> dict[str, object]: #add a task onto the to do list
    valid_title = title.strip()
    if not valid_title:
        raise ValueError("\nError. Title of a task cannot be empty")
    task = {"title": valid_title, "completed":False}
    tasks.append(task)
    return task

def complete_task(tasks: list[dict[str, object]], index: int) -> dict[str, object]: #complete a task on the to do list
    if is_valid_index(tasks, index):
        tasks[index]["completed"] = True 
        return tasks[index]

def remove_task(tasks: list[dict[str, object]], index: int) -> dict[str, object]: #remove a task from the to do list
    if is_valid_index(tasks, index):
        return tasks.pop(index)
    else:
        return None

def list_tasks(tasks: list[dict[str, object]], include_completed: bool) -> list[dict[str, object]]:  #list all of the tasks, including completed ones
    if include_completed:
        return [dict(task) for task in tasks]
    return [dict(task) for task in tasks if not task["completed"]]

def set_priorities(tasks: list[dict[str, object]]) -> None: #user can designate priorities for things on their to do list
    for i, task in enumerate(tasks):
        while True:
            number = input(f"\nSet priority for '{task['title']}' (e.x. 1, 2, 3,...) -> ").strip()
            try:
                priority = int(number)
                if priority < 1:
                    print("\nError. Priority must be at least 1")
                    continue 
                task["priority"] = priority
                break
            except ValueError:
                print("\nError. Please enter a valid number")

def display_priorities(tasks: list[dict[str, object]]) -> None:
    print("\nTasks by priority:")
    ordered = sorted(tasks, key=lambda t: (t["priority"] is None, t["priority"] if t["priority"] is not None else 0))
    for task in ordered:
        status = "done" if task["completed"] else "pending"
        prio = f"#{task['priority']}" if task["priority"] is not None else "unset"
        print(f"\n[{prio} {task['title']} ({status})]")
        

if __name__ == "__main__":
    tasks = create_todo_list()
    add_task(tasks, "Write bug-fixing commits")
    add_task(tasks, "Review pull requests")

    complete_task(tasks, 0)
    print("\nAfter completing task 0:\n", list_tasks(tasks, True))

    remove = remove_task(tasks, 1)
    print("\nRemoved: ", remove)
    print("\nRemaining tasks:\n", list_tasks(tasks, True), "\n")

    set_priorities(tasks)
    display_priorities(tasks)