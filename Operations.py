import datetime

def get_current_datetime():
    # For date
    year = str(datetime.datetime.now().year)
    month = str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    date = year + "/" + month + "/" + day

    # For time
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    time = hour + ":" + minute + ":" + second

    # For unique bill ID
    unique_id = year + month + day + hour + minute + second
    return date, time, unique_id

def display_header():
    header = "_" * 100 + "\n"
    header += "|" + " " * 35 + "WeCare Pvt. Ltd." + " " * 47 + "|\n"
    header += "|" + " " * 22 + "Balaju, Kathmandu, Postal Code: 4466" + " " * 40 + "|\n"
    header += "|" + " " * 11 + "Contact no: 9812345678, Email: customersupport@wecare4u.com" + " " * 28 + "|\n"
    header += "|" + "-" * 98 + "|\n"
    print(header, end="")
    return header
