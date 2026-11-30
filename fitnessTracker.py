# Fitness Tracker Program
# CS 361: Assignment 5, Milestone 1
# Aly Cox
# 11.9.26

import zmq
import random

def call_calculation_service(operation, value1, value2):
    context = zmq.Context()

    socket = context.socket(zmq.REQ)
    socket.connect("tcp://localhost:1312")

    request = {
        "operation": operation,
        "value1": value1,
        "value2": value2
    }

    socket.send_json(request)
    response = socket.recv_json()

    socket.close()

    if response["status"] == "success":
        return response["result"]
    else:
        raise ValueError(response["error"])
    
# Store goals
goals = []

# Motivational message bank
messages = [
    "Get one percent better today!",
    "Progress, not perfection.",
    "Small steps lead to big results.",
    "You are stronger than you think.",
    "Stay consistent and trust the process.",
    "What a privilege it is to be able to better yourself",
    "No time like the present",
    "Create a life that you love",
    "Set goals and go after them! You might as well!"
]


def calculate_bmi():
    while True:
        print("\nBMI Tracker")
        print("-" * 20)

        try:
            height = float(input("Enter Height (in): "))
            weight = float(input("Enter Weight (lbs): "))

            # call_calculation_service(operation, value1, value2)
            height_squared = call_calculation_service("multiply", height, height)
            ratio = call_calculation_service ("divide", weight, height_squared)
            bmi = call_calculation_service ("multiply", ratio , 703)
            

            if bmi < 18.5:
                status = "Underweight"
            elif bmi < 25:
                status = "Healthy Weight"
            elif bmi < 30:
                status = "Overweight"
            else:
                status = "Obese"

            print("\nBMI Result:", round(bmi, 1))
            print("Status:", status)

        except ValueError:
            print("Invalid input.")
            continue

        print("\n1. Return to Main Menu")
        print("2. Calculate Again")

        choice = input("Enter Choice: ")

        if choice == "1":
            return # back to main menu


def motivation_menu():
    while True:
        print("\nMotivation")
        print("-" * 20)

        print("Message:", random.choice(messages))

        print("\n1. Return to Main Menu")
        print("2. New Message")

        choice = input("Enter Choice: ")

        if choice == "1":
            return # back to main menu


def display_goals():
    print("\nSaved Goals:")

    if len(goals) == 0:
        print("No goals saved.")
    else:
        for i, goal in enumerate(goals, start=1):
            print(f"{i}. {goal}")




def add_goal():
    goal = input("\nNew goal (Enter to save): ")

    if goal.strip():
        goals.append(goal)
        print("Goal Saved Successfully!")

    display_goals()


def smart_goals():
    print("\nSMART GOALS:")
    print("S - Specific")
    print("M - Measurable")
    print("A - Achievable")
    print("R - Relevant")
    print("T - Time-bound")


def remove_goal():
    if len(goals) == 0:
        print("\nNo goals to remove.")
        return

    display_goals()

    try:
        remove_num = int(
            input(
                "Enter the number of the goal you would like to remove (or 0 to exit): "
            )
        )

        if remove_num == 0:
            return # back to main menu

        if 1 <= remove_num <= len(goals):
            goals.pop(remove_num - 1)
            print("\nGoal Removed!")
        else:
            print("Invalid selection.")

    except ValueError:
        print("Invalid input.")

    display_goals()


def fitness_goals_menu():
    while True:
        print("\nFitness Goals")
        print("-" * 20)
        print("1. Enter a new goal")
        print("2. Learn about SMART goals")
        print("3. Remove a goal")
        print("4. Return to Main Menu")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_goal()

        elif choice == "2":
            smart_goals()

        elif choice == "3":
            remove_goal()

        elif choice == "4":
            return

        else:
            print("Invalid choice.")


def main():
    while True:
        print("\nFitness Tracker")
        print("-" * 20)

        print("How to Use This Tracker:")
        print("1. Choose a menu option by entering its number.")
        print("2. Follow the prompts for the selected feature.")
        print("3. When finished with the feature, choose your next step.")
        print("4. Exit the program by entering 4 in the main menu.")

        print("\n1. GOALS: Keep track of your fitness goals!")
        print("2. BMI CALCULATOR: Enter your height and weight and learn your BMI")
        print("3. MOTIVATION: Need an extra boost? You can find motivational messages here!")
        print("4. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            fitness_goals_menu()

        elif choice == "2":
            calculate_bmi()

        elif choice == "3":
            motivation_menu()

        elif choice == "4":
            print("\nThanks for using the fitness tracker! Come back soon!")
            print("Program Closed")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()