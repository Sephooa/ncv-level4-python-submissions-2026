
# ============================================================
# NCV LEVEL 4 - ADVANCED PYTHON PRACTICAL ASSIGNMENT
# COMMUNITY WATER CONSUMPTION AND BILLING MANAGEMENT SYSTEM
#
# Learner name: __________________________________
# Student number: ________________________________
# Date: _________________________________________
#
# Input file: water_readings.txt
# Output files: billing_report.txt and errors.log
# ============================================================


# ============================================================
# QUESTION 1: READ THE INPUT FILE
# ============================================================

def read_file(filename):

    # Try to open and read the supplied text file.
    try:
        file = open(filename, "r")
        lines = file.readlines()
        file.close()

        print("File opened successfully.")
        print("Total lines:", len(lines))

        return lines

    # Display a message if the file cannot be found.
    except FileNotFoundError:
        print("ERROR: The file", filename, "was not found.")
        print("Please check that it is in the same folder as this program.")

        return None


# ============================================================
# QUESTION 2 AND 3: CLEAN, VALIDATE AND STORE RECORDS
# ============================================================

def process_records(lines):

    # Dictionary to store valid household records.
    households = {}

    # List to store rejected records and their reasons.
    rejected_records = []

    # Process every line in the file.
    for line_number, line in enumerate(lines, start=1):

        # Remove spaces and newline characters.
        line = line.strip()

        # Ignore completely blank lines.
        if line == "":
            rejected_records.append(
                "Line " + str(line_number) + ": Empty record"
            )
            continue

        # Split the record using commas.
        fields = line.split(",")

        # Check whether there are exactly five fields.
        if len(fields) != 5:
            rejected_records.append(
                "Line " + str(line_number) +
                ": Incorrect number of fields"
            )
            continue

        # Clean each field.
        meter_number = fields[0].strip()
        name = fields[1].strip()
        previous_text = fields[2].strip()
        current_text = fields[3].strip()
        area = fields[4].strip()

        # Check whether any required field is empty.
        if (meter_number == "" or name == "" or
                previous_text == "" or current_text == "" or
                area == ""):

            rejected_records.append(
                "Line " + str(line_number) +
                ": One or more fields are missing"
            )
            continue

        # Check whether the meter number already exists.
        if meter_number in households:
            rejected_records.append(
                "Line " + str(line_number) +
                ": Duplicate meter number - " + meter_number
            )
            continue

        # Convert meter readings into integers.
        try:
            previous = int(previous_text)
            current = int(current_text)

        except ValueError:
            rejected_records.append(
                "Line " + str(line_number) +
                ": Meter readings must be numeric"
            )
            continue

        # Reject negative meter readings.
        if previous < 0 or current < 0:
            rejected_records.append(
                "Line " + str(line_number) +
                ": Negative meter reading"
            )
            continue

        # Current reading cannot be below previous reading.
        if current < previous:
            rejected_records.append(
                "Line " + str(line_number) +
                ": Current reading is below previous reading"
            )
            continue

        # Store the valid household in the dictionary.
        households[meter_number] = {
            "name": name,
            "previous": previous,
            "current": current,
            "area": area
        }

    return households, rejected_records


# ============================================================
# QUESTION 4: CALCULATE MONTHLY WATER CONSUMPTION
# ============================================================

def calculate_consumption(households):

    # Calculate consumption for every valid household.
    for meter_number in households:

        previous = households[meter_number]["previous"]
        current = households[meter_number]["current"]

        # Monthly consumption = current - previous.
        consumption = current - previous

        # Save the consumption in the dictionary.
        households[meter_number]["consumption"] = consumption


# ============================================================
# QUESTION 5: CALCULATE THE WATER BILL
# USING PROGRESSIVE TARIFFS
# ============================================================

