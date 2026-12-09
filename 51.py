
try:
    # Accept customer details
    name = input("Enter Customer Name: ")

    # Validate customer name
    if name.strip() == "":
        raise ValueError("Customer name cannot be empty!")

    tickets = int(input("Enter Number of Tickets: "))

    # Validate number of tickets
    if tickets <= 0:
        raise ValueError("Number of tickets must be greater than 0!")

    price = float(input("Enter Ticket Price: "))

    # Validate ticket price
    if price <= 0:
        raise ValueError("Ticket price must be greater than 0!")

    # Calculate total cost
    total = tickets * price

    # Display booking details
    print("\n----- Movie Ticket Booking -----")
    print("Customer Name:", name)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Ticket Cost:", total)

except ValueError as e:
    print("Invalid Input:", e)

except Exception as e:
    print("Error:", e)
