data = float(input("Enter data consumed in GB: "))
plan = int(input("Enter recharge plan (1-Basic, 2-Standard, 3-Premium): "))
days = int(input("Enter number of days remaining: "))
outstanding = float(input("Enter previous outstanding balance: "))

# Input validation
if data < 0 or days < 0 or outstanding < 0:
    print("Invalid input")

else:
    # Identify recharge plan
    if plan == 1:
        daily_data = 2
        recharge = 199
        excess_rate = 20

    elif plan == 2:
        daily_data = 3
        recharge = 299
        excess_rate = 15

    elif plan == 3:
        daily_data = 5
        recharge = 499
        excess_rate = 10

    else:
        daily_data = 0
        print("Invalid recharge plan")

    if daily_data > 0:

        # Calculate total available data
        available_data = daily_data * days

        print("Total available data:", available_data, "GB")

        # Check outstanding balance
        if outstanding > 500:
            print("Additional usage blocked")
            excess_charge = 0

        else:
            if data > available_data:
                excess_data = data - available_data
                excess_charge = excess_data * excess_rate

                print("Excess data:", excess_data, "GB")
                print("Excess usage charge: ₹", excess_charge)

            else:
                excess_data = 0
                excess_charge = 0
                print("No excess data usage")

        # Calculate total amount payable
        total_amount = recharge + outstanding + excess_charge

        print("Recharge amount: ₹", recharge)
        print("Previous outstanding: ₹", outstanding)
        print("Total amount payable: ₹", total_amount)

print()
