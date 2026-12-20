
# =====================================
# LOAN APPLICATION MANAGEMENT SYSTEM
# =====================================

# Data Storage
loan_data = []


# Read Menu Function
def read_menu():

    while True:

        print("\n====================================")
        print("          READ LOAN DATA")
        print("====================================")
        print("1. Display All Loan Data")
        print("2. Search Loan Data")
        print("3. Back to Main Menu")
        print("====================================")

        choice = input("Select Menu: ")

        # Option 1: Display All Data
        if choice == "1":

            if len(loan_data) == 0:
                print("Notification: Data does not exist.")

            else:
                print("\n--- ALL LOAN APPLICATIONS ---")

                for data in loan_data:

                    print("----------------------------")
                    print("Application ID :", data["application_id"])
                    print("Customer Name  :", data["customer_name"])
                    print("Loan Amount    :", data["loan_amount"])
                    print("Tenor          :", data["tenor"])
                    print("Interest Rate  :", data["interest_rate"])
                    print("Status         :", data["status"])

        # Option 2: Search Data
        elif choice == "2":

            if len(loan_data) == 0:
                print("Notification: Data does not exist.")

            else:
                search_id = input("Input Application ID: ")

                found = False

                for data in loan_data:

                    if data["application_id"] == search_id:

                        print("\n--- LOAN APPLICATION FOUND ---")
                        print("Application ID :", data["application_id"])
                        print("Customer Name  :", data["customer_name"])
                        print("Loan Amount    :", data["loan_amount"])
                        print("Tenor          :", data["tenor"])
                        print("Interest Rate  :", data["interest_rate"])
                        print("Status         :", data["status"])

                        found = True
                        break

                if found == False:
                    print("Notification: Data does not exist.")

        # Option 3: Back
        elif choice == "3":
            break

        else:
            print("Invalid option. Please try again.")



# Create Menu Function
def create_menu():

    while True:

        print("\n====================================")
        print("       CREATE LOAN APPLICATION")
        print("====================================")
        print("1. Add New Loan Application")
        print("2. Back to Main Menu")
        print("====================================")

        choice = input("Select Menu: ")

        # Option 1: Create New Data
        if choice == "1":

            application_id = input("Input Application ID: ")

            # Check Duplicate Application ID
            duplicate = False

            for data in loan_data:

                if data["application_id"] == application_id:
                    duplicate = True
                    break

            if duplicate == True:
                print("Notification: Application ID already exists.")

            else:

                customer_name = input("Input Customer Name: ")
                loan_amount = int(input("Input Loan Amount: "))
                tenor = int(input("Input Tenor (months): "))
                interest_rate = float(input("Input Interest Rate (%): "))

                # New Loan Data
                new_data = {
                    "application_id": application_id,
                    "customer_name": customer_name,
                    "loan_amount": loan_amount,
                    "tenor": tenor,
                    "interest_rate": interest_rate,
                    "status": "Pending"
                }

                # Confirmation
                save = input("Save Data? (Y/N): ")

                if save.upper() == "Y":

                    loan_data.append(new_data)

                    print("Notification: Data successfully saved.")

                else:
                    print("Notification: Data was not saved.")

        # Option 2: Back
        elif choice == "2":
            break

        else:
            print("Invalid option. Please try again.")



