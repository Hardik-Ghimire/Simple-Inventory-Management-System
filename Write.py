# Import required functions from Operations module
from Operations import get_current_datetime, display_header

# Generate bill for customer sales
def display_customer_sale_bill(customer_name, customer_phone, customer_location, customer_purchases, dictionary, bill_file):
    # Get current date, time, and unique ID
    date, time, unique_id = get_current_datetime()
    header = display_header()
    
    # Write bill to file
    file = open(bill_file, "w")
    file.write(header)
    file.write("|" + "Date: " + date + " " * (99 - len("|Date: " + date)) + "|\n")
    file.write("|" + "Time: " + time + " " * (99 - len("|Time: " + time)) + "|\n")
    file.write("|" + "Customer Sale Bill for: " + customer_name + " " * (99 - len("|Customer Sale Bill for: " + customer_name)) + "|\n")
    file.write("|" + "Phone: " + customer_phone + " " * (99 - len("|Phone: " + customer_phone)) + "|\n")
    file.write("|" + "Location: " + customer_location + " " * (99 - len("|Location: " + customer_location)) + "|\n")
    file.write("|" + "-" * 98 + "|\n")
    file.write("|" + "Items Sold:" + " " * 87 + "|\n")
    file.write("_" * 100 + "\n")
    # Write table header
    file.write("ID\tNAME\t\t\t BRAND\t\t\tQTY.\tFREE\tPRICE\tTOTAL" + " " * (99 - len("ID\tNAME\t\t\t BRAND\t\t\tQTY.\tFREE\tPRICE\tTOTAL")) + "|\n")
    file.write("_" * 100 + "\n")

    grand_total = 0

    # Loop through each sold item
    for product_id, qty in customer_purchases.items():
        product = dictionary[product_id]

        # Calculate free items (1 free for every 3)
        free_items = qty // 3

        # Get selling price (doubled for customers)
        selling_price = int(product[3]) * 2

        # Calculate total price for this item
        total_price = qty * selling_price

        # Add to grand total
        grand_total += total_price

        # Prepare line for bill
        line = str(product_id) + "\t"       # ID
        line += product[0] + "\t\t"         # NAME
        line += product[1] + "\t\t"         # BRAND
        line += str(qty) + "\t"             # QTY
        line += str(free_items) + "\t"      # FREE
        line += str(selling_price) + "\t"   # PRICE
        line += str(total_price) + "\n"     # TOTAL

        # Write line to file
        file.write(line)

    # Write closing line
    file.write("_" * 100 + "\n")

    # Show grand total
    grand_total_str = "Rs." + str(grand_total)
    file.write("Grand Total:\t" + grand_total_str + "\n")

    # Final closing line
    file.write("_" * 100 + "\n")

    # Close file
    file.close()

# Generate bill for vendor purchases
def display_vendor_purchase_bill(vendor_name, vendor_phone, vendor_purchases, dictionary, bill_file):
    # Get current date, time, and unique ID
    date, time, unique_id = get_current_datetime()
    header = display_header()
    
    # Write bill to file
    file = open(bill_file, "w")
    file.write(header)
    file.write("|" + "Date: " + date + " " * (99 - len("|Date: " + date)) + "|\n")
    file.write("|" + "Time: " + time + " " * (99 - len("|Time: " + time)) + "|\n")
    file.write("|" + "Vendor Purchase Bill for: " + vendor_name + " " * (99 - len("|Vendor Purchase Bill for: " + vendor_name)) + "|\n")
    file.write("|" + "Phone: " + vendor_phone + " " * (99 - len("|Phone: " + vendor_phone)) + "|\n")
    file.write("|" + "-" * 98 + "|\n")
    file.write("|" + "Items Purchased from Vendor:" + " " * 71 + "|\n")
    file.write("_" * 100 + "\n")
    # Write table header
    file.write("ID\tNAME\t\t\tBRAND\t\t\tQTY.\tPRICE\tTOTAL\tORIGIN" + " " * (99 - len("ID\tNAME\t\t\tBRAND\t\t\tQTY.\tPRICE\tTOTAL\tORIGIN")) + "|\n")
    file.write("_" * 100 + "\n")

    grand_total = 0

    # Loop through each purchased item
    for product_id, qty in vendor_purchases.items():
        product = dictionary[product_id]
        total_price = qty * int(product[3])  # Calculate total price
        grand_total += total_price

        # Prepare line for bill
        line = str(product_id) + "\t"       # ID
        line += product[0] + "\t\t"         # NAME
        line += product[1] + "\t\t"         # BRAND
        line += str(qty) + "\t"             # QTY
        line += product[3] + "\t"           # PRICE
        line += str(total_price) + "\t"     # TOTAL
        line += product[4] + "\n"           # ORIGIN

        # Write line to file
        file.write(line)

    # Write closing line
    file.write("_" * 100 + "\n")

    # Show grand total
    grand_total_str = "Rs." + str(grand_total)
    file.write("Grand Total:\t" + grand_total_str + "\n")

    # Final closing line
    file.write("_" * 100 + "\n")

    # Close file
    file.close()
