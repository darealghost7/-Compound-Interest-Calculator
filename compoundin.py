# Compound Interest Calculator

while True: 
    try:
        principal = float(input("Enter the principal amount of your investment: "))
        if principal <= 0:
            print("Amount cannot be negative. Try again.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

while True: 
    try:
        rate = float(input("Enter the annual interest rate (in %): "))
        if rate <= 0:
            print("Rate cannot be negative. Try again.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

while True: 
    try:
        time = int(input("Enter the time period of investment (in years): "))
        if time <= 0:
            print("Time cannot be negative. Try again.")
        else:
            break
    except ValueError:
        print("Please enter a valid integer.")

# Compound interest formula: A = P * (1 + r/100)^t
total = principal * (1 + rate / 100) ** time

print(f"\nAfter {time} years, your investment will grow to: ${total:.1f}")
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        

