def display_product_list(is_customer=False):
    print("|" + "Here is the list of items we have in stock here at WeCare" + " " * 41 + "|")
    dictionary = {}
    pseudo_id = 1
    file = open("products.txt", "r")
    data = file.readlines()
    file.close()
    for line in data:
        line = line.replace("\n", "")
        if line:  # Skip empty lines
            parts = line.split(",")
            if len(parts) == 5:  # Ensure correct format
                dictionary[pseudo_id] = parts
                pseudo_id += 1

    print("|"+"_" * 98+"|")
    print("id\tNAME\t\t\t BRAND\t\t\t QTY.\t PRICE\t ORIGIN")
    print("_" * 100)
    for key, value in dictionary.items():
        print(key, end="\t")

        # Making the systematic tabbing format so it aligns properly in the table
        if len(value[0]) < 8:
            print(value[0], end="\t\t\t")
        elif len(value[0]) < 16:
            print(value[0], end="\t\t")
        else:
            print(value[0], end="\t")

        if len(value[1]) < 8:
            print(value[1], end="\t\t\t")
        elif len(value[1]) < 16:
            print(value[1], end="\t\t")
        else:
            print(value[1], end="\t")

        print(value[2], end="\t")
        # Display doubled price for customers, original price for sellers
        display_price = str(int(value[3]) * 2) if is_customer else value[3]
        print(display_price, end="\t")
        print(value[4])
    print("|"+"_" * 98+"|")
    return dictionary
