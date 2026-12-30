import sys

filename = "data.txt"
tasks = []
iscompleted = []
looping = True

try:
    with open(filename, "r") as file:
        for line in file:
            line = line.rstrip("\n")
            if "\t" not in line:
                continue

            status, task = line.split("\t", 1)
            iscompleted.append(status == "True")
            tasks.append(task)

except FileNotFoundError:
    pass

while looping:
    task_width = max([len("Task"), *(len(task) for task in tasks)])
    separator_width = 8 + task_width + 12

    print("=" * (separator_width + 2))
    print(f"{'Index':<8}{'Task':<{task_width}}  {'Completed':<10}")
    print("=" * (separator_width + 2))

    for task_index, task in enumerate(tasks):
        print(f"{task_index + 1:<8}{task:<{task_width}}  {iscompleted[task_index]}")

    print(f"\nTotal task count: {len(tasks)}")

    option = input(
        "\nOptions: complete, add, edit, delete, exit: "
    ).strip().lower()

    match option:
        case "complete":
            try:
                completed_task = int(input("Which task number? "))
                task_index = completed_task - 1

                if 0 <= task_index < len(tasks):
                    iscompleted[task_index] = not iscompleted[task_index]
                else:
                    print("That task number doesn't exist.")
            except ValueError:
                print("Enter a number.")

        case "add":
            new_task = input("What is your next task? ").strip()
            if new_task:
                tasks.append(new_task)
                iscompleted.append(False)

        case "edit":
            try:
                edit_task = int(input("Which task number do you want to edit? "))
                task_index = edit_task - 1

                if 0 <= task_index < len(tasks):
                    tasks[task_index] = input(
                        "What do you want to replace it with? "
                    ).strip()
                else:
                    print("That task number doesn't exist.")
            except ValueError:
                print("Enter a number.")

        case "delete":
            try:
                delete_task = int(input("Which task number do you want to delete? "))
                task_index = delete_task - 1

                if 0 <= task_index < len(tasks):
                    tasks.pop(task_index)
                    iscompleted.pop(task_index)
                else:
                    print("That task number doesn't exist.")
            except ValueError:
                print("Enter a number.")

        case "exit" | "e":
            with open(filename, "w") as file:
                for task, completed in zip(tasks, iscompleted):
                    file.write(f"{completed}\t{task}\n")
            sys.exit(0)

        case _:
            print("Unknown option.")
    print("\033[2J\033[H", end="", flush=True)