def update_menu():

    while True:

        print("\n=== UPDATE MENU ===")
        print("1. Update Loan Application")
        print("2. Back to Main Menu")

        menu = input("Select Menu: ")

        # Back to Main Menu
        if menu == "2":
            break

        # Update Loan Application
        elif menu == "1":

            application_id = input("Input Application ID: ")

            # Search Application ID
            found = False

            for data in loan_data:
                if data["application_id"] == application_id:
                    found = True
                    selected_data = data
                    break

            # If Application ID is not found
            if found == False:
                print("Application ID not found.")

            else:
                # Display selected data
                print("\n=== LOAN APPLICATION DATA ===")
                print("Application ID:", selected_data["application_id"])
                print("Customer Name:", selected_data["customer_name"])
                print("Loan Amount:", selected_data["loan_amount"])
                print("Tenor:", selected_data["tenor"])
                print("Interest Rate:", selected_data["interest_rate"])
                print("Status:", selected_data["status"])

                confirm = input("\nContinue Update? (Y/N): ").upper()

                if confirm == "Y":

                    print("\nSelect Column to Update:")
                    print("1. Customer Name")
                    print("2. Loan Amount")
                    print("3. Tenor")
                    print("4. Interest Rate")
                    print("5. Status")

                    column = input("Select Column: ")

                    # Update Customer Name
                    if column == "1":
                        column_name = "customer_name"
                        new_value = input("Input New Customer Name: ")

                    # Update Loan Amount
                    elif column == "2":
                        column_name = "loan_amount"
                        new_value = input("Input New Loan Amount: ")

                        if new_value.isdigit():
                            new_value = int(new_value)
                        else:
                            print("Invalid input. Loan Amount must be a number.")
                            continue

                    # Update Tenor
                    elif column == "3":
                        column_name = "tenor"
                        new_value = input("Input New Tenor: ")

                        if new_value.isdigit():
                            new_value = int(new_value)
                        else:
                            print("Invalid input. Tenor must be a number.")
                            continue

                    # Update Interest Rate
                    elif column == "4":
                        column_name = "interest_rate"
                        new_value = input("Input New Interest Rate: ")

                        if new_value.isdigit():
                            new_value = float(new_value)
                        else:
                            print("Invalid input. Interest Rate must be a number.")
                            continue

                    # Update Status
                    elif column == "5":
                        column_name = "status"
                        new_value = input("Input New Status (Pending/Approved/Rejected): ").capitalize()

                        if new_value not in ["Pending", "Approved", "Rejected"]:
                            print("Invalid status.")
                            continue

                    else:
                        print("Invalid column selection.")
                        continue

                    # Confirmation
                    confirm_update = input("\nConfirm Update? (Y/N): ").upper()

                    if confirm_update == "Y":
                        selected_data[column_name] = new_value
                        print("Loan application successfully updated.")

                    else:
                        print("Update cancelled.")

                else:
                    print("Update cancelled.")

        else:
            print("Invalid menu selection.")



def delete_menu():

    while True:

        print("\n=== DELETE MENU ===")
        print("1. Delete Loan Application")
        print("2. Back to Main Menu")

        menu = input("Select Menu: ")

        # Back to Main Menu
        if menu == "2":
            break

        # Delete Loan Application
        elif menu == "1":

            application_id = input("Input Application ID: ")

            # Search Application ID
            found = False

            for data in loan_data:
                if data["application_id"] == application_id:
                    found = True
                    selected_data = data
                    break

            # If Application ID is not found
            if found == False:
                print("Application ID not found.")

            else:
                # Display selected data
                print("\n=== LOAN APPLICATION DATA ===")
                print("Application ID:", selected_data["application_id"])
                print("Customer Name:", selected_data["customer_name"])
                print("Loan Amount:", selected_data["loan_amount"])
                print("Tenor:", selected_data["tenor"])
                print("Interest Rate:", selected_data["interest_rate"])
                print("Status:", selected_data["status"])

                confirm = input("\nConfirm Delete? (Y/N): ").upper()

                if confirm == "Y":
                    loan_data.remove(selected_data)
                    print("Loan application successfully deleted.")

                else:
                    print("Delete cancelled.")

        else:
            print("Invalid menu selection.")


# Main Menu Function
def main_menu():

    while True:

        print("\n====================================")
        print("   LOAN APPLICATION MANAGEMENT")
        print("====================================")
        print("1. Read Loan Data")
        print("2. Create New Loan Application")
        print("3. Update Loan Data")
        print("4. Delete Loan Data")
        print("5. Exit")
        print("====================================")

        choice = input("Select Menu: ")

        if choice == "1":
            read_menu()

        elif choice == "2":
            create_menu()

        elif choice == "3":
            update_menu()

        elif choice == "4":
            delete_menu()

        elif choice == "5":
            print("Thank you for using this program!")
            break

        else:
            print("Invalid option. Please try again.")


# Run Program
main_menu()