def calculate_bill(consumption):

    # First 6 kL are free.
    if consumption <= 6:
        bill = 0

    # Above 6 kL up to 20 kL.
    elif consumption <= 20:
        bill = (consumption - 6) * 8.50

    # Above 20 kL.
    else:
        first_band = 14 * 8.50
        second_band = (consumption - 20) * 12.00

        bill = first_band + second_band

    # Return the bill rounded to two decimal places.
    return round(bill, 2)


def calculate_all_bills(households):

    # Calculate the bill for every household.
    for meter_number in households:

        consumption = households[meter_number]["consumption"]

        bill = calculate_bill(consumption)

        # Store the bill in the dictionary.
        households[meter_number]["bill"] = bill


# ============================================================
# QUESTION 6: CLASSIFY HOUSEHOLDS
# ============================================================

def classify_households(households):

    # Classify each household according to consumption.
    for meter_number in households:

        consumption = households[meter_number]["consumption"]

        if consumption <= 20:
            category = "LOW"

        elif consumption <= 50:
            category = "MODERATE"

        else:
            category = "HIGH"

        # Store the category in the dictionary.
        households[meter_number]["category"] = category


# ============================================================
# QUESTION 7: MANUALLY RANK THE TOP FIVE HOUSEHOLDS
#
# Do not use sorted(), max() or min().
# ============================================================

def find_top_five(households):

    # Make a separate list of the household meter numbers.
    remaining = []

    for meter_number in households:
        remaining.append(meter_number)

    # List to store the five highest-consuming households.
    top_five = []

    # Repeat five times to find five households.
    for position in range(5):

        # Stop if fewer than five valid households exist.
        if len(remaining) == 0:
            break

        # Start with the first remaining household.
        highest_meter = remaining[0]

        highest_consumption = households[highest_meter]["consumption"]

        # Compare the consumption of all remaining households.
        for meter_number in remaining:

            consumption = households[meter_number]["consumption"]

            # If a higher consumption is found, update the leader.
            if consumption > highest_consumption:

                highest_consumption = consumption
                highest_meter = meter_number

        # Add the highest-consuming household to the ranking.
        top_five.append(highest_meter)

        # Remove it so it is not selected again.
        remaining.remove(highest_meter)

    return top_five


# ============================================================
# QUESTION 8: GENERATE THE BILLING REPORT
# ============================================================

def generate_billing_report(households, top_five,
                            rejected_records, filename):

    # Open the report file for writing.
    file = open(filename, "w")

    file.write("====================================================\n")
    file.write("       COMMUNITY WATER BILLING REPORT\n")
    file.write("====================================================\n\n")

    # Write the billing information for each household.
    file.write("HOUSEHOLD BILLING DETAILS\n")
    file.write("----------------------------------------------------\n")

    for meter_number in households:

        record = households[meter_number]

        file.write("Meter Number: " + meter_number + "\n")
        file.write("Household Name: " + record["name"] + "\n")
        file.write("Area: " + record["area"] + "\n")
        file.write("Previous Reading: " + str(record["previous"]) + " kL\n")
        file.write("Current Reading: " + str(record["current"]) + " kL\n")
        file.write("Consumption: " + str(record["consumption"]) + " kL\n")
        file.write("Category: " + record["category"] + "\n")
        file.write("Water Bill: R" + format(record["bill"], ".2f") + "\n")
        file.write("----------------------------------------------------\n")

    # Write the top five highest-consuming households.
    file.write("\nTOP FIVE HIGHEST-CONSUMING HOUSEHOLDS\n")
    file.write("----------------------------------------------------\n")

    position = 1

    for meter_number in top_five:

        record = households[meter_number]

        file.write(
            str(position) + ". " +
            record["name"] + " (" + meter_number + ")"
        )

        file.write(
            " - " + str(record["consumption"]) + " kL\n"
        )

        position += 1

    # Calculate the total number of accepted households.
    accepted_total = len(households)

    # Calculate the total rejected records.
    rejected_total = len(rejected_records)

    # Calculate the total consumption and total billing.
    total_consumption = 0
    total_billing = 0

    for meter_number in households:

        total_consumption += households[meter_number]["consumption"]
        total_billing += households[meter_number]["bill"]

    # Write the summary.
    file.write("\nSUMMARY\n")
    file.write("----------------------------------------------------\n")
    file.write("Accepted households: " + str(accepted_total) + "\n")
    file.write("Rejected records: " + str(rejected_total) + "\n")
    file.write("Total water consumption: " +
               str(total_consumption) + " kL\n")
    file.write("Total water billing: R" +
               format(total_billing, ".2f") + "\n")

    file.write("====================================================\n")

    # Close the report file.
    file.close()


