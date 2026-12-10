import locale

locale.setlocale(locale.LC_ALL, "")

while True:
    print("Welcome to the interest app!")
    choice = input("Would you like to compute a final balance (b) or years to reach a goal (g)? ").strip().lower()

    if choice in ("b", "balance"):
        principal = float(input("Enter the initial balance: "))
        rate = float(input("Enter the annual interest rate (as a percent): ")) / 100
        years = float(input("Enter the number of years: "))
        final_balance = principal * (1 + rate) ** years
        print(f"Final balance after {years:g} years: {locale.currency(final_balance, grouping=True)}")
    elif choice in ("g", "goal", "y", "years"):
        principal = float(input("Enter the initial balance: "))
        rate = float(input("Enter the annual interest rate (as a percent): ")) / 100
        goal = float(input("Enter the goal balance: "))

        if principal <= 0 or goal <= principal:
            print("No years are needed if the goal is not greater than the initial balance.")
        elif rate <= 0:
            print("The goal cannot be reached with a zero or negative interest rate.")
        else:
            balance = principal
            years_needed = 0
            while balance < goal:
                balance *= 1 + rate
                years_needed += 1
            print(f"Years needed to reach the goal: {years_needed}")
            print(f"Balance at that time: {locale.currency(balance, grouping=True)}")
    else:
        print("Please enter 'b' for a final balance or 'g' for years to reach a goal.")

    again = input("Would you like to make another calculation? (y/n): ").strip().lower()
    if again not in ("y", "yes"):
        print("Thank you for using the interest app!")
        break
