filename = "CUSTOMERS.txt"


def read_customers():
    customers = {}

    file = open(filename, "r")

    for line in file:
        line = line.strip()

        if line != "":
            name, balance = line.split(",")

            name = name.strip()
            balance = balance.strip()

            customers[name] = float(balance)

    file.close()
    return customers


def save_customers(customers):
    file = open(filename, "w")

    for name in customers:
        file.write(name + "," + str(customers[name]) + "\n")

    file.close()


customers = read_customers()

customer_name = input("Enter customer name: ")
customer_name = customer_name.strip()

if customer_name not in customers:
    print("Customer not found.")
    customers[customer_name] = 0
    save_customers(customers)
    print(customer_name, "has been added with bank balance 0.")

else:
    print("Customer found.")
    print("Name:", customer_name)
    print("Current balance:", customers[customer_name])

    while True:
        print("\nSelect an option")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Quit")

        option = input("Enter option: ")

        if option == "1":
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                customers[customer_name] = customers[customer_name] + amount
                save_customers(customers)
                print("Deposit successful.")
                print("New balance:", customers[customer_name])
            else:
                print("Invalid amount.")

        elif option == "2":
            amount = float(input("Enter withdrawal amount: "))

            if amount > 0:
                if amount <= customers[customer_name]:
                    customers[customer_name] = customers[customer_name] - amount
                    save_customers(customers)
                    print("Withdrawal successful.")
                    print("New balance:", customers[customer_name])
                else:
                    print("Cannot withdraw more than current balance.")
            else:
                print("Invalid amount.")

        elif option == "3":
            customers = read_customers()
            print("Program ended.")
            print("Final balance of", customer_name, "is", customers[customer_name])
            break

        else:
            print("Invalid option. Please select 1, 2, or 3.")
