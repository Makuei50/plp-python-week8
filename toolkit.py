# Personal Mini-Toolkit: a quiz game, to-do list, and simple calculator.


# Tool 1: Ask Python questions and display the user's final score.
def quiz_game():
    """Run a short Python knowledge quiz."""
    questions = [
        ["What keyword starts a loop that repeats over a sequence?", "for"],
        ["What index is the first item in a Python list?", "0"],
        ["What function reads input from the user?", "input"],
    ]

    score = 0
    print("\n--- Python Quiz Game ---")

    for item in questions:
        answer = input(f"{item[0]} ").strip().lower()
        if answer == item[1]:
            print("Correct!")
            score += 1
        else:
            print(f"Not quite. The correct answer is {item[1]}.")

    print(f"You scored {score} out of {len(questions)}.")


# Tool 2: Add, view, and remove tasks from a list that changes while running.
def todo_list(tasks):
    """Manage a personal to-do list."""
    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            task = input("Enter a task: ").strip()
            if task:
                tasks.append(task)
                print(f"Added: {task}")
            else:
                print("A task cannot be empty.")
        elif choice == "2":
            if not tasks:
                print("Your to-do list is empty.")
            else:
                print("Your tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")
        elif choice == "3":
            if not tasks:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")
                try:
                    task_number = int(input("Enter the task number to remove: "))
                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Removed: {removed}")
                    else:
                        print("That task number is not on the list.")
                except ValueError:
                    print("Please enter a whole number.")
        elif choice == "4":
            print("Returning to the main menu.")
            break
        else:
            print("That option is not available. Please choose 1, 2, 3, or 4.")


# Tool 3: Perform basic arithmetic and handle invalid input safely.
def simple_calculator():
    """Calculate the result of a basic arithmetic operation."""
    print("\n--- Simple Calculator ---")
    try:
        first_number = float(input("Enter the first number: "))
        operator = input("Choose an operation (+, -, *, /): ").strip()
        second_number = float(input("Enter the second number: "))

        if operator == "+":
            result = first_number + second_number
        elif operator == "-":
            result = first_number - second_number
        elif operator == "*":
            result = first_number * second_number
        elif operator == "/":
            if second_number == 0:
                print("You cannot divide by zero.")
                return
            result = first_number / second_number
        else:
            print("That operation is not supported.")
            return

        print(f"Result: {result:g}")
    except ValueError:
        print("Please enter valid numbers.")


# Main menu: keep showing the tools until the user chooses to quit.
def main():
    """Start the toolkit and route menu choices to the correct tool."""
    tasks = []
    print("Welcome to your Personal Mini-Toolkit!")

    while True:
        print("\n===== MAIN MENU =====")
        print("1. Python Quiz Game")
        print("2. To-Do List")
        print("3. Simple Calculator")
        print("4. Quit")
        choice = input("Choose a tool (1-4): ").strip()

        if choice == "1":
            quiz_game()
        elif choice == "2":
            todo_list(tasks)
        elif choice == "3":
            simple_calculator()
        elif choice == "4":
            print("Thank you for using your Personal Mini-Toolkit. Goodbye!")
            break
        else:
            print(f"'{choice}' is not a valid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
