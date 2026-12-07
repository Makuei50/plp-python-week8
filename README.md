# Week 8 Final Project: Personal Mini-Toolkit

## What the toolkit does

The Personal Mini-Toolkit is a menu-driven Python program with three tools:

- **Python Quiz Game:** asks three Python questions, checks answers, and displays a score.
- **To-Do List:** lets the user add, view, and remove tasks while the program is running.
- **Simple Calculator:** performs addition, subtraction, multiplication, and division, with checks for invalid input and division by zero.

The main menu keeps running until the user chooses Quit. Invalid menu choices are handled with a friendly message.

## Project files

- `toolkit_plan.txt`: the project plan, tool descriptions, concepts, and exact menu text.
- `toolkit.py`: the complete menu-driven toolkit and its three tools.
- `screenshots/`: folder for screenshots captured while running the program.

## How to run

1. Make sure Python 3 is installed.
2. Open a terminal in the folder containing `toolkit.py`.
3. Run:

```bash
python toolkit.py
```

Choose an option from the menu and follow the instructions. Choose 4 to quit.

## Project reflection

The part that required the most care was making the menu return after each tool while still allowing the user to quit. The to-do list needed careful handling because task numbers shown to the user start at 1, while Python list indexes start at 0. I used input checks so invalid menu choices and invalid calculator numbers do not crash the program. I also added a check to prevent division by zero. Building the quiz helped me practise storing questions and answers in a list and looping through them. With one more week, I would add the ability to save the to-do list to a file so tasks remain available after the program closes.

## Screenshots to add

Add your own screenshots to the `screenshots/` folder:
- Main menu handling an invalid choice.
- Quiz game showing questions and the final score.
- To-do list showing tasks being added, viewed, and removed.
- Calculator showing a calculation result.

Capture the screenshots while running the program on your computer.
