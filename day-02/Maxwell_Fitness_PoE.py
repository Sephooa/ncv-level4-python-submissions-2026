
# Function 1: Calculate the amount due before VAT
def amount_due(facility_code, hours):

    # Dictionary containing facility codes and hourly rates
    facility_rates = {
        "squa": 13.00,
        "swim": 12.00,
        "gym": 11.00,
        "wei": 8.00
    }

    # Get the hourly rate from the dictionary
    rate = facility_rates[facility_code]

    # Calculate the amount before VAT
    amount_before_vat = rate * hours

    return amount_before_vat


# Function 2: Calculate the final amount including VAT
def final_amount_due(amount):

    # VAT rate is 14%
    vat_rate = 0.14

    # Calculate VAT
    vat_amount = amount * vat_rate

    # Add VAT to the original amount
    total_amount = amount + vat_amount

    return total_amount


# Function 3: Display the customer's details
def display(name, final_amount):

    print("\nCustomer Name:", name)
    print(f"Final Amount Payable: R{final_amount:.2f}")


# Function 4: Process the payment
def process_payment():

    # Request customer information
    customer_name = input("Enter customer's name: ")

    facility_code = input(
        "Enter facility code (squa, swim, gym, wei): "
    ).lower()

    hours = float(input("Enter number of hours: "))

    # Calculate amount before VAT
    pre_vat_amount = amount_due(facility_code, hours)

    # Calculate final amount including VAT
    total_payable = final_amount_due(pre_vat_amount)

    # Display the final result
    display(customer_name, total_payable)


# Start the programme
if __name__ == "__main__":
    process_payment()
