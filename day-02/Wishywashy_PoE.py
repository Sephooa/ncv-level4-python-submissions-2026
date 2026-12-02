
import random


# 1. Generate random machine usage minutes
def generate_minutes():
    minutes = random.randint(30, 180)
    return minutes


# 2. Calculate the amount before VAT
def calc_amount(machine_type, minutes):

    if machine_type == "A":
        initial_cost = 50.00
        hourly_rate = 30.00

    elif machine_type == "B":
        initial_cost = 62.50
        hourly_rate = 36.25

    elif machine_type == "C":
        initial_cost = 74.87
        hourly_rate = 40.50

    hours = minutes / 60

    amount = initial_cost + (hourly_rate * hours)

    return amount


# 3. Calculate VAT and total payable
def calc_total_amount(amount):

    vat = amount * 0.14

    total_payable = amount + vat

    return vat, total_payable


# 4. Display the daily payment summary
def display_summary(payments):

    count = 0
    total = 0
    highest = payments[0]
    lowest = payments[0]

    for payment in payments:

        count = count + 1
        total = total + payment

        if payment > highest:
            highest = payment

        if payment < lowest:
            lowest = payment

    average = total / count

    print("\n========== DAILY PAYMENT SUMMARY ==========")
    print("Customers processed:", count)
    print(f"Combined amount: R{total:.2f}")
    print(f"Average payment: R{average:.2f}")
    print(f"Highest payment: R{highest:.2f}")
    print(f"Lowest payment: R{lowest:.2f}")


# 5. Process payments for all customers
def process_payments():

    number_customers = int(input("Enter the number of customers: "))

    payments = []

    for i in range(number_customers):

        print("\n========== CUSTOMER", i + 1, "==========")

        name = input("Enter customer's name: ")

        machine_type = input("Enter machine type (A, B or C): ").upper()

        minutes = generate_minutes()

        amount = calc_amount(machine_type, minutes)

        vat, total_payable = calc_total_amount(amount)

        payments.append(total_payable)

        print("\n========== CUSTOMER INVOICE ==========")
        print("Customer name:", name)
        print("Machine type:", machine_type)
        print("Usage minutes:", minutes)
        print(f"Amount before VAT: R{amount:.2f}")
        print(f"VAT amount: R{vat:.2f}")
        print(f"Total payable: R{total_payable:.2f}")

    display_summary(payments)


# Start the program
process_payments()
