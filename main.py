# Import required functions from other modules
from Read import display_product_list
from Write import display_customer_sale_bill, display_vendor_purchase_bill
from Operations import get_current_datetime, display_header

# Display the initial header and welcome message
display_header()
print("|" + "Welcome to WeCare, where we serve the best skin product available with guaranteed authenticity." + " " * 3 + "|")
print("|" + " " * 98 + "|")

# Initialize main loop and dictionary to track customer sales
decision_loop = True
product_purchases = {}  # Track total items sold to customers per product ID

# Main loop for user decisions
while decision_loop:
    # Display menu options
    print("|" + "Enter your decision for the following:" + " " * 60 + "|")
    print("|" + " " * 98 + "|")
    print("|" + "To purchase from vendor press [1]." + " " * 64 + "|")
    print("|" + "To sell to customer press [2]." + " " * 68 + "|")
    print("|" + "To exit press [3]" + " " * 81 + "|")
    print("|" + " " * 98 + "|")
    print("-" * 100)
    print()
    
    # Get and validate main menu input
    try:
        decision_for_starting = int(input("Input your response: "))
        if decision_for_starting < 1 or decision_for_starting > 3:
            print()
            print("|" + "Please select a number from the displayed list." + " " * 51 + "|")
            print()
            continue
    except ValueError:
        print()
        print("|" + "Invalid input! Please enter a number." + " " * 61 + "|")
        print()
        continue

    # Vendor flow: Purchase products from vendor
    if decision_for_starting == 1:
        print()
        print("Hello user, please enter the vendor's details.")
        seller_name = input("Please enter the vendor's name: ")
        
        # Validate vendor phone number
        phoneValid_loop = True
        while phoneValid_loop:
            seller_phone = input("Please enter the vendor's phone number: ")
            phone_list = list(seller_phone)
            if (seller_phone.isdigit() and len(phone_list) == 10 and phone_list[0] == "9"):
                phoneValid_loop = False
            else:
                print("Dear user, the vendor's phone number is not valid.")
                print("Kindly provide correct phone number.")
                print()
        
        # Purchase loop for vendor actions
        restock_loop = True
        restocks = {}
        while restock_loop:
            display_header()
            dictionary = display_product_list(is_customer=False)  # Show original price for vendor purchases
            if not dictionary:
                print("|" + "No products available to purchase from vendor." + " " * 60 + "|")
                break
            
            # Display purchase options
            print("|" + "Enter your decision for the following:" + " " * 60 + "|")
            print("|" + " " * 98 + "|")
            print("|" + "To purchase existing product press [1]." + " " * 59 + "|")
            print("|" + "To add new product press [2]." + " " * 69 + "|")
            print("|" + "To exit press [3]" + " " * 81 + "|")
            print("|" + " " * 98 + "|")
            print("-" * 100)
            
            # Get and validate vendor menu input
            try:
                restock_choice = int(input("Input your response: "))
                if restock_choice < 1 or restock_choice > 3:
                    print()
                    print("|" + "Please select a number from the displayed list." + " " * 51 + "|")
                    print()
                    continue
            except ValueError:
                print()
                print("|" + "Invalid input! Please enter a number." + " " * 61 + "|")
                print()
                continue
            
            # Purchase existing product from vendor
            if restock_choice == 1:
                item_loop = True
                while item_loop:
                    product_id = input("Enter the ID of the product to purchase: ")
                    try:
                        product_id = int(product_id)
                        if product_id in dictionary:
                            qty = int(input("Enter quantity to purchase: "))
                            if qty > 0:
                                dictionary[product_id][2] = str(int(dictionary[product_id][2]) + qty)
                                restocks[product_id] = restocks.get(product_id, 0) + qty
                                file = open("products.txt", "w")
                                for key, value in dictionary.items():
                                    file.write(",".join(value) + "\n")
                                file.close()
                                print("|" + "Product purchased successfully." + " " * 67 + "|")
                                item_loop = False
                            else:
                                print("|" + "Quantity must be positive." + " " * 72 + "|")
                        else:
                            print()
                            print("|" + "Invalid ID! Please select a valid ID." + " " * 61 + "|")
                            print()
                    except ValueError:
                        print()
                        print("|" + "Invalid input! Please enter numeric values." + " " * 55 + "|")
                        print()
            
            # Add new product from vendor
            elif restock_choice == 2:
                name = input("Enter product name: ")
                brand = input("Enter product brand: ")
                
                # Validate quantity immediately
                qty_valid = False
                while not qty_valid:
                    try:
                        qty = int(input("Enter quantity: "))
                        if qty <= 0:
                            print("|" + "Please enter a quantity greater than 0." + " " * 59 + "|")
                            continue
                        qty_valid = True
                    except ValueError:
                        print("|" + "Invalid input! Please enter a numeric quantity." + " " * 51 + "|")
                
                # Validate price immediately
                price_valid = False
                while not price_valid:
                    try:
                        price = int(input("Enter price (whole number): "))
                        if price < 0:
                            print("|" + "Please enter a valid price (0 or greater)." + " " * 56 + "|")
                            continue
                        price_valid = True
                    except ValueError:
                        print("|" + "Invalid input! Please enter a numeric price." + " " * 54 + "|")
                
                origin = input("Enter origin: ")
                
                # Add new product to dictionary and file, handling empty dictionary
                key_list = list(dictionary.keys())
                if key_list:
                    new_id = key_list[-1] + 1
                else:
                    new_id = 1
                dictionary[new_id] = [name, brand, str(qty), str(price), origin]
                restocks[new_id] = qty
                
                file = open("products.txt", "a")
                file.write(name + ", " + brand + "," + str(qty) + ", " + str(price) + ", " + origin + "\n")
                file.close()
                print("|" + "New product added successfully." + " " * 67 + "|")
            
            # Exit purchase loop and generate bill if purchased
            elif restock_choice == 3:
                restock_loop = False
                if restocks:
                    date, time, unique_id = get_current_datetime()
                    bill_file = "vendor_purchase_bill_" + unique_id + ".txt"
                    display_vendor_purchase_bill(seller_name, seller_phone, restocks, dictionary, bill_file)
                    print("|" + "Vendor purchase bill generated as " + bill_file + " " * (88 - len("Vendor purchase bill generated as " + bill_file)) + "|")
                else:
                    print("|" + "No products purchased from vendor." + " " * 64 + "|")
                print("|" + "_" * 98 + "|")
    
    # Customer flow: Sell products to customers
    elif decision_for_starting == 2:
        print("Hello user, please enter the customer's details.")
        print()
        customer_name = input("Please enter the customer's name: ")
        
        # Validate customer phone number
        phoneValid_loop = True
        while phoneValid_loop:
            customer_phone = input("Please enter the customer's phone number: ")
            phone_list = list(customer_phone)
            if (customer_phone.isdigit() and len(phone_list) == 10 and phone_list[0] == "9"):
                phoneValid_loop = False
            else:
                print("|" + "Dear user, the customer's phone number is not valid." + " " * 47 + "|")
                print("|" + "Kindly provide correct phone number." + " " * 63 + "|")
                print()
        customer_location = input("Please enter the customer's location: ")
        print("|" + "Customer details collected successfully." + " " * 59 + "|")
        
        # Sale loop for customer actions
        purchase_loop = True
        current_purchases = {}
        while purchase_loop:
            display_header()
            dictionary = display_product_list(is_customer=True)  # Show doubled price for customers
            if not dictionary:
                print("|" + "No products available to sell to customer." + " " * 57 + "|")
                break
            
            # Get product ID
            quantity_decision_loop = True
            while quantity_decision_loop:
                product_id = input("Please enter the ID of the product mentioned in the list: ")
                try:
                    product_id = int(product_id)
                    if product_id in dictionary:
                        product = dictionary[product_id]
                        print()
                        print("Product Details:")
                        print("Name: " + product[0])
                        print("Brand: " + product[1])
                        print("Quantity in Stock: " + product[2])
                        print("Price: " + str(int(product[3]) * 2))  # Show doubled price
                        print("Origin: " + product[4])
                        break
                    else:
                        print("|" + "Invalid ID! Please select a valid ID from the list." + " " * 47 + "|")
                except ValueError:
                    print("|" + "Invalid input! Please enter a numeric ID." + " " * 57 + "|")

            # Handle sale quantity and apply buy 3 get 1 free policy
            policy_loop = True
            while policy_loop:
                try:
                    desired_qty = int(input("Please enter the quantity to sell to customer: "))
                    stock_qty = int(product[2])
                    current_purchases[product_id] = current_purchases.get(product_id, 0) + desired_qty
                    product_purchases[product_id] = product_purchases.get(product_id, 0) + desired_qty
                    total_free = current_purchases[product_id] // 3
                    free_items = total_free - (current_purchases[product_id] - desired_qty) // 3
                    total_required = desired_qty + free_items

                    # Check for negative quantity
                    if desired_qty < 0:
                        print("|" + "Quantity cannot be negative! Please enter a valid quantity." + " " * 39 + "|")
                        continue
                    
                    # Check if requested quantity exceeds stock
                    elif total_required > stock_qty:
                        msg = "The requested quantity exceeds available stock! Only " + str(stock_qty) + " items are in stock."
                        print("|" + msg + " " * (99 - len(msg)) + "|")
                        print("|" + "Please choose a lower quantity." + " " * 67 + "|")
                        current_purchases[product_id] -= desired_qty
                        product_purchases[product_id] -= desired_qty
                        if current_purchases[product_id] == 0:
                            del current_purchases[product_id]
                        if product_purchases[product_id] == 0:
                            del product_purchases[product_id]
                        continue
                    
                    # Check if free items can be provided
                    elif stock_qty - desired_qty < free_items:
                        msg = "Sorry, this sale cannot be fulfilled due to our buy 3 get 1 free policy."
                        print("|" + msg + " " * (99 - len(msg)) + "|")
                        msg = "You want to sell " + str(desired_qty) + " items, which requires " + str(free_items) + " free items, but only " + str(stock_qty - desired_qty) + " are available."
                        print("|" + msg + " " * (99 - len(msg)) + "|")
                        print("|" + "Please choose a lower quantity to satisfy the policy." + " " * 46 + "|")
                        current_purchases[product_id] -= desired_qty
                        product_purchases[product_id] -= desired_qty
                        if current_purchases[product_id] == 0:
                            del current_purchases[product_id]
                        if product_purchases[product_id] == 0:
                            del product_purchases[product_id]
                        continue
                    
                    # Process valid sale
                    else:
                        product[2] = str(stock_qty - total_required)
                        print("|" + "_" * 98 + "|")
                        prev_purchased = current_purchases[product_id] - desired_qty
                        previous_qty = current_purchases[product_id] - desired_qty
                        prev_free = previous_qty // 3
                        if prev_purchased > 0:
                            msg = "Buy 3 get 1 free: Previously sold " + str(prev_purchased) + ", gave " + str(prev_free) + " free. Now, you give " + str(free_items) + " free for " + str(desired_qty)
                            print("|" + msg + " " * (99 - len(msg)) + "|")
                            msg = "Total: " + str(current_purchases[product_id]) + " items, " + str(total_free) + " free"
                            print("|" + msg + " " * (99 - len(msg)) + "|")
                        else:
                            msg = "With our buy 3 get 1 free policy, you give " + str(free_items) + " free for selling " + str(desired_qty) + "."
                            print("|" + msg + " " * (99 - len(msg)) + "|")
                            msg = "Total items to be provided: " + str(total_required)
                            print("|" + msg + " " * (99 - len(msg)) + "|")
                        
                        # Update product file
                        file = open("products.txt", "w")
                        for key, value in dictionary.items():
                            file.write(",".join(value) + "\n")
                        file.close()
                        break
                except ValueError:
                    print("|" + "Invalid input! Please enter a numeric quantity." + " " * 50 + "|")

            # Ask if user wants to continue selling
            print("|" + "_" * 98 + "|")
            print("|" + "Would you like to:" + " " * 80 + "|")
            print("|" + "Sell another product press [1]" + " " * 67 + "|")
            print("|" + "Finish sale press [2]" + " " * 76 + "|")
            print("|" + "_" * 98 + "|")
            
            # Get and validate continuation menu input
            try:
                choice = int(input("Input your response: "))
                if choice < 1 or choice > 2:
                    print()
                    print("|" + "Please select a number from the displayed list." + " " * 51 + "|")
                    print()
                    continue
            except ValueError:
                print()
                print("|" + "Invalid input! Please enter a number." + " " * 61 + "|")
                print()
                continue
            
            # Exit sale loop and generate bill if sold
            if choice == 2:
                purchase_loop = False
                if current_purchases:
                    date, time, unique_id = get_current_datetime()
                    bill_file = "customer_sale_bill_" + unique_id + ".txt"
                    display_customer_sale_bill(customer_name, customer_phone, customer_location, current_purchases, dictionary, bill_file)
                    print("|" + "Customer sale bill generated as " + bill_file + " " * (98 - len("|Customer sale bill generated as " + bill_file)) + "|")
                else:
                    print("|" + "No products sold to customer." + " " * 69 + "|")
                print("|" + "_" * 98 + "|")
    
    # Exit program
    elif decision_for_starting == 3:
        print("|" + "-" * 98 + "|")
        print("|" + "Thank you for using our service. WeCare hopes to see you again" + " " * 36 + "|")
        print("|" + " " * 46 + "*" * 6 + " " * 46 + "|")
        print("|" + "_" * 98 + "|")
        decision_loop = False
