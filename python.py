import sys

filename = "data.txt"
tasks = []
iscompleted = []
task_index = 1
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
except FileNotFoundError as e:
    print("Error", e)

if looping == True:
    if tasks:
        print(tasks)
        print(iscompleted)
        print(len(tasks))
        option = input("what do you want to do?options: add, edit, exit").strip()
        match option.strip().lower():
            case "add":
                new_task = input("what is your next task?").strip()
            case "edit":
                if task_index < len(tasks):
                    print(task_index + "/t" + tasks[task_index - 1])
                edit_task = input("wich task do you want to edit")
            case "exit"|"e":
                sys.exit(0)
    else:
        new_task = input("what is your first task?").strip()


if new_task:    
    tasks.append(new_task)
    iscompleted.append(False)

with open(filename, "w") as file:
    for task, completed in zip(tasks, iscompleted):
        file.write(f"{completed}\t{task}\n")

    