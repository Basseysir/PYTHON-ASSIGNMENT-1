# 1.	Create a list of student names and print each using a for loop

list = ["EKANEM", "SAMUEL", "PATRICK", "SARAH", "STONE", "BASSEY"]

for list in["EKANEM", "SAMUEL", "PATRICK", "SARAH", "STONE", "BASSEY"]:
    print(list)



# 2.	Write a python program using while loop to create a simple banking system, 
# the program should start with a balance of 0  allowing users to check balance, 
# deposit money, withdraw money and exit 

# Initialize balance to 0
balance = 0

while True:
    # Display menu
    print("\n=== Banking System Menu ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    
    # Get user choice
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        print(f"Your current balance is: ${balance:.2f}")
    
    elif choice == '2':
        try:
            amount = float(input("Enter amount to deposit: $"))
            if amount > 0:
                balance += amount
                print(f"Successfully deposited ${amount:.2f}")
            else:
                print("Please enter a valid positive amount")
        except ValueError:
            print("Invalid input. Please enter a number")
    
    elif choice == '3':
        try:
            amount = float(input("Enter amount to withdraw: $"))
            if amount > balance:
                print("Insufficient funds")
            elif amount > 0:
                balance -= amount
                print(f"Successfully withdrew ${amount:.2f}")
            else:
                print("Please enter a valid positive amount")
        except ValueError:
            print("Invalid input. Please enter a number")
    
    elif choice == '4':
        print("Thank you for using our banking system. Goodbye!")
        break
    
    else:
        print("Invalid choice. Please select 1-4") 