class VEHICLE:
    def __init__(self,vehicle_number,brand,rental_price):
        self.vehicle_number=vehicle_number
        self.brand=brand
        self.rental_price=rental_price

    def vehicle_details(self):
        print("vehicle number:",self.vehicle_number)
        print("Brand:",self.brand)
        print("Rental_price per day:",self.rental_price)

    def calculate_rent(self,days):
        return self.rental_price*days