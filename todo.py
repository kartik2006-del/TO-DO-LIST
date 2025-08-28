import argparse
import json
import os

tasks = []

def main():
    parser = argparse.ArgumentParser(description='To-Do-List')
    parser.add_argument("--task", action='append', help='add one or more task')
    parser.add_argument("--list", action='store_true', help='show the list')
    parser.add_argument("--remove", action='store_true', help='remove task (give index)')
    parser.add_argument('--done', action='store_true', help='mark as done (give index)')
    parser.add_argument('--save_it', action='store_true', help='save the task in file')

    args = parser.parse_args()

    if os.path.exists("tasks.json"):
        with open("tasks.json") as f:
            try:
                tasks.extend(json.load(f))
            except Exception:
                pass

    if args.task:
        for t in args.task:
            tasks.append(t)
            print(f'Your task added: {t}')

    if args.list:
        if tasks:
            print('Your list:')
            for i, t in enumerate(tasks, start=1):
                print(f'{i}: {t}')
        else:
            print('No tasks available')

    if args.remove:
        if tasks:
            try:
                i = int(input('Write the index of task which you want to remove: '))
                if 0 < i <= len(tasks):
                    x = tasks.pop(i-1)
                    print(f'Your task: {x} removed successfully!')
                else:
                    print('Invalid index')
            except Exception:
                print('Invalid input')
        else:
            print('No tasks to remove')

    if args.done:
        if tasks:
            try:
                i = int(input('Enter task index to mark as done: '))
                if 0 < i <= len(tasks):
                    tasks[i-1] = "done! " + tasks[i-1]
                    print(f"Task {i} marked as done!")
                else:
                    print("Invalid index")
            except Exception:
                print('Invalid input')
        else:
            print('No tasks to mark as done')

    if args.save_it or args.task or args.remove or args.done:
        with open("tasks.json", "w") as f:
            json.dump(tasks, f, indent=2)

if __name__ == "__main__":
    main()