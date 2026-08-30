class MobileNumber:
    def __init__(self, number):
        self.number = str(number).strip()

    def get_network_prefix(self):
        return self.number[0:4]

    def get_last_digit(self):
        return self.number[-1]

    def get_last_four_digits(self):
        return self.number[-4:]

    def is_valid_length(self):
        return len(self.number) == 11

    def display_info(self):
        print(f"Mobile Number  : {self.number}")
        print(f"Network Prefix : {self.get_network_prefix()}")
        print(f"Last 4 Digits  : {self.get_last_four_digits()}")
        print(f"Last Digit     : {self.get_last_digit()}")
        print(f"Total Digits   : {len(self.number)}")
        if not self.is_valid_length():
            print("Note           : Unusual length (expected 11 digits)")
        print("-" * 40)


class OrderID:
    def __init__(self, order_id):
        self.order_id = str(order_id).strip()

    def get_country_code(self):
        return self.order_id[0:2]

    def get_city_code(self):
        return self.order_id[3:6]

    def get_year(self):
        return self.order_id[7:11]

    def get_order_number(self):
        return self.order_id[12:15]

    def is_valid_format(self):
        return len(self.order_id) == 15

    def display_info(self):
        print(f"Order ID       : {self.order_id}")
        print(f"Country Code   : {self.get_country_code()}")
        print(f"City Code      : {self.get_city_code()}")
        print(f"Year           : {self.get_year()}")
        print(f"Order Number   : {self.get_order_number()}")
        if not self.is_valid_format():
            print("Note           : Unusual format (expected PK-CITY-YEAR-ORDERNUMBER)")
        print("-" * 40)



if __name__ == "__main__":
    print("=== TESTING MOBILE NUMBERS ===")
    raw_numbers = ["03001234567", "03111234567", "03331234567", "03451234567", "03221234567"]
    mobile_number_objects = []
    for num in raw_numbers:
        mobile_number_objects.append(MobileNumber(num))
    for mobile_obj in mobile_number_objects:
        mobile_obj.display_info()

    print("\n=== TESTING ORDER IDS ===")
    raw_order_ids = ["PK-KHI-2026-001", "PK-LHR-2026-002", "PK-ISB-2026-003", "PK-KHI-2026-004", "PK-RWP-2026-005"]
    order_objects = []
    for oid in raw_order_ids:
        order_objects.append(OrderID(oid))
    for order_obj in order_objects:
        order_obj.display_info()
