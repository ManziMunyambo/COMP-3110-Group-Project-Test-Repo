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
        tasks[index]["complete!"] = True 
        return tasks[index]
    else:
        return None

def remove_task(tasks: list[dict[str, object]], index: int) -> dict[str, object]: #remove a task from the to do list
    if is_valid_index(tasks, index):
        return tasks.pop(index)
    else:
        return None

def list_tasks(tasks: list[dict[str, object]], include_completed: bool) -> list[dict[str, object]]:  #list all of the tasks, including completed ones
    if include_completed:
        return [dict(task) for task in tasks]
    return [dict(task) for task in tasks if not task["completed"]]

if __name__ == "__main__":
    tasks = create_todo_list()
    add_task(tasks, "Write bug-fixing commits")
    add_task(tasks, "Review pull requests")

    complete_task(tasks, 0)
    print("\nAfter completing task 0:\n", list_tasks(tasks))

    remove = remove(task(tasks, 1))
    print("\nRemoved: ", removed)
    print("\nRemaining tasks:\n", list_tasks(tasks))