history_file = "history.txt"


def show_history():
    try:
        with open(history_file, "r") as file:
            lines = file.readlines()

            if len(lines) == 0:
                print("No history found.")
            else:
                print("\n--- Calculation History ---")
                for line in reversed(lines):
                    print(line.strip())

    except FileNotFoundError:
        print("No history found.")


def clear_history():
    with open(history_file, "w") as file:
        pass
    print("History cleared.")


def save_to_history(eqtn, res):
    with open(history_file, "a") as file:
        file.write(eqtn + " = " + str(res) + "\n")


def calculate(user_ip):
    parts = user_ip.split()

    if len(parts) != 3:
        print("Invalid input. Use format: number operator number")
        print("Example: 8 + 8")
        return

    try:
        num1 = float(parts[0])
        op = parts[1]
        num2 = float(parts[2])
    except ValueError:
        print("Please enter valid numbers.")
        return

    if op == "+":
        res = num1 + num2

    elif op == "-":
        res = num1 - num2

    elif op == "*":
        res = num1 * num2

    elif op == "/":
        if num2 == 0:
            print("Cannot divide by zero.")
            return
        res = num1 / num2

    else:
        print("Invalid operator. Use only +, -, *, /")
        return

    if res == int(res):
        res = int(res)

    print("Result:", res)
    save_to_history(user_ip, res)


def main():
    print("------ Simple Calculator ------")
    print("Commands: history | clear | exit")

    while True:
        user_ip = input("\nEnter calculation (e.g. 8 + 8) or command: ").strip().lower()

        if user_ip == "exit":
            print("Goodbye!")
            break

        elif user_ip == "history":
            show_history()

        elif user_ip == "clear":
            clear_history()

        else:
            calculate(user_ip)


main()