# ============================================================
# QUESTION 8: GENERATE THE ERROR LOG
# ============================================================

def generate_error_log(rejected_records, filename):

    # Open the error log file.
    file = open(filename, "w")

    file.write("WATER BILLING SYSTEM - ERROR LOG\n")
    file.write("========================================\n\n")

    # Write every rejected record and its reason.
    if len(rejected_records) == 0:

        file.write("No rejected records were found.\n")

    else:

        for error in rejected_records:
            file.write(error + "\n")

    # Close the error log.
    file.close()


# ============================================================
# TESTING: CHECK THE PROGRESSIVE TARIFF CALCULATIONS
# ============================================================

def test_tariffs():

    print("\nTARIFF TESTS")
    print("--------------------------------")

    # Test the first tariff boundary.
    print("6 kL: R", format(calculate_bill(6), ".2f"))

    # Test the second tariff boundary.
    print("20 kL: R", format(calculate_bill(20), ".2f"))

    # Test the assignment's 25 kL example.
    print("25 kL: R", format(calculate_bill(25), ".2f"))

    print("--------------------------------")


# ============================================================
# MAIN FUNCTION: RUN THE COMPLETE PROGRAM
# ============================================================

def main():

    print("==============================================")
    print(" COMMUNITY WATER BILLING MANAGEMENT SYSTEM")
    print("==============================================")

    # QUESTION 1: Read the input file.
    lines = read_file("water_readings.txt")

    # Stop if the input file could not be opened.
    if lines is None:
        return

    # QUESTION 2 AND 3: Process and validate records.
    households, rejected_records = process_records(lines)

    # QUESTION 4: Calculate monthly consumption.
    calculate_consumption(households)

    # QUESTION 5: Calculate water bills.
    calculate_all_bills(households)

    # QUESTION 6: Classify households.
    classify_households(households)

    # QUESTION 7: Find the top five consumers manually.
    top_five = find_top_five(households)

    # QUESTION 8: Generate the two output files.
    generate_billing_report(
        households,
        top_five,
        rejected_records,
        "billing_report.txt"
    )

    generate_error_log(
        rejected_records,
        "errors.log"
    )

    # Display the final program results.
    print("\nPROCESSING RESULTS")
    print("----------------------------------------------")

    print("Total lines read:", len(lines))
    print("Accepted households:", len(households))
    print("Rejected records:", len(rejected_records))

    # Display the top five consumers.
    print("\nTOP FIVE HIGHEST-CONSUMING HOUSEHOLDS")
    print("----------------------------------------------")

    position = 1

    for meter_number in top_five:

        record = households[meter_number]

        print(
            str(position) + ". " +
            record["name"] +
            " | Meter: " + meter_number +
            " | Consumption: " +
            str(record["consumption"]) + " kL"
        )

        position += 1

    # Display the tariff test results.
    test_tariffs()

    # Confirm that the output files have been created.
    print("\nOUTPUT FILES CREATED")
    print("----------------------------------------------")
    print("1. billing_report.txt")
    print("2. errors.log")

    print("\nPROGRAM COMPLETED SUCCESSFULLY.")


# ============================================================
# START THE PROGRAM
# ============================================================

main()
